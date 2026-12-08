#!/usr/bin/env python3
"""Run the fixed AIPOS lab on five temporary service profiles on loopback."""

import argparse
from contextlib import ExitStack, contextmanager
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import platform
import re
import shutil
import socket
import socketserver
import subprocess
from tempfile import TemporaryDirectory
from threading import Event, Thread
from xml.etree import ElementTree as ET


HOST = '127.0.0.1'
PROFILES = (
    ('Узел 1', True, 'echo'),
    ('Узел 2', True, 'closed'),
    ('Узел 3', False, 'echo'),
    ('Узел 4', True, 'silent'),
    ('Узел 5', False, 'closed'),
)


class LabHttp(BaseHTTPRequestHandler):
    def handle(self):
        try:
            super().handle()
        except (ConnectionResetError, BrokenPipeError):
            # A TCP-only check can close the socket without an HTTP request.
            pass

    def do_GET(self):
        body = b'AIPOS local HTTP fixture\n'
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass


class Echo(socketserver.BaseRequestHandler):
    def handle(self):
        data, transport = self.request
        if data == b'aipos-lab8':
            transport.sendto(data, self.client_address)


class Silent(socketserver.BaseRequestHandler):
    def handle(self):
        data, _ = self.request
        if data == b'aipos-lab8':
            self.server.received_test_datagram.set()


@contextmanager
def serve(service):
    with service:
        thread = Thread(target=service.serve_forever, kwargs={'poll_interval': 0.1}, daemon=True)
        thread.start()
        try:
            yield service.server_address[1]
        finally:
            service.shutdown()
            thread.join(timeout=2)


def bound_port(stack, kind, close_immediately=False):
    transport = socket.socket(socket.AF_INET, kind)
    stack.enter_context(transport)
    transport.bind((HOST, 0))
    port = transport.getsockname()[1]
    if close_immediately:
        transport.close()
    return port


def make_profiles(stack):
    nodes = []
    silent_receipts = {}
    for label, http, udp in PROFILES:
        if http:
            tcp_port = stack.enter_context(serve(ThreadingHTTPServer((HOST, 0), LabHttp)))
        else:
            tcp_port = bound_port(stack, socket.SOCK_STREAM, close_immediately=True)
        if udp == 'closed':
            udp_port = bound_port(stack, socket.SOCK_DGRAM, close_immediately=True)
        else:
            handler = Echo if udp == 'echo' else Silent
            service = socketserver.UDPServer((HOST, 0), handler)
            if udp == 'silent':
                service.received_test_datagram = Event()
            udp_port = stack.enter_context(serve(service))
            if udp == 'silent':
                silent_receipts[udp_port] = service.received_test_datagram
        nodes.append({'name': label, 'http': http, 'udp_profile': udp,
                      'tcp_port': tcp_port, 'udp_port': udp_port})
    assert len({node['tcp_port'] for node in nodes}) == len(nodes)
    assert len({node['udp_port'] for node in nodes}) == len(nodes)
    return nodes, silent_receipts


def nmap(executable, *args):
    result = subprocess.run([executable, *args], check=True, text=True, capture_output=True, timeout=30)
    return result.stdout.strip()


def bound_fixture_ports(executable, protocol):
    args = [executable, '-nP', '-a', '-p', str(os.getpid()), '-i' + protocol, '-Fn']
    if protocol == 'TCP':
        args += ['-sTCP:LISTEN']
    result = subprocess.run(args, check=True, text=True, capture_output=True, timeout=10)
    pattern = rf'^n{re.escape(HOST)}:(\d+)$'
    return {int(port) for port in re.findall(pattern, result.stdout, re.M)}


def check_http(port):
    connection = HTTPConnection(HOST, port, timeout=1)
    try:
        connection.request('GET', '/')
        response = connection.getresponse()
        body = response.read().decode().strip()
        return f'HTTP {response.status} | {body}'
    except ConnectionRefusedError:
        return 'connection refused'
    except TimeoutError:
        return 'no reply (timeout)'
    finally:
        connection.close()


def check_udp(port):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
        probe.settimeout(0.7)
        probe.connect((HOST, port))
        try:
            probe.send(b'aipos-lab8')
            return f'echo | {probe.recv(64).decode()}'
        except ConnectionRefusedError:
            return 'connection refused'
        except TimeoutError:
            return 'no reply (timeout)'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--nmap', default=shutil.which('nmap'), help='Path to an Nmap executable')
    parser.add_argument('--json', type=Path, help='Write machine-readable results')
    args = parser.parse_args()
    if not args.nmap:
        parser.error('Nmap is required. Install it or set --nmap to its executable.')
    lsof = shutil.which('lsof')
    if not lsof:
        parser.error('lsof is required for the local socket inventory.')

    with ExitStack() as stack:
        nodes, silent_receipts = make_profiles(stack)
        tcp_listeners = bound_fixture_ports(lsof, 'TCP')
        udp_listeners = bound_fixture_ports(lsof, 'UDP')
        discover_opts = ['-n', '-sn', HOST]
        tcp_opts = ['-n', '-sT', '-Pn', '-p', ','.join(str(node['tcp_port']) for node in nodes), HOST]
        discovery = nmap(args.nmap, *discover_opts)
        assert '1 host up' in discovery
        with TemporaryDirectory() as temp_dir:
            xml_path = Path(temp_dir) / 'tcp.xml'
            tcp = nmap(args.nmap, *tcp_opts, '-oX', str(xml_path))
            scan = ET.parse(xml_path).getroot()
        states = {int(port.get('portid')): port.find('state').get('state')
                  for port in scan.findall('host/ports/port')}
        remaining = scan.find('host/ports/extraports')
        missing_state = remaining.get('state') if remaining is not None else 'unknown'
        assert '1 host up' in tcp
        for node in nodes:
            node['tcp_bound'] = node['tcp_port'] in tcp_listeners
            node['udp_bound'] = node['udp_port'] in udp_listeners
            node['nmap_tcp'] = states.get(node['tcp_port'], missing_state)
            node['http_result'] = check_http(node['tcp_port'])
            node['udp_result'] = check_udp(node['udp_port'])
            assert node['nmap_tcp'] == ('open' if node['http'] else 'closed'), node
            assert node['tcp_bound'] == node['http'], node
            assert node['udp_bound'] == (node['udp_profile'] != 'closed'), node
            assert node['http_result'].startswith('HTTP 200') == node['http'], node
            if node['udp_profile'] == 'echo':
                assert node['udp_result'] == 'echo | aipos-lab8', node
            elif node['udp_profile'] == 'silent':
                assert node['udp_result'] == 'no reply (timeout)', node
                assert silent_receipts[node['udp_port']].is_set(), node
            else:
                assert node['udp_result'] in ('connection refused', 'no reply (timeout)'), node

    system = platform.system()
    if system == 'Darwin':
        system = 'macOS'
        version_number = platform.mac_ver()[0]
    else:
        version_number = platform.release()
    environment = f'{system} {version_number} ({platform.machine()})'
    version = nmap(args.nmap, '--version').splitlines()[0]
    print(environment, version, sep='\n')
    print('\n$ nmap ' + ' '.join(discover_opts), discovery, sep='\n')
    print('\n$ nmap ' + ' '.join(tcp_opts), tcp, sep='\n')
    print('\nLocal socket inventory (lsof, own fixture PID only)')
    print('TCP LISTEN: ' + ', '.join(map(str, sorted(tcp_listeners))))
    print('UDP bound: ' + ', '.join(map(str, sorted(udp_listeners))))
    print('\nApplication checks')
    for node in nodes:
        print(f'{node["name"]} | TCP {node["tcp_port"]}: {node["nmap_tcp"]} | '
              f'{node["http_result"]} | UDP {node["udp_port"]}: {node["udp_result"]}')
    print('Silent UDP fixture confirmed that it received the test datagram.')
    if args.json:
        data = {'environment':environment, 'nmap_version':version, 'nodes':nodes,
                'discovery_cmd':discover_opts, 'tcp_cmd':tcp_opts}
        args.json.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()

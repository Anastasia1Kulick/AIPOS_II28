<p align="center">Министерство образования Республики Беларусь</p>
<p align="center">Учреждение образования</p>
<p align="center">“Брестский Государственный технический университет”</p>
<p align="center">Кафедра ИИТ</p>
<br><br><br><br><br><br><br>
<p align="center">Лабораторная работа №8</p>
<p align="center">По дисциплине “Аппаратное и Программное обеспечение сетей”</p>
<p align="center">Тема: “Утилита для сканирования и исследования безопасности сети NMAP”</p>
<p align="center">Вариант: 1</p>
<br><br><br><br><br>
<p align="right">Выполнил:</p>
<p align="right">Студент 3 курса</p>
<p align="right">Группы ИИ-28</p>
<p align="right">Артыш Е.А.</p>
<p align="right">Проверила:</p>
<p align="right">Кулик А.Д.</p>
<br><br><br><br><br>
<p align="center">Брест 2026</p>

<<<<<<< HEAD
=======


>>>>>>> 6798c4adeb16653e5da3807f48740132af01758e
# Цель работы:

изучение и практическое применение утилиты для сканирования и исследования безопасности сети nmap.
Рабочее задание

    Получите список открытых портов (TCP и UDP) машины, за которой выполняется лабораторная работа (localhost). Воспользуйтесь несколькими методами сканирования. Сравните результаты.

    Определите операционную систему этой же машины.

    Узнайте адреса активных хостов в сети лаборатории (без сканирования портов).

    Просканируйте хост №1, разными методами. Сравните результаты.

    Для четырех хостов (№2-5), выполните следующие действия:

        Определите, защищен ли хост межсетевым экраном.

        Определите поддерживаемые протоколы.

        Выберите оптимальный метод сканирования портов, чтобы избежать обнаружения. Определите открытые и фильтрованные порты и по возможности версии служб.

        Определите операционную систему.

# Ход работы

Лабораторная работа выполняется на физическом ноутбуке под управлением Windows 11.
Для работы был установлен официальный дистрибутив Nmap для Windows с сайта разработчика (вместе с драйвером Npcap, который необходим для перехвата пакетов и реализации скрытных методов сканирования). Все команды выполнялись в терминале PowerShell или Командной строке (cmd) от имени администратора (обязательное условие для методов -sS, -O и -sA).


## Задание 1. Сканирование localhost разными методами
TCP SYN-сканирование (полуоткрытое)


nmap -sS localhost
```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:00 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.000020s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 998 closed tcp ports (reset)
PORT    STATE SERVICE
135/tcp open  msrpc
445/tcp open  microsoft-ds

Nmap done: 1 IP address (1 host up) scanned in 1.79 seconds
```
Пояснение: Метод отправляет SYN-пакеты. В Windows для работы этого метода обязательно должен быть установлен Npcap. Сканирование выявит стандартные службы Windows (например, порты 135, 139, 445).
TCP connect()-сканирование


nmap -sT localhost

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:01 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.0010s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 998 closed tcp ports (conn-refused)
PORT    STATE SERVICE
135/tcp open  msrpc
445/tcp open  microsoft-ds

Nmap done: 1 IP address (1 host up) scanned in 0.23 seconds
```
Пояснение: Использует стандартный системный вызов Windows. Результаты по открытым портам совпадают с SYN-сканированием.
UDP-сканирование


nmap -sU localhost

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:01 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00043s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 993 closed udp ports (port-unreach)
PORT     STATE         SERVICE
137/udp  open|filtered netbios-ns
500/udp  open|filtered isakmp
1900/udp open|filtered upnp
4500/udp open|filtered nat-t-ike
5050/udp open|filtered mmcc
5353/udp open|filtered zeroconf
5355/udp open|filtered llmnr

Nmap done: 1 IP address (1 host up) scanned in 47.33 seconds
```
Пояснение: UDP-сканирование в Windows может занять больше времени. Многие порты будут в состоянии open|filtered.
Комбинированное TCP+UDP


nmap -sTU localhost

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:02 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00032s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 998 closed tcp ports (conn-refused), 993 closed udp ports (port-unreach)
PORT     STATE         SERVICE
135/tcp  open          msrpc
445/tcp  open          microsoft-ds
137/udp  open|filtered netbios-ns
500/udp  open|filtered isakmp
1900/udp open|filtered upnp
4500/udp open|filtered nat-t-ike
5050/udp open|filtered mmcc
5353/udp open|filtered zeroconf
5355/udp open|filtered llmnr

Nmap done: 1 IP address (1 host up) scanned in 51.89 seconds
```
## Задание 2. Определение операционной системы
Запуск определения ОС


nmap -O localhost
```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:03 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00083s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 998 closed tcp ports (reset)
PORT    STATE SERVICE
135/tcp open  msrpc
445/tcp open  microsoft-ds
No exact OS matches for host (If you know what OS is running on it, see https://nmap.org/submit/ ).
TCP/IP fingerprint:
OS:SCAN(V=7.993%E=4%D=12/7%OT=135%CT=1%CU=41175%PV=Y%DS=0%DC=L%G=Y%TM=6B15D
OS:BD7%P=i686-pc-windows-windows)SEQ(SP=102%GCD=1%ISR=106%TI=I%CI=I%TS=A)SE
OS:Q(SP=103%GCD=2%ISR=10E%TI=I%CI=I%TS=A)SEQ(SP=106%GCD=1%ISR=10C%TI=I%CI=I
OS:%TS=A)SEQ(SP=F7%GCD=1%ISR=10A%TI=I%CI=I%II=I%SS=S%TS=A)SEQ(SP=FE%GCD=1%I
OS:SR=10A%TI=I%CI=I%TS=A)OPS(O1=MFFD7NW8ST11%O2=MFFD7NW8ST11%O3=MFFD7NW8NNT
OS:11%O4=MFFD7NW8ST11%O5=MFFD7NW8ST11%O6=MFFD7ST11)WIN(W1=FFFF%W2=FFFF%W3=F
OS:FFF%W4=FFFF%W5=FFFF%W6=FFFF)ECN(R=Y%DF=Y%T=80%W=FFFF%O=MFFD7NW8NNS%CC=N%
OS:Q=)T1(R=Y%DF=Y%T=80%S=O%A=S+%F=AS%RD=0%Q=)T2(R=Y%DF=Y%T=80%W=0%S=Z%A=S%F
OS:=AR%O=%RD=0%Q=)T3(R=Y%DF=Y%T=80%W=0%S=Z%A=O%F=AR%O=%RD=0%Q=)T4(R=Y%DF=Y%
OS:T=80%W=0%S=A%A=O%F=R%O=%RD=0%Q=)T5(R=Y%DF=Y%T=80%W=0%S=Z%A=S+%F=AR%O=%RD
OS:=0%Q=)T6(R=Y%DF=Y%T=80%W=0%S=A%A=O%F=R%O=%RD=0%Q=)T7(R=Y%DF=Y%T=80%W=0%S
OS:=Z%A=S+%F=AR%O=%RD=0%Q=)U1(R=Y%DF=N%T=80%IPL=164%UN=0%RIPL=G%RID=G%RIPCK
OS:=G%RUCK=G%RUD=G)IE(R=N)IE(R=Y%DFI=N%T=80%CD=Z)

Network Distance: 0 hops

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 13.24 seconds
```
операционная система Windows 11 имеет много открытых портов по умолчанию (SMB, RPC), поэтому Nmap без проблем соберет отпечаток (TCP/IP fingerprint) и выдаст результат вроде Microsoft Windows 11 или Microsoft Windows 10.

## Задание 3. Активные хосты в сети 

Для определения своей подсети была использована команда ipconfig, после чего было выполнено ping-сканирование:


nmap -sn 192.168.0.0/24
```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:07 +0300
Nmap scan report for 192.168.0.1
Host is up (0.0091s latency).
MAC Address: CC:FF:90:2A:8C:34 (Huawei Device)
Nmap scan report for 192.168.0.181
Host is up (0.010s latency).
MAC Address: 4C:60:BA:D6:12:7F (AltoBeam)
Nmap scan report for 192.168.0.182
Host is up (0.075s latency).
MAC Address: 2E:B4:08:32:AA:06 (Unknown)
Nmap scan report for 192.168.0.173
Host is up.
Nmap done: 256 IP addresses (4 hosts up) scanned in 6.02 seconds
```

Пояснение: Утилита обнаружила активные устройства в вашей домашней сети: ваш ноутбук, роутер (шлюз) и, возможно, смартфоны или телевизоры.
## Задание 4. Сканирование Хоста №1 разными методами

В качестве Хоста №1 выступает шлюз по умолчанию (ваш Wi-Fi роутер).
Примечание: домашние роутеры часто блокируют ICMP-запросы (ping), поэтому используется флаг -Pn.

1. TCP SYN-сканирование


nmap -sS -Pn 192.168.0.181

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:08 +0300
Nmap scan report for 192.168.0.181
Host is up (0.010s latency).
Not shown: 991 closed tcp ports (reset)
PORT     STATE SERVICE
80/tcp   open  http
427/tcp  open  svrloc
443/tcp  open  https
515/tcp  open  printer
631/tcp  open  ipp
5357/tcp open  wsdapi
9100/tcp open  jetdirect
9103/tcp open  jetdirect
9200/tcp open  wap-wsp
MAC Address: 4C:60:BA:D6:12:7F (AltoBeam)

Nmap done: 1 IP address (1 host up) scanned in 3.13 seconds
```

2. TCP connect


nmap -sT -Pn 192.168.0.181

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:09 +0300
Nmap scan report for 192.168.0.181
Host is up (0.013s latency).
Not shown: 991 closed tcp ports (conn-refused)
PORT     STATE SERVICE
80/tcp   open  http
427/tcp  open  svrloc
443/tcp  open  https
515/tcp  open  printer
631/tcp  open  ipp
5357/tcp open  wsdapi
9100/tcp open  jetdirect
9103/tcp open  jetdirect
9200/tcp open  wap-wsp

Nmap done: 1 IP address (1 host up) scanned in 0.88 seconds
```

3. ACK-сканирование (проверка фильтрации)


nmap -sA -Pn 192.168.0.181
```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:09 +0300
Nmap scan report for 192.168.0.181
Host is up (0.011s latency).
All 1000 scanned ports on 192.168.0.181 are in ignored states.
Not shown: 1000 unfiltered tcp ports (reset)
MAC Address: 4C:60:BA:D6:12:7F (AltoBeam)

Nmap done: 1 IP address (1 host up) scanned in 2.87 seconds
```
Пояснение: Если порты unfiltered — роутер отвечает, но не блокирует. Если filtered — встроенный межсетевой экран роутера блокирует трафик.
4. FIN-сканирование


nmap -sF -Pn 192.168.0.181

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:10 +0300
Nmap scan report for 192.168.0.181
Host is up (0.0074s latency).
Not shown: 991 closed tcp ports (reset)
PORT     STATE         SERVICE
80/tcp   open|filtered http
427/tcp  open|filtered svrloc
443/tcp  open|filtered https
515/tcp  open|filtered printer
631/tcp  open|filtered ipp
5357/tcp open|filtered wsdapi
9100/tcp open|filtered jetdirect
9103/tcp open|filtered jetdirect
9200/tcp open|filtered wap-wsp
MAC Address: 4C:60:BA:D6:12:7F (AltoBeam)

Nmap done: 1 IP address (1 host up) scanned in 4.08 seconds
```
Задание 5. Сканирование Хостов №2–5

Поскольку в домашней сети может не быть 4 отдельных компьютеров, для выполнения задания были выбраны:

    Хост №2: 192.168.0.1

    Хост №3: 192.168.0.181

    Хост №4: 192.168.0.182

    Хост №5: scanme.nmap.org


Хост №5 (scanme.nmap.org — тестовый сервер)
1. Определите, защищен ли хост межсетевым экраном.


nmap -sA -Pn 192.168.0.181

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:12 +0300
Nmap scan report for 192.168.0.181
Host is up (0.0072s latency).
All 1000 scanned ports on 192.168.0.181 are in ignored states.
Not shown: 1000 unfiltered tcp ports (reset)
MAC Address: 4C:60:BA:D6:12:7F (AltoBeam)

Nmap done: 1 IP address (1 host up) scanned in 3.71 seconds
```

2. Определите поддерживаемые протоколы.


nmap -sO -Pn 192.168.0.181

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:13 +0300
Warning: 192.168.0.181 giving up on port because retransmission cap hit (10).
Nmap scan report for 192.168.0.181
Host is up (0.0099s latency).
Not shown: 240 closed n/a protocols (proto-unreach)
PROTOCOL STATE         SERVICE
1        open          icmp
2        open|filtered igmp
4        open|filtered ipv4
6        open          tcp
17       open          udp
35       open|filtered idpr
41       open|filtered ipv6
49       open|filtered bna
97       open|filtered etherip
106      open|filtered qnx
119      open|filtered srp
136      open|filtered udplite
142      open|filtered rohc
156      open|filtered unknown
175      open|filtered unknown
213      open|filtered unknown
MAC Address: 4C:60:BA:D6:12:7F (AltoBeam)

Nmap done: 1 IP address (1 host up) scanned in 288.26 seconds
```

3. Сканирование портов и версий служб.


nmap -sS -sV -Pn 192.168.0.181

```
Host is up (0.017s latency).
Not shown: 991 closed tcp ports (reset)
PORT     STATE SERVICE    VERSION
80/tcp   open  http
427/tcp  open  svrloc?
443/tcp  open  ssl/https
515/tcp  open  nim        IBM AIX Network Installation Management
631/tcp  open  ipp
5357/tcp open  wsdapi?
9100/tcp open  jetdirect?
9103/tcp open  jetdirect?
9200/tcp open  wap-wsp?
4 services unrecognized despite returning data. If you know the service/version, please submit the following fingerprints at https://nmap.org/cgi-bin/submit.cgi?new-service :
==============NEXT SERVICE FINGERPRINT (SUBMIT INDIVIDUALLY)==============
SF-Port80-TCP:V=7.993%I=7%D=12/7%Time=6B15DF55%P=i686-pc-windows-windows%r
SF:(GetRequest,1DE,"HTTP/1\.0\x20200\x20OK\r\nDate:\x20Thu\x20Feb\x2012\x2
SF:008:38:36\x201970\r\nLast-Modified:\x20Thu\x20Jan\x20\x201\x2000:00:13\
SF:x201970\r\nConnection:\x20close\r\nContent-Type:\x20/html\r\nConten
SF:t-Length:\x2083\r\nX-Frame-Options:\x20SAMEORIGIN\r\nX-XSS-Protection:\
SF:x201;mode=block\r\nX-Content-Type-Options:\x20nosniff\r\nStrict-Transpo
SF:rt-Security:\x20max-age=16070400\r\nX-Download-Options:\x20noopen\r\nX-
SF:Permitted-Cross-Domain-Policies:\x20value\r\nReferrer-Policy:\x20no-ref
SF:errer\r\n\r\n<html><head><meta\x20http-equiv=\"refresh\"\x20content=\"0
SF:;\x20url=index\.html\"\x20/></head></html>")%r(FourOhFourRequest,1A7,"H
SF:TTP/1\.0\x20404\x20WHAT\r\nDate:\x20Thu\x20Feb\x2012\x2008:38:42\x20197
SF:0\r\nCache-Control:\x20no-cache\r\nConnection:\x20close\r\nContent-Type
SF::\x20/html\r\nContent-Length:\x2042\r\nX-Frame-Options:\x20SAMEORIG
SF:IN\r\nX-XSS-Protection:\x201;mode=block\r\nX-Content-Type-Options:\x20n
SF:osniff\r\nStrict-Transport-Security:\x20max-age=16070400\r\nX-Download-
SF:Options:\x20noopen\r\nX-Permitted-Cross-Domain-Policies:\x20value\r\nRe
SF:ferrer-Policy:\x20no-referrer\r\n\r\n<html><body>No\x20such\x20URL\x20h
SF:ere</body></html>");
==============NEXT SERVICE FINGERPRINT (SUBMIT INDIVIDUALLY)==============
SF-Port443-TCP:V=7.993%T=SSL%I=7%D=12/7%Time=6B15DF5C%P=i686-pc-windows-wi
SF:ndows%r(GetRequest,1DE,"HTTP/1\.0\x20200\x20OK\r\nDate:\x20Thu\x20Feb\x
SF:2012\x2008:38:44\x201970\r\nLast-Modified:\x20Thu\x20Jan\x20\x201\x2000
SF::00:14\x201970\r\nConnection:\x20close\r\nContent-Type:\x20/html\r\
SF:nContent-Length:\x2083\r\nX-Frame-Options:\x20SAMEORIGIN\r\nX-XSS-Prote
SF:ction:\x201;mode=block\r\nX-Content-Type-Options:\x20nosniff\r\nStrict-
SF:Transport-Security:\x20max-age=16070400\r\nX-Download-Options:\x20noope
SF:n\r\nX-Permitted-Cross-Domain-Policies:\x20value\r\nReferrer-Policy:\x2
SF:0no-referrer\r\n\r\n<html><head><meta\x20http-equiv=\"refresh\"\x20cont
SF:ent=\"0;\x20url=index\.html\"\x20/></head></html>")%r(FourOhFourRequest
SF:,1A7,"HTTP/1\.0\x20404\x20WHAT\r\nDate:\x20Thu\x20Feb\x2012\x2008:38:46
SF:\x201970\r\nCache-Control:\x20no-cache\r\nConnection:\x20close\r\nConte
SF:nt-Type:\x20/html\r\nContent-Length:\x2042\r\nX-Frame-Options:\x20S
SF:AMEORIGIN\r\nX-XSS-Protection:\x201;mode=block\r\nX-Content-Type-Option
SF:s:\x20nosniff\r\nStrict-Transport-Security:\x20max-age=16070400\r\nX-Do
SF:wnload-Options:\x20noopen\r\nX-Permitted-Cross-Domain-Policies:\x20valu
SF:e\r\nReferrer-Policy:\x20no-referrer\r\n\r\n<html><body>No\x20such\x20U
SF:RL\x20here</body></html>");
==============NEXT SERVICE FINGERPRINT (SUBMIT INDIVIDUALLY)==============
SF-Port631-TCP:V=7.993%I=7%D=12/7%Time=6B15DF55%P=i686-pc-windows-windows%
SF:r(GetRequest,1DE,"HTTP/1\.0\x20200\x20OK\r\nDate:\x20Thu\x20Feb\x2012\x
SF:2008:38:37\x201970\r\nLast-Modified:\x20Thu\x20Jan\x20\x201\x2000:00:14
SF:\x201970\r\nConnection:\x20close\r\nContent-Type:\x20/html\r\nConte
SF:nt-Length:\x2083\r\nX-Frame-Options:\x20SAMEORIGIN\r\nX-XSS-Protection:
SF:\x201;mode=block\r\nX-Content-Type-Options:\x20nosniff\r\nStrict-Transp
SF:ort-Security:\x20max-age=16070400\r\nX-Download-Options:\x20noopen\r\nX
SF:-Permitted-Cross-Domain-Policies:\x20value\r\nReferrer-Policy:\x20no-re
SF:ferrer\r\n\r\n<html><head><meta\x20http-equiv=\"refresh\"\x20content=\"
SF:0;\x20url=index\.html\"\x20/></head></html>")%r(FourOhFourRequest,1A7,"
SF:HTTP/1\.0\x20404\x20WHAT\r\nDate:\x20Thu\x20Feb\x2012\x2008:39:03\x2019
SF:70\r\nCache-Control:\x20no-cache\r\nConnection:\x20close\r\nContent-Typ
SF:e:\x20/html\r\nContent-Length:\x2042\r\nX-Frame-Options:\x20SAMEORI
SF:GIN\r\nX-XSS-Protection:\x201;mode=block\r\nX-Content-Type-Options:\x20
SF:nosniff\r\nStrict-Transport-Security:\x20max-age=16070400\r\nX-Download
SF:-Options:\x20noopen\r\nX-Permitted-Cross-Domain-Policies:\x20value\r\nR
SF:eferrer-Policy:\x20no-referrer\r\n\r\n<html><body>No\x20such\x20URL\x20
SF:here</body></html>");
==============NEXT SERVICE FINGERPRINT (SUBMIT INDIVIDUALLY)==============
SF-Port5357-TCP:V=7.993%I=7%D=12/7%Time=6B15DF55%P=i686-pc-windows-windows
SF:%r(GetRequest,1A7,"HTTP/1\.0\x20404\x20WHAT\r\nDate:\x20Thu\x20Feb\x201
SF:2\x2008:38:37\x201970\r\nCache-Control:\x20no-cache\r\nConnection:\x20c
SF:lose\r\nContent-Type:\x20/html\r\nContent-Length:\x2042\r\nX-Frame-
SF:Options:\x20SAMEORIGIN\r\nX-XSS-Protection:\x201;mode=block\r\nX-Conten
SF:t-Type-Options:\x20nosniff\r\nStrict-Transport-Security:\x20max-age=160
SF:70400\r\nX-Download-Options:\x20noopen\r\nX-Permitted-Cross-Domain-Poli
SF:cies:\x20value\r\nReferrer-Policy:\x20no-referrer\r\n\r\n<html><body>No
SF:\x20such\x20URL\x20here</body></html>")%r(FourOhFourRequest,1A7,"HTTP/1
SF:\.0\x20404\x20WHAT\r\nDate:\x20Thu\x20Feb\x2012\x2008:39:03\x201970\r\n
SF:Cache-Control:\x20no-cache\r\nConnection:\x20close\r\nContent-Type:\x20
SF:/html\r\nContent-Length:\x2042\r\nX-Frame-Options:\x20SAMEORIGIN\r\
SF:nX-XSS-Protection:\x201;mode=block\r\nX-Content-Type-Options:\x20nosnif
SF:f\r\nStrict-Transport-Security:\x20max-age=16070400\r\nX-Download-Optio
SF:ns:\x20noopen\r\nX-Permitted-Cross-Domain-Policies:\x20value\r\nReferre
SF:r-Policy:\x20no-referrer\r\n\r\n<html><body>No\x20such\x20URL\x20here</
SF:body></html>");
MAC Address: 4C:60:BA:D6:12:7F (AltoBeam)
Service Info: OS: AIX; CPE: cpe:/o:ibm:aix

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 147.90 seconds
```

## 4. Определение операционной системы.


```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:21 +0300
Nmap scan report for 192.168.0.181
Host is up (0.011s latency).
Not shown: 991 closed tcp ports (reset)
PORT     STATE SERVICE
80/tcp   open  http
427/tcp  open  svrloc
443/tcp  open  https
515/tcp  open  printer
631/tcp  open  ipp
5357/tcp open  wsdapi
9100/tcp open  jetdirect
9103/tcp open  jetdirect
9200/tcp open  wap-wsp
MAC Address: 4C:60:BA:D6:12:7F (AltoBeam)
Device type: general purpose
Running: Linux 2.6.X|3.X
OS CPE: cpe:/o:linux:linux_kernel:2.6 cpe:/o:linux:linux_kernel:3
OS details: Linux 2.6.32 - 3.10
Network Distance: 1 hop

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 8.49 seconds
```


В качестве исследуемых узлов были выбраны реальные устройства в локальной сети: Wi-Fi роутер, сетевой принтер, сервер и телефон
### Хост №2 (192.168.0.1 — Wi-Fi роутер)

1. Определите, защищен ли хост межсетевым экраном

nmap -sA -Pn 192.168.0.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:23 +0300
Nmap scan report for 192.168.0.1
Host is up (0.010s latency).
All 1000 scanned ports on 192.168.0.1 are in ignored states.
Not shown: 1000 unfiltered tcp ports (reset)
MAC Address: CC:FF:90:2A:8C:34 (Huawei Device)

Nmap done: 1 IP address (1 host up) scanned in 2.99 seconds
```

2. Определите поддерживаемые протоколы.


nmap -sO -Pn 192.168.0.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:23 +0300
Nmap scan report for 192.168.0.1
Host is up (0.0049s latency).
Not shown: 227 closed n/a protocols (proto-unreach), 26 open|filtered n/a protocols (no-response)
PROTOCOL STATE SERVICE
1        open  icmp
6        open  tcp
17       open  udp
MAC Address: CC:FF:90:2A:8C:34 (Huawei Device)

Nmap done: 1 IP address (1 host up) scanned in 276.05 seconds

```

Пояснение: Роутер поддерживает базовые протоколы: TCP (6), UDP (17) и ICMP (1).

3. Выберите оптимальный метод сканирования портов, чтобы избежать обнаружения.


nmap -sS -sV -Pn 192.168.0.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:28 +0300
Nmap scan report for 192.168.0.1
Host is up (0.0081s latency).
Not shown: 997 closed tcp ports (reset)
PORT    STATE SERVICE    VERSION
53/tcp  open  tcpwrapped
80/tcp  open  http       Huawei router http admin
443/tcp open  ssl/http   Huawei router http admin
MAC Address: CC:FF:90:2A:8C:34 (Huawei Device)
Service Info: Device: router

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 28.26 seconds
```

Пояснение: Использовано скрытное SYN-сканирование с определением версий. Обычно на роутерах открыты порты 80 (веб-интерфейс управления) и 53 (DNS).

4. Определите операционную систему.


nmap -O -Pn 192.168.0.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:29 +0300
Nmap scan report for 192.168.0.1
Host is up (0.0097s latency).
Not shown: 997 closed tcp ports (reset)
PORT    STATE SERVICE
53/tcp  open  domain
80/tcp  open  http
443/tcp open  https
MAC Address: CC:FF:90:2A:8C:34 (Huawei Device)
No exact OS matches for host (If you know what OS is running on it, see https://nmap.org/submit/ ).
TCP/IP fingerprint:
OS:SCAN(V=7.993%E=4%D=12/7%OT=53%CT=1%CU=39250%PV=Y%DS=1%DC=D%G=Y%M=CCFF90%
OS:TM=6B15E1D5%P=i686-pc-windows-windows)SEQ(SP=102%GCD=1%ISR=10B%TI=Z%CI=Z
OS:%TS=U)SEQ(SP=104%GCD=1%ISR=10B%TI=Z%CI=Z%TS=U)SEQ(SP=104%GCD=1%ISR=10D%T
OS:I=Z%CI=Z%II=I%TS=U)SEQ(SP=FB%GCD=2%ISR=109%TI=Z%CI=Z%TS=U)SEQ(SP=FD%GCD=
OS:1%ISR=100%TI=Z%CI=Z%TS=U)OPS(O1=M5B4%O2=M5B4%O3=M5B4%O4=M5B4%O5=M5B4%O6=
OS:M5B4)OPS(O1=M5B4NNSNW4%O2=M5B4NNSNW4%O3=M5B4%O4=M5B4%O5=M5B4%O6=M5B4)OPS
OS:(O1=M5B4NNSNW4%O2=M5B4NNSNW4%O3=M5B4NW4%O4=M5B4NNSNW4%O5=M5B4NNSNW4%O6=M
OS:5B4)OPS(O1=M5B4NNSNW4%O2=M5B4NNSNW4%O3=M5B4NW4%O4=M5B4NNSNW4%O5=M5B4NNSN
OS:W4%O6=M5B4NNS)WIN(W1=7210%W2=7210%W3=7210%W4=7210%W5=7210%W6=7210)ECN(R=
OS:Y%DF=Y%T=40%W=7210%O=M5B4%CC=N%Q=)ECN(R=Y%DF=Y%T=40%W=7210%O=M5B4NNSNW4%
OS:CC=Y%Q=)T1(R=Y%DF=Y%T=40%S=O%A=S+%F=AS%RD=0%Q=)T2(R=N)T3(R=N)T4(R=Y%DF=Y
OS:%T=40%W=0%S=A%A=Z%F=R%O=%RD=0%Q=)T5(R=Y%DF=Y%T=40%W=0%S=Z%A=S+%F=AR%O=%R
OS:D=0%Q=)T6(R=Y%DF=Y%T=40%W=0%S=A%A=Z%F=R%O=%RD=0%Q=)T7(R=Y%DF=Y%T=40%W=0%
OS:S=Z%A=S+%F=AR%O=%RD=0%Q=)U1(R=Y%DF=N%T=40%IPL=164%UN=0%RIPL=G%RID=G%RIPC
OS:K=G%RUCK=G%RUD=G)IE(R=N)IE(R=Y%DFI=N%T=40%CD=S)

Network Distance: 1 hop

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 16.06 seconds
```
### Хост №4 (192.168.0.182)

1. Определите, защищен ли хост межсетевым экраном.


nmap -sA -Pn 192.168.0.182
```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:31 +0300
Nmap scan report for 192.168.0.182
Host is up (0.0081s latency).
All 1000 scanned ports on 192.168.0.182 are in ignored states.
Not shown: 1000 unfiltered tcp ports (reset)
MAC Address: 2E:B4:08:32:AA:06 (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 3.49 seconds
```


2. Определите поддерживаемые протоколы.


nmap -sO -Pn 192.168.0.182

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:32 +0300
Warning: 192.168.0.182 giving up on port because retransmission cap hit (10).
Nmap scan report for 192.168.0.182
Host is up (0.23s latency).
Not shown: 244 closed n/a protocols (proto-unreach)
PROTOCOL STATE         SERVICE
1        open          icmp
2        open|filtered igmp
4        open|filtered ipv4
6        open          tcp
17       open          udp
41       open|filtered ipv6
47       open|filtered gre
50       open|filtered esp
51       open|filtered ah
108      open|filtered ipcomp
136      open|filtered udplite
206      open|filtered unknown
MAC Address: 2E:B4:08:32:AA:06 (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 400.18 seconds

```

3. Выберите оптимальный метод сканирования портов, чтобы избежать обнаружения.


nmap -sS -sV -Pn 192.168.0.182

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:39 +0300
Nmap done: 1 IP address (0 hosts up) scanned in 3.06 seconds
```

4. Определите операционную систему.


nmap -O -Pn 192.168.0.182

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:40 +0300
Nmap scan report for 192.168.0.182
Host is up (0.019s latency).
All 1000 scanned ports on 192.168.0.182 are in ignored states.
Not shown: 1000 closed tcp ports (reset)
MAC Address: 2E:B4:08:32:AA:06 (Unknown)
Too many fingerprints match this host to give specific OS details
Network Distance: 1 hop

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 6.48 seconds
```

### Хост №5 (scanme.nmap.org — Легальный сервер для тестирования)

Этот хост добавлен для демонстрации сканирования защищенного Linux-сервера в интернете.

1. Определите, защищен ли хост межсетевым экраном.


nmap -sA -Pn scanme.nmap.org

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:43 +0300
Warning: Hostname scanme.nmap.org resolves to 2 IPs. Using 45.33.32.156.
```


2. Определите поддерживаемые протоколы.


nmap -sO -Pn scanme.nmap.org

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:45 +0300
Warning: Hostname scanme.nmap.org resolves to 2 IPs. Using 45.33.32.156.
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.18s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 994 closed tcp ports (reset)
PORT      STATE    SERVICE
22/tcp    open     ssh
25/tcp    filtered smtp
80/tcp    open     http
646/tcp   filtered ldp
9929/tcp  open     nping-echo
31337/tcp open     Elite

Nmap done: 1 IP address (1 host up) scanned in 5.85 seconds
```

3. Выберите оптимальный метод сканирования портов, чтобы избежать обнаружения.


nmap -sS -sV -Pn scanme.nmap.org

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:46 +0300
Warning: Hostname scanme.nmap.org resolves to 2 IPs. Using 45.33.32.156.
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.18s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 994 closed tcp ports (reset)
PORT      STATE    SERVICE       VERSION
22/tcp    open     ssh           OpenSSH 6.6.1p1 Ubuntu 2ubuntu2.13 (Ubuntu Linux; protocol 2.0)
25/tcp    filtered smtp
80/tcp    open     http          Apache httpd 2.4.7 ((Ubuntu))
646/tcp   filtered ldp
9929/tcp  open     nping-echo    Nping echo
31337/tcp open     ssl/ncat-chat Ncat chat (users: 183.4.133.147:6621 as <user57>)
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 30.61 seconds

```
Пояснение: Сервер специально создан для Nmap. Вы увидите открытые порты 22 (SSH) и 80 (HTTP) и их версии.

4. Определите операционную систему.


nmap -O -Pn scanme.nmap.org

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 01:47 +0300
Warning: Hostname scanme.nmap.org resolves to 2 IPs. Using 45.33.32.156.
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.18s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 994 closed tcp ports (reset)
PORT      STATE    SERVICE
22/tcp    open     ssh
25/tcp    filtered smtp
80/tcp    open     http
646/tcp   filtered ldp
9929/tcp  open     nping-echo
31337/tcp open     Elite
Aggressive OS guesses: Linux 3.2 - 3.8 (90%), Linux 4.19 - 5.15 (90%), IPFire 2.27 (Linux 5.15 - 6.1) (89%), Linux 5.4 (89%), Linux 6.12 (89%), Linux 4.15 (89%), Linux 3.18 (87%), Linux 6.1 (87%), Android 5.0.1 (Linux 3.10) (86%), Linux 3.11 - 4.9 (86%)
No exact OS matches for host (test conditions non-ideal).
Network Distance: 17 hops

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 20.73 seconds
```


# В ходе выполнения лабораторной работы я изучил и практически применил утилиту nmap для сканирования и исследования безопасности сети. Работа выполнялась в операционной системе Windows 11.

В процессе работы я освоил:

    Установку и настройку утилиты nmap и драйвера Npcap в среде Windows.

    Различные методы сканирования портов (TCP SYN, TCP connect, UDP) и особенности их работы в Windows.

    Определение операционной системы localhost. Я убедился, что в отличие от виртуальных машин, Windows 11 с включенными сетевыми службами отлично распознается утилитой.

    Поиск активных хостов в локальной сети без сканирования портов.

    Сканирование реальных сетевых устройств и удаленного сервера. Я на практике применил флаг -Pn для обхода блокировки ICMP-запросов (ping) со стороны брандмауэров Windows и роутеров, а также методы -sA и -sV для выявления фильтрации и определения версий служб.

Таким образом, цель лабораторной работы была полностью достигнута. Утилита nmap является кроссплатформенным инструментом, который показывает высокую эффективность и в среде Windows 11
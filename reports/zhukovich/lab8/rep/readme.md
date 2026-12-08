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
<p align="right">Жукович Е.Д</p>
<p align="right">Проверила:</p>
<p align="right">Кулик А.Д.</p>
<br><br><br><br><br>
<p align="center">Брест 2026</p>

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
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 19:56 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.000088s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 993 closed tcp ports (reset)
PORT     STATE    SERVICE
53/tcp   filtered domain
135/tcp  open     msrpc
445/tcp  open     microsoft-ds
1024/tcp open     kdm
1042/tcp open     afrog
1043/tcp open     boinc
1434/tcp open     ms-sql-m

Nmap done: 1 IP address (1 host up) scanned in 1.62 seconds
```
Пояснение: Метод отправляет SYN-пакеты. В Windows для работы этого метода обязательно должен быть установлен Npcap. Сканирование выявит стандартные службы Windows (например, порты 135, 139, 445).
TCP connect()-сканирование


nmap -sT localhost

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 19:59 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00035s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 993 closed tcp ports (conn-refused)
PORT     STATE    SERVICE
53/tcp   filtered domain
135/tcp  open     msrpc
445/tcp  open     microsoft-ds
1024/tcp open     kdm
1042/tcp open     afrog
1043/tcp open     boinc
1434/tcp open     ms-sql-m

Nmap done: 1 IP address (1 host up) scanned in 0.34 seconds
```
Пояснение: Использует стандартный системный вызов Windows. Результаты по открытым портам совпадают с SYN-сканированием.
UDP-сканирование


nmap -sU localhost

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 20:01 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00013s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 992 closed udp ports (port-unreach)
PORT     STATE         SERVICE
53/udp   open|filtered domain
137/udp  open|filtered netbios-ns
500/udp  open|filtered isakmp
1900/udp open|filtered upnp
4500/udp open|filtered nat-t-ike
5050/udp open|filtered mmcc
5353/udp open|filtered zeroconf
5355/udp open|filtered llmnr

Nmap done: 1 IP address (1 host up) scanned in 49.38 seconds
```
Пояснение: UDP-сканирование в Windows может занять больше времени. Многие порты будут в состоянии open|filtered.
Комбинированное TCP+UDP


nmap -sTU localhost

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 20:03 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00026s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 993 closed tcp ports (conn-refused), 992 closed udp ports (port-unreach)
PORT     STATE         SERVICE
53/tcp   filtered      domain
135/tcp  open          msrpc
445/tcp  open          microsoft-ds
1024/tcp open          kdm
1042/tcp open          afrog
1043/tcp open          boinc
1434/tcp open          ms-sql-m
53/udp   open|filtered domain
137/udp  open|filtered netbios-ns
500/udp  open|filtered isakmp
1900/udp open|filtered upnp
4500/udp open|filtered nat-t-ike
5050/udp open|filtered mmcc
5353/udp open|filtered zeroconf
5355/udp open|filtered llmnr

Nmap done: 1 IP address (1 host up) scanned in 51.46 seconds
```
## Задание 2. Определение операционной системы
Запуск определения ОС


nmap -O localhost

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 20:05 +0300
Warning: Hostname localhost resolves to 2 IPs. Using 127.0.0.1.
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00033s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 993 closed tcp ports (reset)
PORT     STATE    SERVICE
53/tcp   filtered domain
135/tcp  open     msrpc
445/tcp  open     microsoft-ds
1024/tcp open     kdm
1042/tcp open     afrog
1043/tcp open     boinc
1434/tcp open     ms-sql-m
Device type: general purpose
Running: Microsoft Windows 10|11
OS CPE: cpe:/o:microsoft:windows_10 cpe:/o:microsoft:windows_11
OS details: Microsoft Windows 10 1607 - 11 23H2
Network Distance: 0 hops

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 2.58 seconds
```
операционная система Windows 11 имеет много открытых портов по умолчанию (SMB, RPC), поэтому Nmap без проблем соберет отпечаток (TCP/IP fingerprint) и выдаст результат вроде Microsoft Windows 11 или Microsoft Windows 10.

## Задание 3. Активные хосты в сети 

Для определения своей подсети была использована команда ipconfig, после чего было выполнено ping-сканирование:


nmap -sn 192.168.0.0/24
```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 20:15 +0300
Nmap scan report for XiaoQiang (192.168.31.1)
Host is up (0.0022s latency).
MAC Address: 8C:DE:F9:C1:7B:C5 (Beijing Xiaomi Mobile Software)
Nmap scan report for 192.168.31.247
Host is up.
Nmap done: 256 IP addresses (2 hosts up) scanned in 2.66 seconds
```

Пояснение: Утилита обнаружила активные устройства в вашей домашней сети: ваш ноутбук, роутер (шлюз) и, возможно, смартфоны или телевизоры.
## Задание 4. Сканирование Хоста №1 разными методами

В качестве Хоста №1 выступает шлюз по умолчанию (ваш Wi-Fi роутер).
Примечание: домашние роутеры часто блокируют ICMP-запросы (ping), поэтому используется флаг -Pn.

1. TCP SYN-сканирование


nmap -sS -Pn 192.168.31.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:09 +0300
Nmap scan report for XiaoQiang (192.168.31.1)
Host is up (0.0054s latency).
Not shown: 992 closed tcp ports (reset)
PORT     STATE SERVICE
53/tcp   open  domain
80/tcp   open  http
443/tcp  open  https
8192/tcp open  sophos
8193/tcp open  sophos
8383/tcp open  m2mservices
8443/tcp open  https-alt
8899/tcp open  ospf-lite
MAC Address: 8C:DE:F9:C1:7B:C5 (Beijing Xiaomi Mobile Software)

Nmap done: 1 IP address (1 host up) scanned in 2.87 seconds
```

2. TCP connect


nmap -sT -Pn 192.168.31.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:10 +0300
Nmap scan report for XiaoQiang (192.168.31.1)
Host is up (0.0072s latency).
Not shown: 992 closed tcp ports (conn-refused)
PORT     STATE SERVICE
53/tcp   open  domain
80/tcp   open  http
443/tcp  open  https
8192/tcp open  sophos
8193/tcp open  sophos
8383/tcp open  m2mservices
8443/tcp open  https-alt
8899/tcp open  ospf-lite

Nmap done: 1 IP address (1 host up) scanned in 2.11 seconds
```

3. ACK-сканирование (проверка фильтрации)


nmap -sA -Pn 192.168.31.1
```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:11 +0300
Nmap scan report for XiaoQiang (192.168.31.1)
Host is up (0.0049s latency).
All 1000 scanned ports on XiaoQiang (192.168.31.1) are in ignored states.
Not shown: 1000 unfiltered tcp ports (reset)
MAC Address: 8C:DE:F9:C1:7B:C5 (Beijing Xiaomi Mobile Software)

Nmap done: 1 IP address (1 host up) scanned in 1.58 seconds
```
Пояснение: Если порты unfiltered — роутер отвечает, но не блокирует. Если filtered — встроенный межсетевой экран роутера блокирует трафик.

4. FIN-сканирование


nmap -sF -Pn 192.168.31.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:11 +0300
Nmap scan report for XiaoQiang (192.168.31.1)
Host is up (0.00s latency).
All 1000 scanned ports on XiaoQiang (192.168.31.1) are in ignored states.
Not shown: 1000 open|filtered tcp ports (no-response)
MAC Address: 8C:DE:F9:C1:7B:C5 (Beijing Xiaomi Mobile Software)

Nmap done: 1 IP address (1 host up) scanned in 22.90 seconds
```
Задание 5. Сканирование Хостов №2–5

Поскольку в домашней сети может не быть 4 отдельных компьютеров, для выполнения задания были выбраны:

    Хост №2: 192.168.31.84

    Хост №3: 192.168.31.144

    Хост №4: 1.1.1.1

    Хост №5: scanme.nmap.org


### Хост №2 (scanme.nmap.org — тестовый сервер)
1. Определите, защищен ли хост межсетевым экраном.


nmap -sA -Pn 192.168.31.84

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:14 +0300
Nmap scan report for 192.168.31.84
Host is up (0.0060s latency).
All 1000 scanned ports on 192.168.31.84 are in ignored states.
Not shown: 1000 unfiltered tcp ports (reset)
MAC Address: DA:28:7B:89:C7:19 (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 1.05 seconds
```

2. Определите поддерживаемые протоколы.


nmap -sO -Pn 192.168.31.84

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:14 +0300
Nmap scan report for 192.168.31.84
Host is up (0.27s latency).
Not shown: 253 open|filtered n/a protocols (no-response)
PROTOCOL STATE SERVICE
1        open  icmp
6        open  tcp
17       open  udp
MAC Address: DA:28:7B:89:C7:19 (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 22.91 seconds
```

3. Сканирование портов и версий служб.


nmap -sS -sV -Pn 192.168.31.84

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:15 +0300
Nmap scan report for 192.168.31.84
Host is up (0.0069s latency).
Not shown: 998 closed tcp ports (reset)
PORT      STATE SERVICE    VERSION
49152/tcp open  tcpwrapped
62078/tcp open  tcpwrapped
MAC Address: DA:28:7B:89:C7:19 (Unknown)

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 1.32 seconds
```
4. Определите операционную систему.

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:17 +0300
Nmap scan report for 192.168.31.84
Host is up (0.0043s latency).
Not shown: 998 closed tcp ports (reset)
PORT      STATE SERVICE
49152/tcp open  unknown
62078/tcp open  iphone-sync
MAC Address: DA:28:7B:89:C7:19 (Unknown)
Device type: general purpose|phone
Running: Apple macOS 11.X|12.X|13.X, Apple iOS 16.X
OS CPE: cpe:/o:apple:mac_os_x:11 cpe:/o:apple:mac_os_x:12 cpe:/o:apple:mac_os_x:13 cpe:/o:apple:iphone_os:16
OS details: Apple macOS 11 (Big Sur) - 13 (Ventura) or iOS 16 (Darwin 20.6.0 - 22.4.0)
Network Distance: 1 hop

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 2.53 seconds
```


В качестве исследуемых узлов были выбраны реальные устройства в локальной сети: Wi-Fi роутер, сетевой принтер, сервер и телефон

### Хост №3 (192.168.0.1 — Wi-Fi роутер)

1. Определите, защищен ли хост межсетевым экраном

nmap -sA -Pn 192.168.31.144

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:18 +0300
Nmap scan report for 192.168.31.144
Host is up (0.0066s latency).
Not shown: 999 unfiltered tcp ports (reset)
PORT      STATE    SERVICE
51103/tcp filtered unknown
MAC Address: CA:5B:86:69:24:99 (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 2.11 seconds
```

2. Определите поддерживаемые протоколы.


nmap -sO -Pn 192.168.31.144

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:18 +0300
Nmap scan report for 192.168.31.144
Host is up (0.0040s latency).
All 256 scanned ports on 192.168.31.144 are in ignored states.
Not shown: 256 open|filtered n/a protocols (no-response)
MAC Address: CA:5B:86:69:24:99 (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 7.40 seconds

```

Пояснение: Роутер поддерживает базовые протоколы: TCP (6), UDP (17) и ICMP (1).

3. Выберите оптимальный метод сканирования портов, чтобы избежать обнаружения.


nmap -sS -sV -Pn 192.168.31.144

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:19 +0300
Nmap scan report for 192.168.31.144
Host is up (0.011s latency).
Not shown: 998 closed tcp ports (reset)
PORT      STATE    SERVICE    VERSION
51103/tcp filtered unknown
62078/tcp open     tcpwrapped
MAC Address: CA:5B:86:69:24:99 (Unknown)

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 2.34 seconds
```

Пояснение: Использовано скрытное SYN-сканирование с определением версий. Обычно на роутерах открыты порты 80 (веб-интерфейс управления) и 53 (DNS).

4. Определите операционную систему.


nmap -O -Pn 192.168.31.144

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:19 +0300
Nmap done: 1 IP address (0 hosts up) scanned in 1.74 seconds
```
### Хост №4 (192.168.0.182)

1. Определите, защищен ли хост межсетевым экраном.


nmap -sA -Pn 1.1.1.1
```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:21 +0300
Nmap scan report for one.one.one.one (1.1.1.1)
Host is up (0.020s latency).
All 1000 scanned ports on one.one.one.one (1.1.1.1) are in ignored states.
Not shown: 1000 unfiltered tcp ports (reset)

Nmap done: 1 IP address (1 host up) scanned in 0.64 seconds
```


2. Определите поддерживаемые протоколы.


nmap -sO -Pn 1.1.1.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:21 +0300
Nmap scan report for one.one.one.one (1.1.1.1)
Host is up (0.015s latency).
Not shown: 253 open|filtered n/a protocols (no-response)
PROTOCOL STATE  SERVICE
1        open   icmp
6        open   tcp
58       closed ipv6-icmp

Nmap done: 1 IP address (1 host up) scanned in 8.18 seconds

```

3. Выберите оптимальный метод сканирования портов, чтобы избежать обнаружения.


nmap -sS -sV -Pn 1.1.1.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:22 +0300
Nmap scan report for one.one.one.one (1.1.1.1)
Host is up (0.015s latency).
Not shown: 995 filtered tcp ports (no-response)
PORT     STATE SERVICE  VERSION
53/tcp   open  domain   Unbound
80/tcp   open  http     Cloudflare http proxy
443/tcp  open  ssl/http Cloudflare http proxy
8080/tcp open  http     Cloudflare http proxy
8443/tcp open  ssl/http Cloudflare http proxy

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 19.83 seconds
```

4. Определите операционную систему.


nmap -O -Pn 1.1.1.1

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:22 +0300
Nmap scan report for one.one.one.one (1.1.1.1)
Host is up (0.052s latency).
Not shown: 995 filtered tcp ports (no-response)
PORT     STATE SERVICE
53/tcp   open  domain
80/tcp   open  http
443/tcp  open  https
8080/tcp open  http-proxy
8443/tcp open  https-alt
Warning: OSScan results may be unreliable because we could not find at least 1 open and 1 closed port
Aggressive OS guesses: Apple iOS 14.0 - 15.6 or tvOS 14.3 - 16.1 (Darwin 20.0.0 - 22.1.0) (89%), Apple iOS 15.7 (Darwin 21.7.0) (89%), Apple iOS 17 (89%), Apple iOS 26.1 (89%), Apple macOS 11 (Big Sur) - 13 (Ventura) or iOS 16 (Darwin 20.6.0 - 22.4.0) (89%), Apple macOS 14.3 (Sonoma) (Darwin 23.3.0) (89%), Apple macOS 14.6 (Sonoma) (Darwin 23.6.0) (89%), Apple macOS 26.1 (Tahoe) (Darwin 25.1.0) (89%), FreeBSD 11.0-RELEASE (89%), FreeBSD 11.0-STABLE (89%)
No exact OS matches for host (test conditions non-ideal).

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 9.72 seconds
```

### Хост №5 (scanme.nmap.org — Легальный сервер для тестирования)

Этот хост добавлен для демонстрации сканирования защищенного Linux-сервера в интернете.

1. Определите, защищен ли хост межсетевым экраном.


nmap -sA -Pn scanme.nmap.org

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:23 +0300
Warning: Hostname scanme.nmap.org resolves to 2 IPs. Using 45.33.32.156.
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.18s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 999 unfiltered tcp ports (reset)
PORT    STATE    SERVICE
646/tcp filtered ldp

Nmap done: 1 IP address (1 host up) scanned in 5.48 seconds

```


2. Определите поддерживаемые протоколы.


nmap -sO -Pn scanme.nmap.org

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:23 +0300
Warning: Hostname scanme.nmap.org resolves to 2 IPs. Using 45.33.32.156.
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.18s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 230 closed n/a protocols (proto-unreach)
PROTOCOL STATE         SERVICE
1        open          icmp
2        open|filtered igmp
4        open|filtered ipv4
6        open          tcp
17       open          udp
41       open|filtered ipv6
42       open|filtered sdrp
47       open|filtered gre
50       open|filtered esp
51       open|filtered ah
58       open|filtered ipv6-icmp
65       open|filtered kryptolan
93       open|filtered ax.25
103      open|filtered pim
108      open|filtered ipcomp
131      open|filtered pipe
132      open          sctp
137      open|filtered mpls-in-ip
144      open|filtered aggfrag
145      open|filtered nsh
163      open|filtered unknown
187      open|filtered unknown
192      open|filtered unknown
221      open|filtered unknown
225      open|filtered unknown
239      open|filtered unknown

Nmap done: 1 IP address (1 host up) scanned in 245.21 seconds
```

3. Выберите оптимальный метод сканирования портов, чтобы избежать обнаружения.


nmap -sS -sV -Pn scanme.nmap.org

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:29 +0300
Warning: Hostname scanme.nmap.org resolves to 2 IPs. Using 45.33.32.156.
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.18s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 995 closed tcp ports (reset)
PORT      STATE    SERVICE       VERSION
22/tcp    open     ssh           OpenSSH 6.6.1p1 Ubuntu 2ubuntu2.13 (Ubuntu Linux; protocol 2.0)
80/tcp    open     http          Apache httpd 2.4.7 ((Ubuntu))
646/tcp   filtered ldp
9929/tcp  open     nping-echo    Nping echo
31337/tcp open     ssl/ncat-chat Ncat chat (users: 131.145.168.63:4916 as <user25>)
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 29.59 seconds

```
Пояснение: Сервер специально создан для Nmap. Вы увидите открытые порты 22 (SSH) и 80 (HTTP) и их версии.

4. Определите операционную систему.


nmap -O -Pn scanme.nmap.org

```
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-07 21:29 +0300
Warning: Hostname scanme.nmap.org resolves to 2 IPs. Using 45.33.32.156.
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.21s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 995 closed tcp ports (reset)
PORT      STATE    SERVICE
22/tcp    open     ssh
80/tcp    open     http
646/tcp   filtered ldp
9929/tcp  open     nping-echo
31337/tcp open     Elite
Aggressive OS guesses: Linux 4.15 - 5.19 (94%), HP P2000 G3 NAS device (93%), Linux 2.6.32 - 3.13 (93%), Linux 5.0 - 5.14 (93%), OpenWrt 22.03 (Linux 5.10) (93%), MikroTik RouterOS 7.2 - 7.5 (Linux 5.6.3) (93%), Linux 5.0 (92%), Linux 6.18 (92%), FreeBSD 12.0-RELEASE - 12.1-RELEASE (91%), Android 9 - 11 (Linux 4.9 - 4.14) (90%)
No exact OS matches for host (test conditions non-ideal).
Network Distance: 16 hops

OS detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 9.81 seconds
```


# В ходе выполнения лабораторной работы я изучила и практически применил утилиту nmap для сканирования и исследования безопасности сети. Работа выполнялась в операционной системе Windows 11.

В процессе работы я освоил:

    Установку и настройку утилиты nmap и драйвера Npcap в среде Windows.

    Различные методы сканирования портов (TCP SYN, TCP connect, UDP) и особенности их работы в Windows.

    Определение операционной системы localhost. Я убедился, что в отличие от виртуальных машин, Windows 11 с включенными сетевыми службами отлично распознается утилитой.

    Поиск активных хостов в локальной сети без сканирования портов.

    Сканирование реальных сетевых устройств и удаленного сервера. Я на практике применил флаг -Pn для обхода блокировки ICMP-запросов (ping) со стороны брандмауэров Windows и роутеров, а также методы -sA и -sV для выявления фильтрации и определения версий служб.

Таким образом, цель лабораторной работы была полностью достигнута. Утилита nmap является кроссплатформенным инструментом, который показывает высокую эффективность и в среде Windows 11
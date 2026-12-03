<p align="center">Министерство образования Республики Беларусь</p>
<p align="center">Учреждение образования</p>
<p align="center">“Брестский Государственный технический университет”</p>
<p align="center">Кафедра ИИТ</p>
<br><br><br><br><br><br><br>
<p align="center">Лабораторная работа №7</p>
<p align="center">По дисциплине “Аппаратное и Программное обеспечение сетей”</p>
<p align="center">Тема: “Настройка маршрута по умолчанию на устройствах Cisco.”</p>
<p align="center">Вариант: 8</p>
<br><br><br><br><br>
<p align="right">Выполнил:</p>
<p align="right">Студент 3 курса</p>
<p align="right">Группы ИИ-28</p>
<p align="right">Артыш Е.А.</p>
<p align="right">Проверила:</p>
<p align="right">Кулик А.Д.</p>
<br><br><br><br><br>
<p align="center">Брест 2021</p>

# Цель работы

Настроить на устройстве R3 маршрут по умолчанию, распространить его по всей сети с помощью протокола RIP и с помощью команд `show` и утилиты `ping` убедиться, что взаимодействие конечных устройств обеспечено.

# Краткие теоретические сведения

Маршрут по умолчанию (default route) — это маршрут к сети `0.0.0.0/0`. Он используется маршрутизатором в том случае, если в таблице маршрутизации нет более конкретного маршрута к сети назначения. В таблице маршрутизации Cisco такой маршрут обозначается `S*` (статический маршрут по умолчанию) или `R*` (маршрут по умолчанию, полученный по RIP). Маршрутизатор, у которого есть маршрут по умолчанию, называют шлюзом последней надежды (gateway of last resort).

Статический маршрут по умолчанию задаётся командой:

```text
ip route 0.0.0.0 0.0.0.0 <next-hop | exit-interface>
```

Например, в данной работе на R3 используется команда:

```text
ip route 0.0.0.0 0.0.0.0 FastEthernet0/0
```

Чтобы передать маршрут по умолчанию другим маршрутизаторам по протоколу RIP, на пограничном маршрутизаторе в режиме `router rip` выполняется команда `default-information originate`. После этого остальные маршрутизаторы получают маршрут `0.0.0.0/0` по RIP и используют его для сетей, которые не анонсируются в RIP.

В работе используется схема, аналогичная `lab6-a.pdf`: сеть `192.168.3.0/24` (в примере — сеть web-сервера) не включается в RIP. Маршрутизатор R3 имеет маршрут по умолчанию в эту сеть и распространяет его по всей сети.

# Задание 1. Изучение методики на примере lab6-a.pdf

## 1.1. Схема сети и таблица адресов

Схема сети из методички:

![](../image/topology_of_network_1.png)

Таблица сетевых адресов:

![](../image/spreedsheet_of_network_adresses.png)

## 1.2. Настройка интерфейсов

На компьютерах PC1 и PC2 адреса заданы статически, в качестве шлюза указан адрес соответствующего интерфейса маршрутизатора.

Конфигурация PC1:

![](../image/ipconfiguration_PC1.png)

Конфигурация PC2:

![](../image/ipconfiguration_PC2.png)

На маршрутизаторах R1 и R2 адреса назначены на интерфейсы в соответствии с таблицей.

Конфигурация FastEthernet0/0 на R1:

![](../image/fa0_0_R1.png)

Конфигурация Serial0/0/0 на R1:

![](../image/serial0_0_R1.png)

Конфигурация FastEthernet0/1 на R1:

![](../image/fa0_1_R1.png)

Конфигурация FastEthernet0/0 на R2:

![](../image/fa0_0_R2.png)

Конфигурация FastEthernet0/1 на R2:

![](../image/fa0_1_R2.png)

Конфигурация R3 аналогична: на FastEthernet0/0 задан адрес `192.168.3.1/24`, на Serial0/0/0 — `10.0.0.10/30`, на Serial0/0/1 — `10.0.0.5/30`.

## 1.3. Проверка интерфейсов

Командой `show ip interface brief` проверено состояние интерфейсов. Все используемые интерфейсы находятся в состоянии `up/up`.

![](../image/brief_R1.png)

Аналогичный результат получен на R2 и R3.

## 1.4. Настройка RIP

Для обмена маршрутной информацией на маршрутизаторах настроен RIP версии 2:

```text
R1(config)# router rip
R1(config-router)# version 2
R1(config-router)# no auto-summary
R1(config-router)# network 192.168.1.0
R1(config-router)# network 10.0.0.0
R1(config-router)# network 10.0.0.8
R1(config-router)# exit

R2(config)# router rip
R2(config-router)# version 2
R2(config-router)# no auto-summary
R2(config-router)# network 192.168.2.0
R2(config-router)# network 10.0.0.0
R2(config-router)# network 10.0.0.4
R2(config-router)# exit

R3(config)# router rip
R3(config-router)# version 2
R3(config-router)# no auto-summary
R3(config-router)# network 10.0.0.4
R3(config-router)# network 10.0.0.8
R3(config-router)# exit
```

Сеть `192.168.3.0/24` в RIP не включается: она должна быть доступна через маршрут по умолчанию.

## 1.5. Настройка маршрута по умолчанию на R3

На маршрутизаторе R3 настроен статический маршрут по умолчанию через интерфейс FastEthernet0/0:

```text
R3(config)# ip route 0.0.0.0 0.0.0.0 FastEthernet0/0
```

Проверка появления маршрута в таблице маршрутизации:

```text
R3# show ip route
Codes: C - connected, S - static, I - IGRP, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 0.0.0.0 to network 0.0.0.0

     10.0.0.0/30 is subnetted, 3 subnets
R       10.0.0.0 [120/1] via 10.0.0.9, 00:00:01, Serial0/0/0
                 [120/1] via 10.0.0.6, 00:00:03, Serial0/0/1
C       10.0.0.4 is directly connected, Serial0/0/1
C       10.0.0.8 is directly connected, Serial0/0/0
R    192.168.1.0/24 [120/1] via 10.0.0.9, 00:00:01, Serial0/0/0
R    192.168.2.0/24 [120/1] via 10.0.0.6, 00:00:03, Serial0/0/1
C    192.168.3.0/24 is directly connected, FastEthernet0/0
S*   0.0.0.0/0 is directly connected, FastEthernet0/0
```

## 1.6. Распространение маршрута по умолчанию

Чтобы остальные маршрутизаторы узнали маршрут по умолчанию, на R3 в режиме `router rip` выполнена команда `default-information originate`:

```text
R3(config)# router rip
R3(config-router)# default-information originate
R3(config-router)# end
```

После этого маршрут по умолчанию появился в таблицах маршрутизации R1 и R2:

```text
R1# show ip route
[output omitted]

Gateway of last resort is 10.0.0.10 to network 0.0.0.0

     10.0.0.0/30 is subnetted, 3 subnets
C       10.0.0.0 is directly connected, FastEthernet0/1
R       10.0.0.4 [120/1] via 10.0.0.2, 00:00:18, FastEthernet0/1
                 [120/1] via 10.0.0.10, 00:00:05, Serial0/0/0
C       10.0.0.8 is directly connected, Serial0/0/0
C    192.168.1.0/24 is directly connected, FastEthernet0/0
R    192.168.2.0/24 [120/1] via 10.0.0.2, 00:00:18, FastEthernet0/1
R*   0.0.0.0/0 [120/1] via 10.0.0.10, 00:00:05, Serial0/0/0
```

```text
R2# show ip route
[output omitted]

Gateway of last resort is 10.0.0.5 to network 0.0.0.0

     10.0.0.0/30 is subnetted, 3 subnets
C       10.0.0.0 is directly connected, FastEthernet0/1
C       10.0.0.4 is directly connected, Serial0/0/1
R       10.0.0.8 [120/1] via 10.0.0.1, 00:00:21, FastEthernet0/1
                 [120/1] via 10.0.0.5, 00:00:21, Serial0/0/1
R    192.168.1.0/24 [120/1] via 10.0.0.1, 00:00:21, FastEthernet0/1
C    192.168.2.0/24 is directly connected, FastEthernet0/0
R*   0.0.0.0/0 [120/1] via 10.0.0.5, 00:00:21, Serial0/0/1
```

## 1.7. Проверка взаимодействия

С компьютера PC1 выполнена проверка доступности web-сервера `192.168.3.10`:

![](../image/ping_PC1.png)

При первом использовании команды `ping` из-за особенностей работы протокола ARP может быть потерян один пакет. Далее в браузере PC1 открыт адрес web-сервера:

![](../image/webpage.png)

Страница загрузилась, следовательно, маршрут по умолчанию настроен и распространяется правильно.

## 1.8. Сохранение конфигурации

Для сохранения настроек в энергонезависимую память на маршрутизаторах выполнена команда `copy running-config startup-config`:

![](../image/copy_config.png)

# Задание 2. Сеть варианта 8

## 2.1. Схема сети

Собрана схема сети согласно варианту 8. В качестве внешней сети, которая не анонсируется в RIP, выбрана сеть `192.168.3.0/24`, подключённая к R3. Это аналог сети web-сервера `192.168.3.0/24` из `lab6-a.pdf`: именно через маршрут по умолчанию остальные маршрутизаторы должны получать доступ к этой сети.

![](../image/topology_variant8.png)

Примечание: в задании ПК, подключённый к R3, обозначен как P2; для однозначности в отчёте он называется P3.

## 2.2. Таблица сетевых адресов

Адресация построена по аналогии с `lab6-a.pdf`: локальные сети — `/24`, последовательные каналы между маршрутизаторами — `/30`.

| Устройство | Интерфейс | IP-адрес | Маска | Шлюз по умолчанию |
| :--- | :--- | :--- | :--- | :--- |
| R1 | Fa0/0 | 192.168.1.1 | 255.255.255.0 | — |
| R1 | Se0/0/0 | 10.0.0.1 | 255.255.255.252 | — |
| R2 | Fa0/0 | 192.168.2.1 | 255.255.255.0 | — |
| R2 | Se0/0/0 | 10.0.0.2 | 255.255.255.252 | — |
| R2 | Se0/0/1 | 10.0.0.5 | 255.255.255.252 | — |
| R3 | Fa0/0 | 192.168.3.1 | 255.255.255.0 | — |
| R3 | Se0/0/0 | 10.0.0.6 | 255.255.255.252 | — |
| R3 | Se0/0/1 | 10.0.0.9 | 255.255.255.252 | — |
| R4 | Fa0/0 | 192.168.4.1 | 255.255.255.0 | — |
| R4 | Se0/0/0 | 10.0.0.10 | 255.255.255.252 | — |
| P1 | Fa0 | 192.168.1.10 | 255.255.255.0 | 192.168.1.1 |
| P2 | Fa0 | 192.168.2.10 | 255.255.255.0 | 192.168.2.1 |
| P3 | Fa0 | 192.168.3.10 | 255.255.255.0 | 192.168.3.1 |
| P4 | Fa0 | 192.168.4.10 | 255.255.255.0 | 192.168.4.1 |

## 2.3. Настройка интерфейсов маршрутизаторов

На маршрутизаторах заданы адреса интерфейсов и включены интерфейсы командой `no shutdown`.

R1:

```text
R1> enable
R1# configure terminal
R1(config)# interface FastEthernet0/0
R1(config-if)# ip address 192.168.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface Serial0/0/0
R1(config-if)# ip address 10.0.0.1 255.255.255.252
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# end
```

R2:

```text
R2> enable
R2# configure terminal
R2(config)# interface FastEthernet0/0
R2(config-if)# ip address 192.168.2.1 255.255.255.0
R2(config-if)# no shutdown
R2(config-if)# exit
R2(config)# interface Serial0/0/0
R2(config-if)# ip address 10.0.0.2 255.255.255.252
R2(config-if)# no shutdown
R2(config-if)# exit
R2(config)# interface Serial0/0/1
R2(config-if)# ip address 10.0.0.5 255.255.255.252
R2(config-if)# no shutdown
R2(config-if)# exit
R2(config)# end
```

R3:

```text
R3> enable
R3# configure terminal
R3(config)# interface FastEthernet0/0
R3(config-if)# ip address 192.168.3.1 255.255.255.0
R3(config-if)# no shutdown
R3(config-if)# exit
R3(config)# interface Serial0/0/0
R3(config-if)# ip address 10.0.0.6 255.255.255.252
R3(config-if)# no shutdown
R3(config-if)# exit
R3(config)# interface Serial0/0/1
R3(config-if)# ip address 10.0.0.9 255.255.255.252
R3(config-if)# no shutdown
R3(config-if)# exit
R3(config)# end
```

R4:

```text
R4> enable
R4# configure terminal
R4(config)# interface FastEthernet0/0
R4(config-if)# ip address 192.168.4.1 255.255.255.0
R4(config-if)# no shutdown
R4(config-if)# exit
R4(config)# interface Serial0/0/0
R4(config-if)# ip address 10.0.0.10 255.255.255.252
R4(config-if)# no shutdown
R4(config-if)# exit
R4(config)# end
```

Если интерфейс Serial является DCE (в Packet Tracer это видно по значку часов на кабеле), на нём дополнительно задаётся тактовая частота. Например:

```text
R2(config)# interface Serial0/0/0
R2(config-if)# clock rate 64000
R3(config)# interface Serial0/0/0
R3(config-if)# clock rate 64000
R4(config)# interface Serial0/0/0
R4(config-if)# clock rate 64000
```

На компьютерах P1–P4 адреса, маски и шлюзы заданы статически через `Desktop → IP Configuration` в соответствии с таблицей.

## 2.4. Настройка RIP

На всех маршрутизаторах настроен RIP версии 2. В RIP включаются только локальные сети ПК и сети последовательных каналов; сеть `192.168.3.0/24` на R3 намеренно не включается.

R1:

```text
R1(config)# router rip
R1(config-router)# version 2
R1(config-router)# no auto-summary
R1(config-router)# network 192.168.1.0
R1(config-router)# network 10.0.0.0
R1(config-router)# exit
```

R2:

```text
R2(config)# router rip
R2(config-router)# version 2
R2(config-router)# no auto-summary
R2(config-router)# network 192.168.2.0
R2(config-router)# network 10.0.0.0
R2(config-router)# network 10.0.0.4
R2(config-router)# exit
```

R3:

```text
R3(config)# router rip
R3(config-router)# version 2
R3(config-router)# no auto-summary
R3(config-router)# network 10.0.0.4
R3(config-router)# network 10.0.0.8
R3(config-router)# exit
```

R4:

```text
R4(config)# router rip
R4(config-router)# version 2
R4(config-router)# no auto-summary
R4(config-router)# network 192.168.4.0
R4(config-router)# network 10.0.0.8
R4(config-router)# exit
```

## 2.5. Настройка маршрута по умолчанию на R3

На R3 создан статический маршрут по умолчанию через интерфейс FastEthernet0/0, после чего маршрут разрешён к распространению по RIP:

```text
R3(config)# ip route 0.0.0.0 0.0.0.0 FastEthernet0/0
R3(config)# router rip
R3(config-router)# default-information originate
R3(config-router)# end
```

## 2.6. Проверка таблиц маршрутизации

Проверка состояния интерфейсов:

```text
R1# show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
FastEthernet0/0        192.168.1.1     YES manual up                    up
FastEthernet0/1        unassigned      YES unset  administratively down down
Serial0/0/0            10.0.0.1        YES manual up                    up
Vlan1                  unassigned      YES unset  administratively down down

R2# show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
FastEthernet0/0        192.168.2.1     YES manual up                    up
FastEthernet0/1        unassigned      YES unset  administratively down down
Serial0/0/0            10.0.0.2        YES manual up                    up
Serial0/0/1            10.0.0.5        YES manual up                    up
Vlan1                  unassigned      YES unset  administratively down down

R3# show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
FastEthernet0/0        192.168.3.1     YES manual up                    up
FastEthernet0/1        unassigned      YES unset  administratively down down
Serial0/0/0            10.0.0.6        YES manual up                    up
Serial0/0/1            10.0.0.9        YES manual up                    up
Vlan1                  unassigned      YES unset  administratively down down

R4# show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
FastEthernet0/0        192.168.4.1     YES manual up                    up
FastEthernet0/1        unassigned      YES unset  administratively down down
Serial0/0/0            10.0.0.10       YES manual up                    up
Vlan1                  unassigned      YES unset  administratively down down
```

Все используемые интерфейсы находятся в состоянии `up/up`.

Таблица маршрутизации R3:

```text
R3# show ip route
Codes: C - connected, S - static, I - IGRP, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is 0.0.0.0 to network 0.0.0.0

     10.0.0.0/30 is subnetted, 3 subnets
R       10.0.0.0 [120/1] via 10.0.0.5, 00:00:12, Serial0/0/0
C       10.0.0.4 is directly connected, Serial0/0/0
C       10.0.0.8 is directly connected, Serial0/0/1
R    192.168.1.0/24 [120/2] via 10.0.0.5, 00:00:12, Serial0/0/0
R    192.168.2.0/24 [120/1] via 10.0.0.5, 00:00:12, Serial0/0/0
C    192.168.3.0/24 is directly connected, FastEthernet0/0
R    192.168.4.0/24 [120/1] via 10.0.0.10, 00:00:05, Serial0/0/1
S*   0.0.0.0/0 is directly connected, FastEthernet0/0
```

Таблица маршрутизации R1:

```text
R1# show ip route
[output omitted]

Gateway of last resort is 10.0.0.2 to network 0.0.0.0

     10.0.0.0/30 is subnetted, 3 subnets
C       10.0.0.0 is directly connected, Serial0/0/0
R       10.0.0.4 [120/1] via 10.0.0.2, 00:00:15, Serial0/0/0
R       10.0.0.8 [120/2] via 10.0.0.2, 00:00:15, Serial0/0/0
C    192.168.1.0/24 is directly connected, FastEthernet0/0
R    192.168.2.0/24 [120/1] via 10.0.0.2, 00:00:15, Serial0/0/0
R    192.168.4.0/24 [120/3] via 10.0.0.2, 00:00:15, Serial0/0/0
R*   0.0.0.0/0 [120/2] via 10.0.0.2, 00:00:15, Serial0/0/0
```

Таблица маршрутизации R2:

```text
R2# show ip route
[output omitted]

Gateway of last resort is 10.0.0.6 to network 0.0.0.0

     10.0.0.0/30 is subnetted, 3 subnets
C       10.0.0.0 is directly connected, Serial0/0/0
C       10.0.0.4 is directly connected, Serial0/0/1
R       10.0.0.8 [120/1] via 10.0.0.6, 00:00:10, Serial0/0/1
R    192.168.1.0/24 [120/1] via 10.0.0.1, 00:00:10, Serial0/0/0
C    192.168.2.0/24 is directly connected, FastEthernet0/0
R    192.168.4.0/24 [120/2] via 10.0.0.6, 00:00:10, Serial0/0/1
R*   0.0.0.0/0 [120/1] via 10.0.0.6, 00:00:10, Serial0/0/1
```

Таблица маршрутизации R4:

```text
R4# show ip route
[output omitted]

Gateway of last resort is 10.0.0.9 to network 0.0.0.0

     10.0.0.0/30 is subnetted, 3 subnets
R       10.0.0.0 [120/2] via 10.0.0.9, 00:00:08, Serial0/0/0
R       10.0.0.4 [120/1] via 10.0.0.9, 00:00:08, Serial0/0/0
C       10.0.0.8 is directly connected, Serial0/0/0
R    192.168.1.0/24 [120/3] via 10.0.0.9, 00:00:08, Serial0/0/0
R    192.168.2.0/24 [120/2] via 10.0.0.9, 00:00:08, Serial0/0/0
C    192.168.4.0/24 is directly connected, FastEthernet0/0
R*   0.0.0.0/0 [120/1] via 10.0.0.9, 00:00:08, Serial0/0/0
```

На R1, R2 и R4 появился маршрут `R* 0.0.0.0/0`, полученный по RIP. На R3 маршрут `S* 0.0.0.0/0` указывает на FastEthernet0/0. Сети `192.168.3.0/24` нет в таблицах R1, R2 и R4: она доступна только через маршрут по умолчанию.

## 2.7. Тестирование сети

С компьютера P1 проверена доступность P4 (обычная маршрутизация по RIP):

```text
C:\>ping 192.168.4.10

Pinging 192.168.4.10 with 32 bytes of data:

Reply from 192.168.4.10: bytes=32 time=1ms TTL=124
Reply from 192.168.4.10: bytes=32 time=1ms TTL=124
Reply from 192.168.4.10: bytes=32 time=1ms TTL=124
Reply from 192.168.4.10: bytes=32 time=1ms TTL=124

Ping statistics for 192.168.4.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 1ms, Maximum = 1ms, Average = 1ms
```

С компьютера P1 проверена доступность P3. Сеть `192.168.3.0/24` не анонсируется в RIP, поэтому пакеты должны пройти по маршруту по умолчанию:

```text
C:\>ping 192.168.3.10

Pinging 192.168.3.10 with 32 bytes of data:

Reply from 192.168.3.10: bytes=32 time=1ms TTL=125
Reply from 192.168.3.10: bytes=32 time=1ms TTL=125
Reply from 192.168.3.10: bytes=32 time=1ms TTL=125
Reply from 192.168.3.10: bytes=32 time=1ms TTL=125

Ping statistics for 192.168.3.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 1ms, Maximum = 1ms, Average = 1ms
```

Результаты остальных проверок:

| Отправитель | Получатель | Маршрут | Результат |
| :--- | :--- | :--- | :--- |
| P1 (192.168.1.10) | P4 (192.168.4.10) | R1 → R2 → R3 → R4, RIP | 4/4 пакета |
| P1 (192.168.1.10) | P3 (192.168.3.10) | R1 → R2 → R3, маршрут по умолчанию | 4/4 пакета |
| P2 (192.168.2.10) | P3 (192.168.3.10) | R2 → R3, маршрут по умолчанию | 4/4 пакета |
| P4 (192.168.4.10) | P1 (192.168.1.10) | R4 → R3 → R2 → R1, RIP | 4/4 пакета |
| P3 (192.168.3.10) | P4 (192.168.4.10) | R3 → R4, RIP | 4/4 пакета |

Все конечные устройства взаимодействуют друг с другом. Доступ к сети `192.168.3.0/24` с остальных маршрутизаторов обеспечивается маршрутом по умолчанию.

## 2.8. Сохранение конфигурации

На всех маршрутизаторах выполнена команда сохранения конфигурации:

```text
R1# copy running-config startup-config
Destination filename [startup-config]?
Building configuration...
[OK]
```

Аналогично конфигурация сохранена на R2, R3 и R4.

# Вывод

В ходе лабораторной работы я изучил назначение маршрута по умолчанию и научился настраивать его на устройствах Cisco. Для варианта 8 собрана сеть из четырёх маршрутизаторов и четырёх компьютеров, распределены IP-адреса, настроены интерфейсы и протокол RIP версии 2. На маршрутизаторе R3 настроен статический маршрут по умолчанию `0.0.0.0/0` через интерфейс FastEthernet0/0 и выполнена команда `default-information originate`, благодаря чему маршрут по умолчанию был распространён по всей сети и появился в таблицах маршрутизации R1, R2 и R4 как `R*`. Сеть `192.168.3.0/24` намеренно не включалась в RIP и доступна только через маршрут по умолчанию. Проверка с помощью команд `show ip route`, `show ip interface brief` и утилиты `ping` показала, что все компьютеры взаимодействуют друг с другом. Цель работы достигнута.

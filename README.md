# CCNA Cisco

Практикум по сетям на русском. Начни с первого коммутатора, пройди IPv4 и IPv6, затем собери сеть с VLAN, маршрутизацией и управлением доступом. Команды и сокращения Cisco оставлены на английском.

[Учебная программа](course/README.md) · [Лабораторные](#лабораторные) · [Скачать Packet Tracer](https://www.netacad.com/resources/lab-downloads) · [Шпаргалка IOS](docs/cli-reference.md) · [Автопроверка](docs/classroom.md)

## Быстрый старт

Требуется Python 3.10 или новее. Скачай репозиторий через **Code → Download ZIP**, распакуй его и открой терминал в папке проекта. Ничего устанавливать через pip не нужно.

- **Windows:** `py -3 -m ccna list`
- **Linux и macOS:** `python3 -m ccna list`

Попробуй консоль на примере двух интерфейсов маршрутизатора:

```text
python3 -m ccna console router-dual-stack R1
lab> enable
lab# configure terminal
lab(config)# ipv6 unicast-routing
lab(config)# interface GigabitEthernet0/0
lab(config-if)# ip address 192.168.10.1 255.255.255.0
lab(config-if)# no shutdown
lab(config-if)# :grade
lab(config-if)# :save
lab(config-if)# :quit
```

В PowerShell используй `py -3` вместо `python3`. Префиксы `lab#` и `lab(config-if)#` вводить не нужно. Пример закрывает только часть задания, авточекер покажет недостающие пункты. Полный адресный план есть в [лабораторной](labs/router-dual-stack/README.md).

## Лабораторные

| Задание | Что проверить |
| --- | --- |
| [Управление коммутатором](labs/switch-access-management/README.md) | Management VLAN, SVI и доступ по SSH |
| [Маршрутизатор dual stack](labs/router-dual-stack/README.md) | Адреса IPv4 и IPv6, состояние портов |
| [VLAN и EtherChannel](labs/vlan-etherchannel/README.md) | Access, trunk и агрегированный канал LACP |
| [OSPF и маршрут по умолчанию](labs/ospf-static-default/README.md) | Соседство и распространение default route |
| [IPv4 ACL](labs/ipv4-acl/README.md) | Разрешённые и запрещённые потоки |
| [Кампусная сеть](labs/campus-capstone/README.md) | VLAN, DHCP и маршрутизация между сегментами |

Каждое задание содержит схему или таблицу соединений, адресный план, стартовые конфигурации, критерии и эталон. Две отдельные [итоговые работы для Packet Tracer](docs/packet-tracer-finals.md) нужно собрать самостоятельно по таблицам.

Для проверки собственной работы скопируй вывод `show running-config` в `submissions/R1.cfg` или сохрани конфигурацию командой `:save`, затем запусти:

```sh
python3 -m ccna grade router-dual-stack submissions --json result.json
python3 -m ccna quiz itn-addressing
```

Проверка читает текстовые конфигурации и проверяет команды по режимам. Она не запускает IOS, не читает `.pkt` или `.pka` и не проверяет, идут ли пакеты по сети. Для ping, соседства OSPF и реальной проверки ACL используй [Packet Tracer](docs/packet-tracer.md).

## Материалы и тесты

Начни с [Introduction to Networks](course/README.md#introduction-to-networks), затем переходи к [ENSA](course/README.md#enterprise-networking-security-and-automation) и [дополнительным темам](course/README.md#дополнительные-темы). Контрольные вопросы и практические экзамены написаны для этого проекта. Это не копии заданий NetAcad и не официальный курс Cisco.

Автотесты проекта: `python3 -m unittest discover -s tests`. [GitHub Actions](https://github.com/Madi007234/ccna-cisco/actions) запускает их на Windows, Linux и macOS.

---

built with ❤️ by mjk

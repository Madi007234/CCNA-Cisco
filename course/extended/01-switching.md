# 01. VLAN, trunk, Rapid PVST+ и LACP

## Схема

- S1 и S2 связаны двумя линиями Fa0/1 и Fa0/2. В этой схеме они образуют один Port-channel 1.
- PC-A подключен к Fa0/10 S1, PC-B к Fa0/10 S2. Оба находятся в VLAN 10 и имеют адреса 10.20.10.10/24 и 10.20.10.11/24.
- VLAN 20 выделена для второй группы, VLAN 99 для проверок native VLAN. Для первого ping маршрутизатор не нужен.
- Добавьте третью линию Fa0/3 между S1 и S2 только после проверки, что Port-channel работает. Этот отдельный trunk нужен для наблюдения работы STP.

## Базовая конфигурация

На обоих коммутаторах:

~~~text
vlan 10
 name STUDENTS
vlan 20
 name STAFF
vlan 99
 name NATIVE
spanning-tree mode rapid-pvst
interface fa0/10
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 spanning-tree bpduguard enable
interface range fa0/1 - 2
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,99
 channel-group 1 mode active
 no shutdown
interface port-channel 1
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,99
~~~

На S1 задайте корень для трех VLAN:

~~~text
spanning-tree vlan 10,20,99 root primary
~~~

На S2 задайте резервный корень:

~~~text
spanning-tree vlan 10,20,99 root secondary
~~~

Если симулятор не принимает список в одной строке, задайте VLAN по очереди. Сопоставьте speed, duplex, режим и параметры trunk у портов группы. На двух концах допустимы active/active или active/passive. Passive/passive не начинает обмен.

## Проверка LACP и STP

1. На S1 и S2 выполните show vlan brief, show interfaces trunk и show etherchannel summary. Оба члена должны входить в Po1. На распространенном выводе Cisco метка P возле физического интерфейса означает, что он включен в канал.
2. С PC-A проверьте ping к PC-B. Отключите только Fa0/1 на S1 командой shutdown, запишите состояние Po1 и повторите ping. После проверки выполните no shutdown. Связь ожидается по второму члену. Измеряйте по факту, а не обещайте нулевую потерю пакетов.
3. Настройте Fa0/3 как trunk с теми же native и allowed VLAN, но без channel-group. Подключите кабель. Выполните show spanning-tree vlan 10 на обоих концах. В этой двухкоммутаторной петле ожидается один путь от S2 к корню, а второй путь у S2 не пересылает кадры. Какой порт выбран, определите по ролям и стоимости, а не по номеру порта.
4. PortFast используйте только на портах конечных устройств. BPDU Guard нужен там, где не ожидаются BPDU. Не добавляйте его на Po1 и третий trunk. Root Guard ограничивает появление нового корня через назначенный порт, Loop Guard помогает не переводить некоторые недизайнированные порты в пересылку при потере BPDU. Эти защиты не взаимозаменяемы.

### VTP как дополнительная тема

VTP синхронизирует записи базы VLAN, а trunk переносит кадры. Это разные задачи. В этой лаборатории VLAN создаются вручную. На поддерживаемой модели show vtp status позволяет проверить версию, режим, домен и revision. Режим transparent сохраняет локальное управление VLAN, а пересылка объявлений зависит от версии и платформы. Если изучаете server/client, делайте это в отдельной копии с собственным доменом и не подключайте ее к чужим коммутаторам.

## DHCP и защита порта

На отдельном S3 разместите клиент на Fa0/10 и доверенный учебный DHCP-сервер на Fa0/24, оба в VLAN 10. На сервере задайте 10.20.10.2/24 и пул, например 10.20.10.100-10.20.10.150. Укажите только существующий шлюз. Если сидите в одной VLAN и проверяете только выдачу адреса, маршрутизация не требуется.

На поддерживаемой модели настройте:

~~~text
ip dhcp snooping
ip dhcp snooping vlan 10
interface fa0/24
 ip dhcp snooping trust
interface fa0/10
 no ip dhcp snooping trust
~~~

Проверьте show ip dhcp snooping и show ip dhcp snooping binding. Переведите клиент в DHCP, запишите выданный адрес и дождитесь записи о привязке на поддерживаемой модели. Если аренда не выдается, сначала проверьте VLAN, пул, доверенный порт и обработку Option 82 на учебном сервере. Не доверяйте всем портам для устранения симптома. Для сервера в другой подсети добавьте ip helper-address на интерфейсе шлюза клиентской VLAN и проверьте обратный маршрут к подсети клиентов.

### 802.1X и AAA

AAA отвечает на три разных вопроса: кто вошел, что разрешено и какие действия записаны. Для доступа к устройству через SSH AAA-клиент проверяет администратора через локальную базу или сервер. Для 802.1X клиент выступает как supplicant, коммутатор как authenticator, сервер обычно RADIUS. Клиент взаимодействует с коммутатором через EAPOL.

Для отдельного стенда с RADIUS и реальным supplicant план проверки такой:

1. Убедитесь, что доступ к консоли сохраняется. Не меняйте удаленный способ входа без проверенного резервного доступа.
2. На поддерживаемой модели создайте профиль RADIUS с отдельным учебным секретом и определите политику 802.1X на одном клиентском порту. Названия команд для legacy IOS и IOS XE отличаются.
3. Подключите настроенный клиент и проверьте состояние сессии через show authentication sessions interface <порт> details или show access-session interface <порт> details по документации платформы. Сопоставьте статус с журналом RADIUS. Отдельно проверьте обычный клиент без выданных ему учетных данных. Он не должен получить доступ по политике, которая требует успешной аутентификации.
4. Если Packet Tracer не дает собрать весь путь supplicant → authenticator → RADIUS, нарисуйте последовательность и отметьте фактическую авторизацию как НЕ ПРОВЕРЕНО.

Справочники Cisco: [LACP EtherChannel](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/etherchannel/etherchannel-configuration-guide/etherchannels.html), [DHCP snooping](https://www.cisco.com/c/en/us/support/docs/ip/dynamic-host-configuration-protocol-dhcp-dhcpv6/217055-operate-and-troubleshoot-dhcp-snooping.html), [пример руководства по 802.1X](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/sec_usr_8021x/configuration/xe-3se/3650/sec-user-8021x-xe-3se-3650-book.pdf).

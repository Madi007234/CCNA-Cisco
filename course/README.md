# Учебная программа

Пройди ITN, затем материалы по коммутации и маршрутизации и курс ENSA. Задания, проверочные вопросы и итоги написаны для этого проекта, не перенесены из NetAcad.

## Introduction to Networks

1. [Networking Today](itn/01-networking-today.md)
2. [Basic Switch and End Device Configuration](itn/02-basic-switch-and-end-device-configuration.md)
3. [Protocols and Models](itn/03-protocols-and-models.md)
   - Самопроверка: `python3 -m ccna quiz itn-connectivity`
4. [Physical Layer](itn/04-physical-layer.md)
5. [Number Systems](itn/05-number-systems.md)
6. [Data Link Layer](itn/06-data-link-layer.md)
7. [Ethernet Switching](itn/07-ethernet-switching.md)
   - Самопроверка: `python3 -m ccna quiz itn-ethernet`
8. [Network Layer](itn/08-network-layer.md)
9. [Address Resolution](itn/09-address-resolution.md)
10. [Basic Router Configuration](itn/10-basic-router-configuration.md)
   - Самопроверка: `python3 -m ccna quiz itn-between-networks`
11. [IPv4 Addressing](itn/11-ipv4-addressing.md)
12. [IPv6 Addressing](itn/12-ipv6-addressing.md)
13. [ICMP](itn/13-icmp.md)
   - Самопроверка: `python3 -m ccna quiz itn-addressing`
14. [Transport Layer](itn/14-transport-layer.md)
15. [Application Layer](itn/15-application-layer.md)
   - Самопроверка: `python3 -m ccna quiz itn-applications`
16. [Network Security Fundamentals](itn/16-network-security-fundamentals.md)
17. [Build a Small Network](itn/17-build-a-small-network.md)
   - Самопроверка: `python3 -m ccna quiz itn-small-network`

Итоговый тренировочный тест: `python3 -m ccna quiz itn-practice-final`. Для оценки практики используй [две работы Packet Tracer](../docs/packet-tracer-finals.md).

## Enterprise Networking, Security and Automation

1. [Single-Area OSPFv2 Concepts](ensa/01-single-area-ospfv2-concepts.md)
2. [Single-Area OSPFv2 Configuration](ensa/02-single-area-ospfv2-configuration.md)
   - Самопроверка: `python3 -m ccna quiz ensa-ospf`
3. [Network Security Concepts](ensa/03-network-security-concepts.md)
4. [ACL Concepts](ensa/04-acl-concepts.md)
5. [ACLs for IPv4 Configuration](ensa/05-acls-for-ipv4-configuration.md)
   - Самопроверка: `python3 -m ccna quiz ensa-security`
6. [NAT for IPv4](ensa/06-nat-for-ipv4.md)
7. [WAN Concepts](ensa/07-wan-concepts.md)
8. [VPN and IPsec Concepts](ensa/08-vpn-and-ipsec-concepts.md)
   - Самопроверка: `python3 -m ccna quiz ensa-wan`
9. [QoS Concepts](ensa/09-qos-concepts.md)
10. [Network Management](ensa/10-network-management.md)
11. [Network Design](ensa/11-network-design.md)
12. [Network Troubleshooting](ensa/12-network-troubleshooting.md)
   - Самопроверка: `python3 -m ccna quiz ensa-operations`
13. [Network Virtualization](ensa/13-network-virtualization.md)
14. [Network Automation](ensa/14-network-automation.md)
   - Самопроверка: `python3 -m ccna quiz ensa-emerging`

Комбинированная практика ENSA на той же базе вопросов: `python3 -m ccna quiz ensa-practice`.

## Дополнительные темы

- [Коммутация, отказоустойчивость, WAN, IPv6 и автоматизация](extended/README.md).
- [SRWE: беспроводные сети, VLAN, DHCP и статические маршруты](../docs/srwe-bridge.md).
- [Цели экзамена 200-301 на сайте Cisco](https://learningnetwork.cisco.com/s/ccna-exam-topics).

По информации Cisco, 2 февраля 2027 года - последний день сдачи v1.1, 3 февраля 2027 года - первый день сдачи v2.0. Сверь программу перед записью. Frame Relay, DMVPN, EIGRP и eBGP здесь разбираются как расширение, а не как обещание вопросов на экзамене.

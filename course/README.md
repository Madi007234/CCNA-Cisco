# Curriculum

Follow the course in order, or use the [study map](TOPICS.md) to find a topic. Read the lesson, open the yellow lecture PDF where one is available, then complete the task in **Due**. Milestones are relative to your progress, not calendar deadlines.

[Student quick start](../docs/student-workflow.md) | [Original lecture PDFs](../presentations/README.md) | [Practice midterms](assessments/midterms.md)

The checkpoints and midterms are practice assessments for this repository, not Cisco Networking Academy exams.

## Introduction to Networks

| No. | Section | Topic | Readings | Due |
| ---: | --- | --- | --- | --- |
| 1 | Getting connected | [Networking Today](itn/01-networking-today.md)<br>Network components, LAN and WAN, Internet access, Reliability and security. | [![Introduction to Computer Networks (PDF)](../presentations/originals/badges/lecture-01.svg)](../presentations/originals/lecture-01.pdf) | Lesson self-check |
| 2 | Getting connected | [Basic Switch and End Device Configuration](itn/02-basic-switch-and-end-device-configuration.md)<br>Console and CLI modes, Hostnames, Device and host addresses, Management interfaces, Verify and save. | [![Basic IOS Configuration and CLI (PDF)](../presentations/originals/badges/lecture-02.svg)](../presentations/originals/lecture-02.pdf) | [Switch setup](../labs/switch-access-management/README.md) |
| 3 | Getting connected | [Protocols and Models](itn/03-protocols-and-models.md)<br>Rules and protocols, Standards, OSI and TCP/IP, Encapsulation, Data units. | [![Introduction to Computer Networks (PDF)](../presentations/originals/badges/lecture-01.svg)](../presentations/originals/lecture-01.pdf) | Lesson self-check |
| **CP 1** | Checkpoint | **Basic connectivity and communications** | [Question bank](assessments/itn-connectivity.json) | `python3 -m ccna quiz itn-connectivity` |
| 4 | Ethernet and media | [Physical Layer](itn/04-physical-layer.md)<br>Signals and media, Copper and fiber, Wireless, Bandwidth, throughput, and goodput. | [Lesson notes](itn/04-physical-layer.md) | Lesson self-check |
| 5 | Ethernet and media | [Number Systems](itn/05-number-systems.md)<br>Binary, Decimal, Hexadecimal, IPv4 octets, IPv6 notation. | [Lesson notes](itn/05-number-systems.md) | Lesson self-check |
| 6 | Ethernet and media | [Data Link Layer](itn/06-data-link-layer.md)<br>Framing and local delivery, MAC addressing, FCS, Media access. | [Lesson notes](itn/06-data-link-layer.md) | Lesson self-check |
| 7 | Ethernet and media | [Ethernet Switching](itn/07-ethernet-switching.md)<br>Ethernet frames, MAC learning, Unknown unicast, Forwarding choices, Port speed and duplex. | [![Ethernet, MAC Addressing and ARP (PDF)](../presentations/originals/badges/lecture-09.svg)](../presentations/originals/lecture-09.pdf) | Inspect a MAC address table |
| **CP 2** | Checkpoint | **Ethernet concepts** | [Question bank](assessments/itn-ethernet.json) | `python3 -m ccna quiz itn-ethernet` |
| 8 | Communicating between networks | [Network Layer](itn/08-network-layer.md)<br>IP packet and hop, IPv4 and IPv6 headers, Routing table, Default gateway. | [![Network Layer and IPv4 Subnetting (PDF)](../presentations/originals/badges/lecture-05.svg)](../presentations/originals/lecture-05.pdf)<br>[![Routing Concepts and Static Routing (PDF)](../presentations/originals/badges/lecture-07.svg)](../presentations/originals/lecture-07.pdf) | Lesson self-check |
| 9 | Communicating between networks | [Address Resolution](itn/09-address-resolution.md)<br>ARP query and reply, Cache, Local versus remote destinations, IPv6 discovery. | [![Ethernet, MAC Addressing and ARP (PDF)](../presentations/originals/badges/lecture-09.svg)](../presentations/originals/lecture-09.pdf) | Capture an ARP exchange |
| 10 | Communicating between networks | [Basic Router Configuration](itn/10-basic-router-configuration.md)<br>Router configuration modes, LAN interfaces, IPv4 and IPv6 configuration, Verification. | [![Basic IOS Configuration and CLI (PDF)](../presentations/originals/badges/lecture-02.svg)](../presentations/originals/lecture-02.pdf) | [Dual-stack router](../labs/router-dual-stack/README.md) |
| **CP 3** | Checkpoint | **Communicating between networks** | [Question bank](assessments/itn-between-networks.json) | `python3 -m ccna quiz itn-between-networks` |
| **Midterm** | Practice exam | **ITN midterm**, modules 1-10 | [Instructions and scoring](assessments/midterms.md#itn-midterm) | `python3 -m ccna quiz itn-midterm` |
| 11 | IP addressing | [IPv4 Addressing](itn/11-ipv4-addressing.md)<br>Network and host portions, Prefix length, Unicast, broadcast, and multicast, Subnetting, VLSM. | [![Network Layer and IPv4 Subnetting (PDF)](../presentations/originals/badges/lecture-05.svg)](../presentations/originals/lecture-05.pdf) | Calculate three subnets |
| 12 | IP addressing | [IPv6 Addressing](itn/12-ipv6-addressing.md)<br>IPv6 compression, Address types, Link-local addresses, Prefixes, SLAAC and DHCPv6. | [![IPv6 Subnetting and ICMP (PDF)](../presentations/originals/badges/lecture-06.svg)](../presentations/originals/lecture-06.pdf) | Verify IPv6 addresses |
| 13 | IP addressing | [ICMP](itn/13-icmp.md)<br>ICMPv4 and ICMPv6, Echo, Unreachable and Time Exceeded, Ping and traceroute. | [![IPv6 Subnetting and ICMP (PDF)](../presentations/originals/badges/lecture-06.svg)](../presentations/originals/lecture-06.pdf) | Run ping and traceroute |
| **CP 4** | Checkpoint | **IP addressing** | [Question bank](assessments/itn-addressing.json) | `python3 -m ccna quiz itn-addressing` |
| 14 | Network applications | [Transport Layer](itn/14-transport-layer.md)<br>Ports and sockets, TCP handshake, Sequencing and flow control, UDP. | [![Transport Layer (PDF)](../presentations/originals/badges/lecture-04.svg)](../presentations/originals/lecture-04.pdf) | Lesson self-check |
| 15 | Network applications | [Application Layer](itn/15-application-layer.md)<br>DNS, DHCP, HTTP and HTTPS, Email, File transfer. | [![Application Layer Protocols (PDF)](../presentations/originals/badges/lecture-03.svg)](../presentations/originals/lecture-03.pdf) | Lesson self-check |
| **CP 5** | Checkpoint | **Network application communications** | [Question bank](assessments/itn-applications.json) | `python3 -m ccna quiz itn-applications` |
| 16 | Building and securing networks | [Network Security Fundamentals](itn/16-network-security-fundamentals.md)<br>Risk and controls, Access hardening, SSH, Segmentation, Updates and verification. | [Lesson notes](itn/16-network-security-fundamentals.md) | Lesson self-check |
| 17 | Building and securing networks | [Build a Small Network](itn/17-build-a-small-network.md)<br>Small-network design, Device and addressing plans, Deployment, Connectivity and troubleshooting. | [Lesson notes](itn/17-build-a-small-network.md) | [Campus capstone](../labs/campus-capstone/README.md) |
| **CP 6** | Checkpoint | **Building and securing a small network** | [Question bank](assessments/itn-small-network.json) | `python3 -m ccna quiz itn-small-network` |
| **Final** | Practice assessment | ITN practice final | [Question bank](assessments/itn-practice-final.json) | [Packet Tracer assessments](../docs/packet-tracer-finals.md) |

## Switching, Routing, and Wireless Essentials

| No. | Section | Topic | Readings | Due |
| ---: | --- | --- | --- | --- |
| 1 | Switching | Access VLANs, trunk negotiation, native VLANs, and inter-VLAN routing | [VLAN and trunk protocols](extended/01-switching.md#vlans-trunks-and-neighbor-discovery) | [VLAN and EtherChannel lab](../labs/vlan-etherchannel/README.md) |
| 2 | Loop prevention | STP and RSTP, link aggregation, and basic switch protection | [STP, RSTP, and LACP](extended/01-switching.md#loop-prevention-and-link-aggregation) | Verify root bridge and bundled links |
| 3 | Wireless | Access points, WLAN security, guest VLANs, and client verification | [SRWE wireless guide](../docs/srwe-bridge.md) | Build staff and guest WLANs |
| 4 | Address services | DHCPv4, DHCPv6, SLAAC, and first-hop redundancy | [IPv6 practice](extended/04-ipv6.md), [HSRP](protocols/catalog/hsrp.md) | Verify a lease, default route, and failover |
| 5 | Routing | Static routes, default routes, and floating backups | [Routing practice](extended/02-routing.md) | [JavaScript route lookup](../examples/forwarding/README.md) |

## Enterprise Networking, Security, and Automation

| No. | Section | Topic | Readings | Due |
| ---: | --- | --- | --- | --- |
| 1 | OSPF | [Single-Area OSPFv2 Concepts](ensa/01-single-area-ospfv2-concepts.md)<br>Link-state routing, Areas, Link costs, Neighbor states, DR and BDR. | [![OSPF Dynamic Routing (PDF)](../presentations/originals/badges/lecture-08.svg)](../presentations/originals/lecture-08.pdf) | Lesson self-check |
| 2 | OSPF | [Single-Area OSPFv2 Configuration](ensa/02-single-area-ospfv2-configuration.md)<br>Router ID, Interface and network configuration, Passive interfaces, Adjacency and route verification. | [![OSPF Dynamic Routing (PDF)](../presentations/originals/badges/lecture-08.svg)](../presentations/originals/lecture-08.pdf) | [OSPF routing lab](../labs/ospf-static-default/README.md) |
| **CP 1** | Checkpoint | **OSPF concepts and configuration** | [Question bank](assessments/ensa-ospf.json) | `python3 -m ccna quiz ensa-ospf` |
| 3 | Network security | [Network Security Concepts](ensa/03-network-security-concepts.md)<br>Threats and risk, Layered controls, Secure management, Monitoring and cryptography. | [Lesson notes](ensa/03-network-security-concepts.md) | Lesson self-check |
| 4 | Network security | [ACL Concepts](ensa/04-acl-concepts.md)<br>First-match evaluation, Standard and extended ACLs, Wildcards, Direction and placement. | [Lesson notes](ensa/04-acl-concepts.md) | Lesson self-check |
| 5 | Network security | [ACLs for IPv4 Configuration](ensa/05-acls-for-ipv4-configuration.md)<br>Named and numbered lists, Interface attachment, Rule order, Counters and authorized testing. | [Lesson notes](ensa/05-acls-for-ipv4-configuration.md) | [IPv4 access control lab](../labs/ipv4-acl/README.md) |
| **CP 2** | Checkpoint | **Network security** | [Question bank](assessments/ensa-security.json) | `python3 -m ccna quiz ensa-security` |
| 6 | WAN and VPNs | [NAT for IPv4](ensa/06-nat-for-ipv4.md)<br>Inside and outside roles, Static and dynamic NAT, PAT, Translation verification. | [Lesson notes](ensa/06-nat-for-ipv4.md) | [Edge NAT lab](../labs/guided/nat-at-the-edge.md) |
| 7 | WAN and VPNs | [WAN Concepts](ensa/07-wan-concepts.md)<br>WAN topology, Provider links, Serial and Ethernet options, Resilience trade-offs. | [Lesson notes](ensa/07-wan-concepts.md) | Lesson self-check |
| 8 | WAN and VPNs | [VPN and IPsec Concepts](ensa/08-vpn-and-ipsec-concepts.md)<br>Tunneling versus encryption, IPsec, IKE, Security associations and verification. | [Lesson notes](ensa/08-vpn-and-ipsec-concepts.md) | Sketch an IPsec peer diagram |
| **CP 3** | Checkpoint | **WAN concepts** | [Question bank](assessments/ensa-wan.json) | `python3 -m ccna quiz ensa-wan` |
| **Midterm** | Practice exam | **ENSA midterm**, modules 1-8 | [Instructions and scoring](assessments/midterms.md#ensa-midterm) | `python3 -m ccna quiz ensa-midterm` |
| 9 | Operations and troubleshooting | [QoS Concepts](ensa/09-qos-concepts.md)<br>Classification and marking, Queueing, Scheduling, Shaping and policing. | [Lesson notes](ensa/09-qos-concepts.md) | Lesson self-check |
| 10 | Operations and troubleshooting | [Network Management](ensa/10-network-management.md)<br>Time synchronization, Syslog, SNMP, Discovery and operational evidence. | [Lesson notes](ensa/10-network-management.md) | Lesson self-check |
| 11 | Operations and troubleshooting | [Network Design](ensa/11-network-design.md)<br>Hierarchical design, Access and distribution roles, Redundancy and growth. | [![VLAN and Inter-VLAN Routing (PDF)](../presentations/originals/badges/lecture-10.svg)](../presentations/originals/lecture-10.pdf) | Lesson self-check |
| 12 | Operations and troubleshooting | [Network Troubleshooting](ensa/12-network-troubleshooting.md)<br>Baseline, Hypothesis, Layer-by-layer isolation, Return path and verification. | [![STP and EtherChannel (PDF)](../presentations/originals/badges/lecture-11.svg)](../presentations/originals/lecture-11.pdf) | Record baseline and recovery |
| **CP 4** | Checkpoint | **Optimize, monitor, and troubleshoot networks** | [Question bank](assessments/ensa-operations.json) | `python3 -m ccna quiz ensa-operations` |
| 13 | Emerging technologies | [Network Virtualization](ensa/13-network-virtualization.md)<br>Virtual machines, Containers, VRFs, Overlays, Virtualized networks. | [Lesson notes](ensa/13-network-virtualization.md) | Lesson self-check |
| 14 | Emerging technologies | [Network Automation](ensa/14-network-automation.md)<br>Structured data, APIs, NETCONF and RESTCONF, Predictive and generative AI, Change validation. | [Lesson notes](ensa/14-network-automation.md) | [Change validation lab](deep-dive/04-automation-change-validation.md) |
| **CP 5** | Checkpoint | **Emerging network technologies** | [Question bank](assessments/ensa-emerging.json) | `python3 -m ccna quiz ensa-emerging` |
| **Final** | Practice assessment | ENSA cumulative practice | [Question bank](assessments/ensa-practice.json) | `python3 -m ccna quiz ensa-practice` |

## INF 313 companion

This table follows the order of the [INF 313 practice lectures](../docs/inf313-lecture-guide.md). The original PDFs are hosted here. The ITN, SRWE, ENSA, and supplemental sections remain part of the full CCNA guide.

| No. | Section | Topic | Readings | Due |
| ---: | --- | --- | --- | --- |
| 1 | Network fundamentals | **Introduction to Computer Networks** | [Networking Today](itn/01-networking-today.md), [Protocols and Models](itn/03-protocols-and-models.md)<br>[![Introduction to Computer Networks (PDF)](../presentations/originals/badges/lecture-01.svg)](../presentations/originals/lecture-01.pdf) | Install the simulator, sketch a LAN |
| 2 | Network fundamentals | **Basic IOS Configuration and CLI** | [Basic Switch and End Device Configuration](itn/02-basic-switch-and-end-device-configuration.md), [Basic Router Configuration](itn/10-basic-router-configuration.md)<br>[![Basic IOS Configuration and CLI (PDF)](../presentations/originals/badges/lecture-02.svg)](../presentations/originals/lecture-02.pdf) | [Practice IOS management](../labs/switch-access-management/README.md) |
| 3 | Network fundamentals | **Application Layer Protocols** | [Application Layer](itn/15-application-layer.md)<br>[![Application Layer Protocols (PDF)](../presentations/originals/badges/lecture-03.svg)](../presentations/originals/lecture-03.pdf) | Compare a DNS lookup and an HTTP request |
| 4 | Network fundamentals | **Transport Layer** | [Transport Layer](itn/14-transport-layer.md)<br>[![Transport Layer (PDF)](../presentations/originals/badges/lecture-04.svg)](../presentations/originals/lecture-04.pdf) | Trace a TCP connection |
| 5 | Network fundamentals | **Network Layer and IPv4 Subnetting** | [Network Layer](itn/08-network-layer.md), [IPv4 Addressing](itn/11-ipv4-addressing.md)<br>[![Network Layer and IPv4 Subnetting (PDF)](../presentations/originals/badges/lecture-05.svg)](../presentations/originals/lecture-05.pdf) | Submit an IPv4 address plan |
| 6 | Network fundamentals | **IPv6 Subnetting and ICMP** | [IPv6 Addressing](itn/12-ipv6-addressing.md), [ICMP](itn/13-icmp.md), [IPv6 practice](extended/04-ipv6.md)<br>[![IPv6 Subnetting and ICMP (PDF)](../presentations/originals/badges/lecture-06.svg)](../presentations/originals/lecture-06.pdf) | [IPv6 and ICMP activity](../labs/packet-tracer/lab5-ipv6-icmp.pka) |
| 7 | Network fundamentals | **Routing Concepts and Static Routing** | [Network Layer](itn/08-network-layer.md), [Routing practice](extended/02-routing.md)<br>[![Routing Concepts and Static Routing (PDF)](../presentations/originals/badges/lecture-07.svg)](../presentations/originals/lecture-07.pdf) | [Static routing activity](../labs/packet-tracer/lab12-static-routing.pka) |
| 8 | OSPF | **OSPF Dynamic Routing** | [Single-Area OSPFv2 Concepts](ensa/01-single-area-ospfv2-concepts.md), [Single-Area OSPFv2 Configuration](ensa/02-single-area-ospfv2-configuration.md)<br>[![OSPF Dynamic Routing (PDF)](../presentations/originals/badges/lecture-08.svg)](../presentations/originals/lecture-08.pdf) | [Verify the OSPF adjacency](../labs/ospf-static-default/README.md) |
| **Midterm** | Practice exam | **INF 313 review**, lectures 1-8 | [Instructions and scoring](assessments/midterms.md#inf-313-midterm) | `python3 -m ccna quiz inf313-midterm` |
| 9 | Ethernet | **Ethernet, MAC Addressing and ARP** | [Ethernet Switching](itn/07-ethernet-switching.md), [Address Resolution](itn/09-address-resolution.md)<br>[![Ethernet, MAC Addressing and ARP (PDF)](../presentations/originals/badges/lecture-09.svg)](../presentations/originals/lecture-09.pdf) | Read a switch address table and an ARP cache |
| 10 | Switching | **VLAN and Inter-VLAN Routing** | [Switching practice](extended/01-switching.md), [Network Design](ensa/11-network-design.md)<br>[![VLAN and Inter-VLAN Routing (PDF)](../presentations/originals/badges/lecture-10.svg)](../presentations/originals/lecture-10.pdf) | [VLAN activity](../labs/packet-tracer/lab8-vlan.pka) |
| 11 | Switching | **STP and EtherChannel** | [Switching practice](extended/01-switching.md), [Network Troubleshooting](ensa/12-network-troubleshooting.md)<br>[![STP and EtherChannel (PDF)](../presentations/originals/badges/lecture-11.svg)](../presentations/originals/lecture-11.pdf) | [Verify the trunk and port-channel](../labs/vlan-etherchannel/README.md) |

[Packet Tracer starter activities](../labs/packet-tracer/README.md) | [Campus workshop](../labs/guided/four-segment-campus.md) | [Worked solutions](../docs/worked-solutions.md)

## Protocols and deep dives

Open a lesson for protocol references in context. The directory below groups the same references by network role.

[Advanced study notes](deep-dive/README.md) cover packet size, IPv6 discovery, wireless roaming, and automated change validation.

### OSI layers and individual protocols

- [All seven OSI layers and a complete packet walk](protocols/04-osi-model.md)
- [Full topic and subtopic index](TOPICS.md)
- [Abbreviation glossary](GLOSSARY.md)
- [Packet walkthroughs and coding examples](protocols/README.md)

<details>
<summary>Link, network, and address assignment</summary>

- [Ethernet](protocols/catalog/ethernet.md)
- [IEEE 802.1Q](protocols/catalog/dot1q.md)
- [**ARP** (Address Resolution Protocol)](protocols/catalog/arp.md)
- [**IPv4** (Internet Protocol version 4)](protocols/catalog/ipv4.md)
- [**IPv6** (Internet Protocol version 6)](protocols/catalog/ipv6.md)
- [**NDP** (Neighbor Discovery Protocol)](protocols/catalog/ndp.md)
- [**SLAAC** (Stateless Address Autoconfiguration)](protocols/catalog/slaac.md)
- [**ICMPv4** (Internet Control Message Protocol for IPv4)](protocols/catalog/icmpv4.md)
- [**ICMPv6** (Internet Control Message Protocol for IPv6)](protocols/catalog/icmpv6.md)
- [**DHCPv4** (Dynamic Host Configuration Protocol for IPv4)](protocols/catalog/dhcpv4.md)
- [**DHCPv6** (Dynamic Host Configuration Protocol for IPv6)](protocols/catalog/dhcpv6.md)

</details>

<details>
<summary>Transport, web, remote access, and file transfer</summary>

- [**TCP** (Transmission Control Protocol)](protocols/catalog/tcp.md)
- [**UDP** (User Datagram Protocol)](protocols/catalog/udp.md)
- [QUIC](protocols/catalog/quic.md)
- [**TLS** (Transport Layer Security)](protocols/catalog/tls.md)
- [**DNS** (Domain Name System)](protocols/catalog/dns.md)
- [**HTTP** (Hypertext Transfer Protocol)](protocols/catalog/http.md)
- [**HTTPS** (Hypertext Transfer Protocol Secure)](protocols/catalog/https.md)
- [**SSH** (Secure Shell)](protocols/catalog/ssh.md)
- [Telnet](protocols/catalog/telnet.md)
- [**FTP** (File Transfer Protocol)](protocols/catalog/ftp.md)
- [**TFTP** (Trivial File Transfer Protocol)](protocols/catalog/tftp.md)
- [**SFTP** (SSH File Transfer Protocol)](protocols/catalog/sftp.md)
- [**SMTP** (Simple Mail Transfer Protocol)](protocols/catalog/smtp.md)
- [**IMAP** (Internet Message Access Protocol)](protocols/catalog/imap.md)
- [**POP3** (Post Office Protocol version 3)](protocols/catalog/pop3.md)

</details>

<details>
<summary>Switch control, WAN, and access authentication</summary>

- [**STP** (Spanning Tree Protocol)](protocols/catalog/stp.md)
- [**RSTP** (Rapid Spanning Tree Protocol)](protocols/catalog/rstp.md)
- [**LACP** (Link Aggregation Control Protocol)](protocols/catalog/lacp.md)
- [**CDP** (Cisco Discovery Protocol)](protocols/catalog/cdp.md)
- [**LLDP** (Link Layer Discovery Protocol)](protocols/catalog/lldp.md)
- [**VTP** (VLAN Trunking Protocol)](protocols/catalog/vtp.md)
- [**DTP** (Dynamic Trunking Protocol)](protocols/catalog/dtp.md)
- [**PPP** (Point-to-Point Protocol)](protocols/catalog/ppp.md)
- [**HDLC** (High-Level Data Link Control)](protocols/catalog/hdlc.md)
- [IEEE 802.1X](protocols/catalog/dot1x.md)
- [**RADIUS** (Remote Authentication Dial-In User Service)](protocols/catalog/radius.md)
- [**TACACS+** (Terminal Access Controller Access-Control System Plus)](protocols/catalog/tacacs-plus.md)

</details>

<details>
<summary>Routing, resiliency, and tunneling</summary>

- [**OSPFv2** (Open Shortest Path First version 2)](protocols/catalog/ospfv2.md)
- [**OSPFv3** (Open Shortest Path First version 3)](protocols/catalog/ospfv3.md)
- [**RIP** (Routing Information Protocol)](protocols/catalog/rip.md)
- [**EIGRP** (Enhanced Interior Gateway Routing Protocol)](protocols/catalog/eigrp.md)
- [**BGP** (Border Gateway Protocol)](protocols/catalog/bgp.md)
- [**HSRP** (Hot Standby Router Protocol)](protocols/catalog/hsrp.md)
- [**VRRP** (Virtual Router Redundancy Protocol)](protocols/catalog/vrrp.md)
- [**NAT** (Network Address Translation)](protocols/catalog/nat.md)
- [**PAT** (Port Address Translation)](protocols/catalog/pat.md)
- [**GRE** (Generic Routing Encapsulation)](protocols/catalog/gre.md)
- [**IKEv2** (Internet Key Exchange version 2)](protocols/catalog/ikev2.md)
- [**IPsec** (Internet Protocol Security)](protocols/catalog/ipsec.md)

</details>

<details>
<summary>Operations and automation</summary>

- [**NTP** (Network Time Protocol)](protocols/catalog/ntp.md)
- [**SNMP** (Simple Network Management Protocol)](protocols/catalog/snmp.md)
- [Syslog](protocols/catalog/syslog.md)
- [**NETCONF** (Network Configuration Protocol)](protocols/catalog/netconf.md)
- [**RESTCONF** (RESTCONF Protocol)](protocols/catalog/restconf.md)

</details>

## Supplemental practice

- [Switching, resilience, WAN, IPv6, and automation](extended/README.md).
- [SRWE: wireless, VLANs, DHCP, and static routing](../docs/srwe-bridge.md).
- [Official Cisco 200-301 exam topics](https://learningnetwork.cisco.com/s/ccna-exam-topics).

Cisco lists February 2, 2027 as the last date for v1.1 and February 3, 2027 as the first date for v2.0. Check the official outline before booking. Frame Relay, DMVPN, EIGRP, and eBGP are included as supplemental topics, not promises about exam questions.

# Curriculum

Study the ITN modules first, then move on to switching, routing, and ENSA. The exercises and checkpoints are original and independent of Cisco Networking Academy.

[Topic map](TOPICS.md) | [Student quick start](../docs/student-workflow.md) | [Lecture PDFs](../presentations/README.md)

## Introduction to Networks

1. [Networking Today](itn/01-networking-today.md) - [![Introduction to Computer Networks (PDF)](../presentations/originals/badges/lecture-01.svg)](../presentations/originals/lecture-01.pdf)
   - Network components - LAN and WAN - Internet access - Reliability and security.
2. [Basic Switch and End Device Configuration](itn/02-basic-switch-and-end-device-configuration.md) - [![Basic IOS Configuration and CLI (PDF)](../presentations/originals/badges/lecture-02.svg)](../presentations/originals/lecture-02.pdf)
   - Console and CLI modes - Hostnames - Device and host addresses - Management interfaces - Verify and save.
3. [Protocols and Models](itn/03-protocols-and-models.md) - [![Introduction to Computer Networks (PDF)](../presentations/originals/badges/lecture-01.svg)](../presentations/originals/lecture-01.pdf)
   - Rules and protocols - Standards - OSI and TCP/IP - Encapsulation - Data units.
   - Self-check: `python3 -m ccna quiz itn-connectivity`
4. [Physical Layer](itn/04-physical-layer.md)
   - Signals and media - Copper and fiber - Wireless - Bandwidth, throughput, and goodput.
5. [Number Systems](itn/05-number-systems.md)
   - Binary - Decimal - Hexadecimal - IPv4 octets - IPv6 notation.
6. [Data Link Layer](itn/06-data-link-layer.md)
   - Framing and local delivery - MAC addressing - FCS - Media access.
7. [Ethernet Switching](itn/07-ethernet-switching.md) - [![Ethernet, MAC Addressing and ARP (PDF)](../presentations/originals/badges/lecture-09.svg)](../presentations/originals/lecture-09.pdf)
   - Ethernet frames - MAC learning - Unknown unicast - Forwarding choices - Port speed and duplex.
   - Self-check: `python3 -m ccna quiz itn-ethernet`
8. [Network Layer](itn/08-network-layer.md) - [![Network Layer and IPv4 Subnetting (PDF)](../presentations/originals/badges/lecture-05.svg)](../presentations/originals/lecture-05.pdf) - [![Routing Concepts and Static Routing (PDF)](../presentations/originals/badges/lecture-07.svg)](../presentations/originals/lecture-07.pdf)
   - IP packet and hop - IPv4 and IPv6 headers - Routing table - Default gateway.
9. [Address Resolution](itn/09-address-resolution.md) - [![Ethernet, MAC Addressing and ARP (PDF)](../presentations/originals/badges/lecture-09.svg)](../presentations/originals/lecture-09.pdf)
   - ARP query and reply - Cache - Local versus remote destinations - IPv6 discovery.
10. [Basic Router Configuration](itn/10-basic-router-configuration.md) - [![Basic IOS Configuration and CLI (PDF)](../presentations/originals/badges/lecture-02.svg)](../presentations/originals/lecture-02.pdf)
   - Router configuration modes - LAN interfaces - IPv4 and IPv6 configuration - Verification.
   - Self-check: `python3 -m ccna quiz itn-between-networks`
11. [IPv4 Addressing](itn/11-ipv4-addressing.md) - [![Network Layer and IPv4 Subnetting (PDF)](../presentations/originals/badges/lecture-05.svg)](../presentations/originals/lecture-05.pdf)
   - Network and host portions - Prefix length - Unicast, broadcast, and multicast - Subnetting - VLSM.
12. [IPv6 Addressing](itn/12-ipv6-addressing.md) - [![IPv6 Subnetting and ICMP (PDF)](../presentations/originals/badges/lecture-06.svg)](../presentations/originals/lecture-06.pdf)
   - IPv6 compression - Address types - Link-local addresses - Prefixes - SLAAC and DHCPv6.
13. [ICMP](itn/13-icmp.md) - [![IPv6 Subnetting and ICMP (PDF)](../presentations/originals/badges/lecture-06.svg)](../presentations/originals/lecture-06.pdf)
   - ICMPv4 and ICMPv6 - Echo - Unreachable and Time Exceeded - Ping and traceroute.
   - Self-check: `python3 -m ccna quiz itn-addressing`
14. [Transport Layer](itn/14-transport-layer.md) - [![Transport Layer (PDF)](../presentations/originals/badges/lecture-04.svg)](../presentations/originals/lecture-04.pdf)
   - Ports and sockets - TCP handshake - Sequencing and flow control - UDP.
15. [Application Layer](itn/15-application-layer.md) - [![Application Layer Protocols (PDF)](../presentations/originals/badges/lecture-03.svg)](../presentations/originals/lecture-03.pdf)
   - DNS - DHCP - HTTP and HTTPS - Email - File transfer.
   - Self-check: `python3 -m ccna quiz itn-applications`
16. [Network Security Fundamentals](itn/16-network-security-fundamentals.md)
   - Risk and controls - Access hardening - SSH - Segmentation - Updates and verification.
17. [Build a Small Network](itn/17-build-a-small-network.md)
   - Small-network design - Device and addressing plans - Deployment - Connectivity and troubleshooting.
   - Self-check: `python3 -m ccna quiz itn-small-network`

Final quiz: `python3 -m ccna quiz itn-practice-final`. Download the [Packet Tracer starter activities](../labs/packet-tracer/README.md) or build the [two Packet Tracer assessments](../docs/packet-tracer-finals.md) for hands-on practice.

## Enterprise Networking, Security, and Automation

1. [Single-Area OSPFv2 Concepts](ensa/01-single-area-ospfv2-concepts.md) - [![OSPF Dynamic Routing (PDF)](../presentations/originals/badges/lecture-08.svg)](../presentations/originals/lecture-08.pdf)
   - Link-state routing - Areas - Link costs - Neighbor states - DR and BDR.
2. [Single-Area OSPFv2 Configuration](ensa/02-single-area-ospfv2-configuration.md) - [![OSPF Dynamic Routing (PDF)](../presentations/originals/badges/lecture-08.svg)](../presentations/originals/lecture-08.pdf)
   - Router ID - Interface and network configuration - Passive interfaces - Adjacency and route verification.
   - Self-check: `python3 -m ccna quiz ensa-ospf`
3. [Network Security Concepts](ensa/03-network-security-concepts.md)
   - Threats and risk - Layered controls - Secure management - Monitoring and cryptography.
4. [ACL Concepts](ensa/04-acl-concepts.md)
   - First-match evaluation - Standard and extended ACLs - Wildcards - Direction and placement.
5. [ACLs for IPv4 Configuration](ensa/05-acls-for-ipv4-configuration.md)
   - Named and numbered lists - Interface attachment - Rule order - Counters and authorized testing.
   - Self-check: `python3 -m ccna quiz ensa-security`
6. [NAT for IPv4](ensa/06-nat-for-ipv4.md)
   - Inside and outside roles - Static and dynamic NAT - PAT - Translation verification.
7. [WAN Concepts](ensa/07-wan-concepts.md)
   - WAN topology - Provider links - Serial and Ethernet options - Resilience trade-offs.
8. [VPN and IPsec Concepts](ensa/08-vpn-and-ipsec-concepts.md)
   - Tunneling versus encryption - IPsec - IKE - Security associations and verification.
   - Self-check: `python3 -m ccna quiz ensa-wan`
9. [QoS Concepts](ensa/09-qos-concepts.md)
   - Classification and marking - Queueing - Scheduling - Shaping and policing.
10. [Network Management](ensa/10-network-management.md)
   - Time synchronization - Syslog - SNMP - Discovery and operational evidence.
11. [Network Design](ensa/11-network-design.md) - [![VLAN and Inter-VLAN Routing (PDF)](../presentations/originals/badges/lecture-10.svg)](../presentations/originals/lecture-10.pdf)
   - Hierarchical design - Access and distribution roles - Redundancy and growth.
12. [Network Troubleshooting](ensa/12-network-troubleshooting.md) - [![STP and EtherChannel (PDF)](../presentations/originals/badges/lecture-11.svg)](../presentations/originals/lecture-11.pdf)
   - Baseline - Hypothesis - Layer-by-layer isolation - Return path and verification.
   - Self-check: `python3 -m ccna quiz ensa-operations`
13. [Network Virtualization](ensa/13-network-virtualization.md)
   - Virtual machines - Containers - VRFs - Overlays - Virtualized networks.
14. [Network Automation](ensa/14-network-automation.md)
   - Structured data - APIs - NETCONF and RESTCONF - Predictive and generative AI - Change validation.
   - Self-check: `python3 -m ccna quiz ensa-emerging`

Combined ENSA practice from this question bank: `python3 -m ccna quiz ensa-practice`.

## INF 313 companion

- [Guide to the eleven practice lectures](../docs/inf313-lecture-guide.md).
| Practice topic | Related curriculum | Original presentation |
| --- | --- | --- |
| Introduction to Computer Networks | [Networking Today](itn/01-networking-today.md), [Protocols and Models](itn/03-protocols-and-models.md) | [![Introduction to Computer Networks (PDF)](../presentations/originals/badges/lecture-01.svg)](../presentations/originals/lecture-01.pdf) |
| Basic IOS Configuration and CLI | [Basic Switch and End Device Configuration](itn/02-basic-switch-and-end-device-configuration.md), [Basic Router Configuration](itn/10-basic-router-configuration.md) | [![Basic IOS Configuration and CLI (PDF)](../presentations/originals/badges/lecture-02.svg)](../presentations/originals/lecture-02.pdf) |
| Application Layer Protocols | [Application Layer](itn/15-application-layer.md) | [![Application Layer Protocols (PDF)](../presentations/originals/badges/lecture-03.svg)](../presentations/originals/lecture-03.pdf) |
| Transport Layer | [Transport Layer](itn/14-transport-layer.md) | [![Transport Layer (PDF)](../presentations/originals/badges/lecture-04.svg)](../presentations/originals/lecture-04.pdf) |
| Network Layer and IPv4 Subnetting | [Network Layer](itn/08-network-layer.md), [IPv4 Addressing](itn/11-ipv4-addressing.md) | [![Network Layer and IPv4 Subnetting (PDF)](../presentations/originals/badges/lecture-05.svg)](../presentations/originals/lecture-05.pdf) |
| IPv6 Subnetting and ICMP | [IPv6 Addressing](itn/12-ipv6-addressing.md), [ICMP](itn/13-icmp.md), [IPv6 practice](extended/04-ipv6.md) | [![IPv6 Subnetting and ICMP (PDF)](../presentations/originals/badges/lecture-06.svg)](../presentations/originals/lecture-06.pdf) |
| Routing Concepts and Static Routing | [Network Layer](itn/08-network-layer.md), [Routing practice](extended/02-routing.md) | [![Routing Concepts and Static Routing (PDF)](../presentations/originals/badges/lecture-07.svg)](../presentations/originals/lecture-07.pdf) |
| OSPF Dynamic Routing | [Single-Area OSPFv2 Concepts](ensa/01-single-area-ospfv2-concepts.md), [Single-Area OSPFv2 Configuration](ensa/02-single-area-ospfv2-configuration.md) | [![OSPF Dynamic Routing (PDF)](../presentations/originals/badges/lecture-08.svg)](../presentations/originals/lecture-08.pdf) |
| Ethernet, MAC Addressing and ARP | [Ethernet Switching](itn/07-ethernet-switching.md), [Address Resolution](itn/09-address-resolution.md) | [![Ethernet, MAC Addressing and ARP (PDF)](../presentations/originals/badges/lecture-09.svg)](../presentations/originals/lecture-09.pdf) |
| VLAN and Inter-VLAN Routing | [Switching practice](extended/01-switching.md), [Network Design](ensa/11-network-design.md) | [![VLAN and Inter-VLAN Routing (PDF)](../presentations/originals/badges/lecture-10.svg)](../presentations/originals/lecture-10.pdf) |
| STP and EtherChannel | [Switching practice](extended/01-switching.md), [Network Troubleshooting](ensa/12-network-troubleshooting.md) | [![STP and EtherChannel (PDF)](../presentations/originals/badges/lecture-11.svg)](../presentations/originals/lecture-11.pdf) |

- [All original lecture PDFs](../presentations/README.md).
- [Four-segment campus workshop](../labs/guided/four-segment-campus.md) and [worked solutions](../docs/worked-solutions.md).
- INF 313 practice variants: `python3 -m ccna quiz inf313-practice`.

## Protocols and deep dives

[Advanced study notes](deep-dive/README.md) cover packet size, IPv6 discovery, wireless roaming, and automated change validation.

### OSI layers and individual protocols

- [All seven OSI layers and a complete packet walk](protocols/04-osi-model.md)
- [Full topic and subtopic index](TOPICS.md)
- [Abbreviation glossary](GLOSSARY.md)
- [Packet walkthroughs and coding examples](protocols/README.md)

### Link, network, and address assignment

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

### Transport, web, remote access, and file transfer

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

### Switch control, WAN, and access authentication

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

### Routing, resiliency, and tunneling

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

### Operations and automation

- [**NTP** (Network Time Protocol)](protocols/catalog/ntp.md)
- [**SNMP** (Simple Network Management Protocol)](protocols/catalog/snmp.md)
- [Syslog](protocols/catalog/syslog.md)
- [**NETCONF** (Network Configuration Protocol)](protocols/catalog/netconf.md)
- [**RESTCONF** (RESTCONF Protocol)](protocols/catalog/restconf.md)

- [Protocol walkthroughs and coding examples](protocols/README.md).
- [MTU, IPv6 discovery, wireless roaming, and change validation](deep-dive/README.md).

## Supplemental practice

- [Switching, resilience, WAN, IPv6, and automation](extended/README.md).
- [SRWE: wireless, VLANs, DHCP, and static routing](../docs/srwe-bridge.md).
- [Official Cisco 200-301 exam topics](https://learningnetwork.cisco.com/s/ccna-exam-topics).

Cisco lists February 2, 2027 as the last date for v1.1 and February 3, 2027 as the first date for v2.0. Check the official outline before booking. Frame Relay, DMVPN, EIGRP, and eBGP are included as supplemental topics, not promises about exam questions.

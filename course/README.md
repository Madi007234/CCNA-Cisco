# Curriculum

Study the ITN modules first, then move on to switching, routing, and ENSA. The exercises and checkpoints are original and independent of Cisco Networking Academy.

## Introduction to Networks

1. [Networking Today](itn/01-networking-today.md)
   - Network components · LAN and WAN · Internet access · Reliability and security.
2. [Basic Switch and End Device Configuration](itn/02-basic-switch-and-end-device-configuration.md)
   - Console and CLI modes · Hostnames · Device and host addresses · Management interfaces · Verify and save.
3. [Protocols and Models](itn/03-protocols-and-models.md)
   - Rules and protocols · Standards · OSI and TCP/IP · Encapsulation · Data units.
   - Self-check: `python3 -m ccna quiz itn-connectivity`
4. [Physical Layer](itn/04-physical-layer.md)
   - Signals and media · Copper and fiber · Wireless · Bandwidth, throughput, and goodput.
5. [Number Systems](itn/05-number-systems.md)
   - Binary · Decimal · Hexadecimal · IPv4 octets · IPv6 notation.
6. [Data Link Layer](itn/06-data-link-layer.md)
   - Framing and local delivery · MAC addressing · FCS · Media access.
7. [Ethernet Switching](itn/07-ethernet-switching.md)
   - Ethernet frames · MAC learning · Unknown unicast · Forwarding choices · Port speed and duplex.
   - Self-check: `python3 -m ccna quiz itn-ethernet`
8. [Network Layer](itn/08-network-layer.md)
   - IP packet and hop · IPv4 and IPv6 headers · Routing table · Default gateway.
9. [Address Resolution](itn/09-address-resolution.md)
   - ARP query and reply · Cache · Local versus remote destinations · IPv6 discovery.
10. [Basic Router Configuration](itn/10-basic-router-configuration.md)
   - Router configuration modes · LAN interfaces · IPv4 and IPv6 configuration · Verification.
   - Self-check: `python3 -m ccna quiz itn-between-networks`
11. [IPv4 Addressing](itn/11-ipv4-addressing.md)
   - Network and host portions · Prefix length · Unicast, broadcast, and multicast · Subnetting · VLSM.
12. [IPv6 Addressing](itn/12-ipv6-addressing.md)
   - IPv6 compression · Address types · Link-local addresses · Prefixes · SLAAC and DHCPv6.
13. [ICMP](itn/13-icmp.md)
   - ICMPv4 and ICMPv6 · Echo · Unreachable and Time Exceeded · Ping and traceroute.
   - Self-check: `python3 -m ccna quiz itn-addressing`
14. [Transport Layer](itn/14-transport-layer.md)
   - Ports and sockets · TCP handshake · Sequencing and flow control · UDP.
15. [Application Layer](itn/15-application-layer.md)
   - DNS · DHCP · HTTP and HTTPS · Email · File transfer.
   - Self-check: `python3 -m ccna quiz itn-applications`
16. [Network Security Fundamentals](itn/16-network-security-fundamentals.md)
   - Risk and controls · Access hardening · SSH · Segmentation · Updates and verification.
17. [Build a Small Network](itn/17-build-a-small-network.md)
   - Small-network design · Device and addressing plans · Deployment · Connectivity and troubleshooting.
   - Self-check: `python3 -m ccna quiz itn-small-network`

Final quiz: `python3 -m ccna quiz itn-practice-final`. Build the [two Packet Tracer assessments](../docs/packet-tracer-finals.md) for hands-on practice.

## Enterprise Networking, Security, and Automation

1. [Single-Area OSPFv2 Concepts](ensa/01-single-area-ospfv2-concepts.md)
   - Link-state routing · Areas · Link costs · Neighbor states · DR and BDR.
2. [Single-Area OSPFv2 Configuration](ensa/02-single-area-ospfv2-configuration.md)
   - Router ID · Interface and network configuration · Passive interfaces · Adjacency and route verification.
   - Self-check: `python3 -m ccna quiz ensa-ospf`
3. [Network Security Concepts](ensa/03-network-security-concepts.md)
   - Threats and risk · Layered controls · Secure management · Monitoring and cryptography.
4. [ACL Concepts](ensa/04-acl-concepts.md)
   - First-match evaluation · Standard and extended ACLs · Wildcards · Direction and placement.
5. [ACLs for IPv4 Configuration](ensa/05-acls-for-ipv4-configuration.md)
   - Named and numbered lists · Interface attachment · Rule order · Counters and authorized testing.
   - Self-check: `python3 -m ccna quiz ensa-security`
6. [NAT for IPv4](ensa/06-nat-for-ipv4.md)
   - Inside and outside roles · Static and dynamic NAT · PAT · Translation verification.
7. [WAN Concepts](ensa/07-wan-concepts.md)
   - WAN topology · Provider links · Serial and Ethernet options · Resilience trade-offs.
8. [VPN and IPsec Concepts](ensa/08-vpn-and-ipsec-concepts.md)
   - Tunneling versus encryption · IPsec · IKE · Security associations and verification.
   - Self-check: `python3 -m ccna quiz ensa-wan`
9. [QoS Concepts](ensa/09-qos-concepts.md)
   - Classification and marking · Queueing · Scheduling · Shaping and policing.
10. [Network Management](ensa/10-network-management.md)
   - Time synchronization · Syslog · SNMP · Discovery and operational evidence.
11. [Network Design](ensa/11-network-design.md)
   - Hierarchical design · Access and distribution roles · Redundancy and growth.
12. [Network Troubleshooting](ensa/12-network-troubleshooting.md)
   - Baseline · Hypothesis · Layer-by-layer isolation · Return path and verification.
   - Self-check: `python3 -m ccna quiz ensa-operations`
13. [Network Virtualization](ensa/13-network-virtualization.md)
   - Virtual machines · Containers · VRFs · Overlays · Virtualized networks.
14. [Network Automation](ensa/14-network-automation.md)
   - Structured data · APIs · NETCONF and RESTCONF · Predictive and generative AI · Change validation.
   - Self-check: `python3 -m ccna quiz ensa-emerging`

Combined ENSA practice from this question bank: `python3 -m ccna quiz ensa-practice`.

## INF 313 companion

- [Guide to the eleven practice lectures](../docs/inf313-lecture-guide.md).
- [Download the eleven editable PowerPoint companions](../presentations/README.md).
- [Four-segment campus workshop](../labs/guided/four-segment-campus.md) and [worked solutions](../docs/worked-solutions.md).
- INF 313 practice variants: `python3 -m ccna quiz inf313-practice`.

## Protocols and deep dives

[Advanced study notes](deep-dive/README.md) cover packet size, IPv6 discovery, wireless roaming, and automated change validation.

### OSI layers and individual protocols

- [All seven OSI layers and a complete packet walk](protocols/04-osi-model.md)
- [Full topic and subtopic index](TOPICS.md)
- [Packet walkthroughs and coding examples](protocols/README.md)

### Link, network, and address assignment

- [Ethernet](protocols/catalog/ethernet.md)
- [IEEE 802.1Q](protocols/catalog/dot1q.md)
- [ARP](protocols/catalog/arp.md)
- [IPv4](protocols/catalog/ipv4.md)
- [IPv6](protocols/catalog/ipv6.md)
- [IPv6 Neighbor Discovery](protocols/catalog/ndp.md)
- [SLAAC](protocols/catalog/slaac.md)
- [ICMPv4](protocols/catalog/icmpv4.md)
- [ICMPv6](protocols/catalog/icmpv6.md)
- [DHCPv4](protocols/catalog/dhcpv4.md)
- [DHCPv6](protocols/catalog/dhcpv6.md)

### Transport, web, remote access, and file transfer

- [TCP](protocols/catalog/tcp.md)
- [UDP](protocols/catalog/udp.md)
- [QUIC](protocols/catalog/quic.md)
- [TLS](protocols/catalog/tls.md)
- [DNS](protocols/catalog/dns.md)
- [HTTP](protocols/catalog/http.md)
- [HTTPS](protocols/catalog/https.md)
- [SSH](protocols/catalog/ssh.md)
- [Telnet](protocols/catalog/telnet.md)
- [FTP](protocols/catalog/ftp.md)
- [TFTP](protocols/catalog/tftp.md)
- [SFTP](protocols/catalog/sftp.md)
- [SMTP](protocols/catalog/smtp.md)
- [IMAP](protocols/catalog/imap.md)
- [POP3](protocols/catalog/pop3.md)

### Switch control, WAN, and access authentication

- [STP](protocols/catalog/stp.md)
- [RSTP](protocols/catalog/rstp.md)
- [LACP](protocols/catalog/lacp.md)
- [CDP](protocols/catalog/cdp.md)
- [LLDP](protocols/catalog/lldp.md)
- [VTP](protocols/catalog/vtp.md)
- [DTP](protocols/catalog/dtp.md)
- [PPP](protocols/catalog/ppp.md)
- [HDLC](protocols/catalog/hdlc.md)
- [IEEE 802.1X](protocols/catalog/dot1x.md)
- [RADIUS](protocols/catalog/radius.md)
- [TACACS+](protocols/catalog/tacacs-plus.md)

### Routing, resiliency, and tunneling

- [OSPFv2](protocols/catalog/ospfv2.md)
- [OSPFv3](protocols/catalog/ospfv3.md)
- [RIP](protocols/catalog/rip.md)
- [EIGRP](protocols/catalog/eigrp.md)
- [BGP](protocols/catalog/bgp.md)
- [HSRP](protocols/catalog/hsrp.md)
- [VRRP](protocols/catalog/vrrp.md)
- [NAT](protocols/catalog/nat.md)
- [PAT](protocols/catalog/pat.md)
- [GRE](protocols/catalog/gre.md)
- [IKEv2](protocols/catalog/ikev2.md)
- [IPsec](protocols/catalog/ipsec.md)

### Operations and automation

- [NTP](protocols/catalog/ntp.md)
- [SNMP](protocols/catalog/snmp.md)
- [Syslog](protocols/catalog/syslog.md)
- [NETCONF](protocols/catalog/netconf.md)
- [RESTCONF](protocols/catalog/restconf.md)

- [Protocol walkthroughs and coding examples](protocols/README.md).
- [MTU, IPv6 discovery, wireless roaming, and change validation](deep-dive/README.md).

## Supplemental practice

- [Switching, resilience, WAN, IPv6, and automation](extended/README.md).
- [SRWE: wireless, VLANs, DHCP, and static routing](../docs/srwe-bridge.md).
- [Official Cisco 200-301 exam topics](https://learningnetwork.cisco.com/s/ccna-exam-topics).

Cisco lists February 2, 2027 as the last date for v1.1 and February 3, 2027 as the first date for v2.0. Check the official outline before booking. Frame Relay, DMVPN, EIGRP, and eBGP are included as supplemental topics, not promises about exam questions.

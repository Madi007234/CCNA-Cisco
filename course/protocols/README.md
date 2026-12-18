# CCNA protocol index

Start with the [seven OSI layers](04-osi-model.md), then open a protocol below. Each page explains the job, the messages or decisions in order, the default ports or link identifiers where relevant, and how to verify normal behavior.

[Abbreviation glossary](../GLOSSARY.md)

## Individual protocol pages

### Link, network, and address assignment

- [Ethernet](catalog/ethernet.md)
- [IEEE 802.1Q](catalog/dot1q.md)
- [**ARP** (Address Resolution Protocol)](catalog/arp.md)
- [**IPv4** (Internet Protocol version 4)](catalog/ipv4.md)
- [**IPv6** (Internet Protocol version 6)](catalog/ipv6.md)
- [**NDP** (Neighbor Discovery Protocol)](catalog/ndp.md)
- [**SLAAC** (Stateless Address Autoconfiguration)](catalog/slaac.md)
- [**ICMPv4** (Internet Control Message Protocol for IPv4)](catalog/icmpv4.md)
- [**ICMPv6** (Internet Control Message Protocol for IPv6)](catalog/icmpv6.md)
- [**DHCPv4** (Dynamic Host Configuration Protocol for IPv4)](catalog/dhcpv4.md)
- [**DHCPv6** (Dynamic Host Configuration Protocol for IPv6)](catalog/dhcpv6.md)

### Transport, web, remote access, and file transfer

- [**TCP** (Transmission Control Protocol)](catalog/tcp.md)
- [**UDP** (User Datagram Protocol)](catalog/udp.md)
- [QUIC](catalog/quic.md)
- [**TLS** (Transport Layer Security)](catalog/tls.md)
- [**DNS** (Domain Name System)](catalog/dns.md)
- [**HTTP** (Hypertext Transfer Protocol)](catalog/http.md)
- [**HTTPS** (Hypertext Transfer Protocol Secure)](catalog/https.md)
- [**SSH** (Secure Shell)](catalog/ssh.md)
- [Telnet](catalog/telnet.md)
- [**FTP** (File Transfer Protocol)](catalog/ftp.md)
- [**TFTP** (Trivial File Transfer Protocol)](catalog/tftp.md)
- [**SFTP** (SSH File Transfer Protocol)](catalog/sftp.md)
- [**SMTP** (Simple Mail Transfer Protocol)](catalog/smtp.md)
- [**IMAP** (Internet Message Access Protocol)](catalog/imap.md)
- [**POP3** (Post Office Protocol version 3)](catalog/pop3.md)

### Switch control, WAN, and access authentication

- [**STP** (Spanning Tree Protocol)](catalog/stp.md)
- [**RSTP** (Rapid Spanning Tree Protocol)](catalog/rstp.md)
- [**LACP** (Link Aggregation Control Protocol)](catalog/lacp.md)
- [**CDP** (Cisco Discovery Protocol)](catalog/cdp.md)
- [**LLDP** (Link Layer Discovery Protocol)](catalog/lldp.md)
- [**VTP** (VLAN Trunking Protocol)](catalog/vtp.md)
- [**DTP** (Dynamic Trunking Protocol)](catalog/dtp.md)
- [**PPP** (Point-to-Point Protocol)](catalog/ppp.md)
- [**HDLC** (High-Level Data Link Control)](catalog/hdlc.md)
- [IEEE 802.1X](catalog/dot1x.md)
- [**RADIUS** (Remote Authentication Dial-In User Service)](catalog/radius.md)
- [**TACACS+** (Terminal Access Controller Access-Control System Plus)](catalog/tacacs-plus.md)

### Routing, resiliency, and tunneling

- [**OSPFv2** (Open Shortest Path First version 2)](catalog/ospfv2.md)
- [**OSPFv3** (Open Shortest Path First version 3)](catalog/ospfv3.md)
- [**RIP** (Routing Information Protocol)](catalog/rip.md)
- [**EIGRP** (Enhanced Interior Gateway Routing Protocol)](catalog/eigrp.md)
- [**BGP** (Border Gateway Protocol)](catalog/bgp.md)
- [**HSRP** (Hot Standby Router Protocol)](catalog/hsrp.md)
- [**VRRP** (Virtual Router Redundancy Protocol)](catalog/vrrp.md)
- [**NAT** (Network Address Translation)](catalog/nat.md)
- [**PAT** (Port Address Translation)](catalog/pat.md)
- [**GRE** (Generic Routing Encapsulation)](catalog/gre.md)
- [**IKEv2** (Internet Key Exchange version 2)](catalog/ikev2.md)
- [**IPsec** (Internet Protocol Security)](catalog/ipsec.md)

### Operations and automation

- [**NTP** (Network Time Protocol)](catalog/ntp.md)
- [**SNMP** (Simple Network Management Protocol)](catalog/snmp.md)
- [Syslog](catalog/syslog.md)
- [**NETCONF** (Network Configuration Protocol)](catalog/netconf.md)
- [**RESTCONF** (RESTCONF Protocol)](catalog/restconf.md)

## Packet walkthroughs and exercises

- [Link and addressing protocols](01-link-and-addressing.md)
- [Transport and application protocols](02-transport-and-applications.md)
- [Switching, routing, and network services](03-switching-routing-and-services.md)
- [Compare SSH, Telnet, HTTP, HTTPS, and DHCP](05-application-and-management.md)
- [Runnable offline Python examples](../../examples/protocols/README.md)

The index covers CCNA-focused protocols and selected supplements. NAT, PAT, and SLAAC are mechanisms rather than standalone transport protocols. Verify any port or protocol observation on an isolated network you are authorized to use.

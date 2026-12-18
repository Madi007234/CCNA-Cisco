# Protocol reference

Find the protocol by what you are trying to verify. Open its entry for message order, relevant ports or identifiers, and an isolated lab check.

| Start here | What to look for |
| --- | --- |
| [Seven OSI layers](04-osi-model.md) | Which layer owns each address, header, and decision. |
| [Link and addressing](01-link-and-addressing.md) | What happens from frame delivery to address assignment. |
| [Transport and applications](02-transport-and-applications.md) | How connections, sockets, and services work together. |
| [Switching, routing, and services](03-switching-routing-and-services.md) | Where control traffic changes the forwarding state. |
| [SSH, Telnet, HTTP, HTTPS, and DHCP](05-application-and-management.md) | How to distinguish remote access, web traffic, and address leases. |
| [Runnable Python examples](../../examples/protocols/README.md) | Inspect addresses, packet sizes, and protocol behavior offline. |

## Link, network, and address assignment

| Protocol or mechanism | What it does |
| --- | --- |
| [Ethernet](catalog/ethernet.md) | Carries frames between interfaces on a local link. |
| [IEEE 802.1Q](catalog/dot1q.md) | Identifies VLANs on a shared Ethernet trunk. |
| [**ARP** (Address Resolution Protocol)](catalog/arp.md) | Finds the link-layer address for an IPv4 next hop. |
| [**IPv4** (Internet Protocol version 4)](catalog/ipv4.md) | Addresses hosts and carries packets between networks. |
| [**IPv6** (Internet Protocol version 6)](catalog/ipv6.md) | Carries packets using 128-bit addresses. |
| [**NDP** (Neighbor Discovery Protocol)](catalog/ndp.md) | Discovers IPv6 routers, neighbors, and reachability. |
| [**SLAAC** (Stateless Address Autoconfiguration)](catalog/slaac.md) | Forms an IPv6 address from advertised prefix information. |
| [**ICMPv4** (Internet Control Message Protocol for IPv4)](catalog/icmpv4.md) | Reports IPv4 forwarding problems and carries Echo messages. |
| [**ICMPv6** (Internet Control Message Protocol for IPv6)](catalog/icmpv6.md) | Carries IPv6 diagnostics and supports Neighbor Discovery. |
| [**DHCPv4** (Dynamic Host Configuration Protocol for IPv4)](catalog/dhcpv4.md) | Leases IPv4 addresses and supplies configuration options. |
| [**DHCPv6** (Dynamic Host Configuration Protocol for IPv6)](catalog/dhcpv6.md) | Supplies IPv6 addresses, configuration options, or delegated prefixes. |

## Transport, web, remote access, and file transfer

| Protocol or mechanism | What it does |
| --- | --- |
| [**TCP** (Transmission Control Protocol)](catalog/tcp.md) | Delivers an ordered byte stream with reliability and flow control. |
| [**UDP** (User Datagram Protocol)](catalog/udp.md) | Sends independent datagrams without built-in delivery guarantees. |
| [QUIC](catalog/quic.md) | Provides secure, multiplexed transport over UDP. |
| [**TLS** (Transport Layer Security)](catalog/tls.md) | Protects data in transit and authenticates peers as configured. |
| [**DNS** (Domain Name System)](catalog/dns.md) | Resolves names and publishes other resource records. |
| [**HTTP** (Hypertext Transfer Protocol)](catalog/http.md) | Defines web requests, responses, methods, and status codes. |
| [**HTTPS** (Hypertext Transfer Protocol Secure)](catalog/https.md) | Protects HTTP exchanges with TLS. |
| [**SSH** (Secure Shell)](catalog/ssh.md) | Provides encrypted remote login and command execution. |
| [Telnet](catalog/telnet.md) | Provides legacy remote terminal access without encryption. |
| [**FTP** (File Transfer Protocol)](catalog/ftp.md) | Transfers files using separate control and data connections. |
| [**TFTP** (Trivial File Transfer Protocol)](catalog/tftp.md) | Transfers files over UDP with a small command set. |
| [**SFTP** (SSH File Transfer Protocol)](catalog/sftp.md) | Manages and transfers files over SSH. |
| [**SMTP** (Simple Mail Transfer Protocol)](catalog/smtp.md) | Submits and relays email messages. |
| [**IMAP** (Internet Message Access Protocol)](catalog/imap.md) | Accesses and synchronizes mail kept on a server. |
| [**POP3** (Post Office Protocol version 3)](catalog/pop3.md) | Retrieves messages from a mailbox. |

## Switch control, WAN, and access authentication

| Protocol or mechanism | What it does |
| --- | --- |
| [**STP** (Spanning Tree Protocol)](catalog/stp.md) | Prevents Layer 2 loops by selecting a forwarding tree. |
| [**RSTP** (Rapid Spanning Tree Protocol)](catalog/rstp.md) | Recalculates the spanning tree more quickly when conditions allow. |
| [**LACP** (Link Aggregation Control Protocol)](catalog/lacp.md) | Negotiates which links join a logical bundle. |
| [**PAgP** (Port Aggregation Protocol)](catalog/pagp.md) | Negotiates EtherChannel members on compatible Cisco switches. |
| [**CDP** (Cisco Discovery Protocol)](catalog/cdp.md) | Advertises directly connected Cisco device and port information. |
| [**LLDP** (Link Layer Discovery Protocol)](catalog/lldp.md) | Advertises neighbor identity and port information across vendors. |
| [**VTP** (VLAN Trunking Protocol)](catalog/vtp.md) | Distributes VLAN database information in a compatible Cisco domain. |
| [**DTP** (Dynamic Trunking Protocol)](catalog/dtp.md) | Negotiates trunking on supported Cisco switch ports. |
| [**PPP** (Point-to-Point Protocol)](catalog/ppp.md) | Encapsulates traffic across a point-to-point link and negotiates link options. |
| [**HDLC** (High-Level Data Link Control)](catalog/hdlc.md) | Frames traffic on serial links and related point-to-point media. |
| [IEEE 802.1X](catalog/dot1x.md) | Controls access through a switch port or network authenticator. |
| [**CAPWAP** (Control and Provisioning of Wireless Access Points)](catalog/capwap.md) | Connects managed APs to a wireless controller. |
| [**RADIUS** (Remote Authentication Dial-In User Service)](catalog/radius.md) | Supports centralized authentication, authorization, and accounting. |
| [**TACACS+** (Terminal Access Controller Access-Control System Plus)](catalog/tacacs-plus.md) | Supports centralized administration and command authorization. |

## Routing, resiliency, and tunneling

| Protocol or mechanism | What it does |
| --- | --- |
| [**OSPFv2** (Open Shortest Path First version 2)](catalog/ospfv2.md) | Exchanges IPv4 link-state information within a routing domain. |
| [**OSPFv3** (Open Shortest Path First version 3)](catalog/ospfv3.md) | Exchanges link-state information, commonly for IPv6 routing. |
| [**RIP** (Routing Information Protocol)](catalog/rip.md) | Exchanges distance-vector routes using hop count. |
| [**EIGRP** (Enhanced Interior Gateway Routing Protocol)](catalog/eigrp.md) | Exchanges routes and computes loop-free paths with DUAL. |
| [**BGP** (Border Gateway Protocol)](catalog/bgp.md) | Exchanges reachability and applies routing policy between peers. |
| [**HSRP** (Hot Standby Router Protocol)](catalog/hsrp.md) | Provides a virtual default gateway with active and standby routers. |
| [**VRRP** (Virtual Router Redundancy Protocol)](catalog/vrrp.md) | Provides a standard virtual router for default-gateway redundancy. |
| [**NAT** (Network Address Translation)](catalog/nat.md) | Rewrites IP addresses across a translation boundary. |
| [**PAT** (Port Address Translation)](catalog/pat.md) | Shares an address across flows by translating transport identifiers. |
| [**GRE** (Generic Routing Encapsulation)](catalog/gre.md) | Encapsulates traffic for tunneling without adding encryption. |
| [**IKEv2** (Internet Key Exchange version 2)](catalog/ikev2.md) | Authenticates peers and negotiates IPsec security associations. |
| [**IPsec** (Internet Protocol Security)](catalog/ipsec.md) | Protects IP traffic with authentication and, with ESP encryption, confidentiality. |

## Operations and automation

| Protocol or mechanism | What it does |
| --- | --- |
| [**NTP** (Network Time Protocol)](catalog/ntp.md) | Synchronizes clocks across networked devices. |
| [**SNMP** (Simple Network Management Protocol)](catalog/snmp.md) | Reads device management data and delivers notifications. |
| [Syslog](catalog/syslog.md) | Formats and transports system event messages. |
| [**NETCONF** (Network Configuration Protocol)](catalog/netconf.md) | Reads and changes network configuration through structured operations. |
| [**RESTCONF** (RESTCONF Protocol)](catalog/restconf.md) | Exposes YANG-modeled configuration and state through HTTP. |

NAT, PAT, and SLAAC are networking mechanisms rather than standalone transport protocols. Use these examples only in a simulator or on a network you are authorized to test.

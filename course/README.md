# Curriculum

Read each lesson, open the **Lecture** link where one is available, then complete the task in **Due**. Milestones are relative to your progress, not calendar deadlines. For separate study paths and lookup material, see the [reference desk](../docs/reference.md).

The checkpoints and midterms are practice assessments for this repository, not Cisco Networking Academy exams.

## Introduction to Networks

<table>
  <thead>
    <tr><th scope="col">No.</th><th scope="col">Section</th><th scope="col">Topic</th><th scope="col">Readings</th><th scope="col">Due</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <th scope="rowgroup" rowspan="3">Getting connected</th>
      <td><a href="itn/01-networking-today.md">Networking Today</a><br />Network components, LAN and WAN, Internet access, Reliability and security.</td>
      <td><a href="../presentations/originals/lecture-01.pdf">Lecture</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>2</td>
      <td><a href="itn/02-basic-switch-and-end-device-configuration.md">Basic Switch and End Device Configuration</a><br />Console and CLI modes, Hostnames, Device and host addresses, Management interfaces, Verify and save.</td>
      <td><a href="../presentations/originals/lecture-02.pdf">Lecture</a></td>
      <td><a href="../labs/switch-access-management/README.md">Switch setup</a></td>
    </tr>
    <tr>
      <td>3</td>
      <td><a href="itn/03-protocols-and-models.md">Protocols and Models</a><br />Rules and protocols, Standards, OSI and TCP/IP, Encapsulation, Data units, Packet walkthrough from DNS to HTTPS.</td>
      <td><a href="../presentations/originals/lecture-01.pdf">Lecture</a></td>
      <td>Lesson self-check</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 1</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>Basic connectivity and communications</strong></td>
      <td><a href="assessments/itn-connectivity.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz itn-connectivity</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>4</td>
      <th scope="rowgroup" rowspan="4">Ethernet and media</th>
      <td><a href="itn/04-physical-layer.md">Physical Layer</a><br />Signals and media, Copper and fiber, Wireless, Bandwidth, throughput, and goodput.</td>
      <td><a href="itn/04-physical-layer.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>5</td>
      <td><a href="itn/05-number-systems.md">Number Systems</a><br />Binary, Decimal, Hexadecimal, IPv4 octets, IPv6 notation.</td>
      <td><a href="itn/05-number-systems.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>6</td>
      <td><a href="itn/06-data-link-layer.md">Data Link Layer</a><br />Framing and local delivery, MAC addressing, FCS, Media access.</td>
      <td><a href="itn/06-data-link-layer.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>7</td>
      <td><a href="itn/07-ethernet-switching.md">Ethernet Switching</a><br />Ethernet frames, MAC learning, Unknown unicast, Forwarding choices, Port speed and duplex.</td>
      <td><a href="../presentations/originals/lecture-09.pdf">Lecture</a></td>
      <td>Inspect a MAC address table</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 2</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>Ethernet concepts</strong></td>
      <td><a href="assessments/itn-ethernet.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz itn-ethernet</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>8</td>
      <th scope="rowgroup" rowspan="3">Communicating between networks</th>
      <td><a href="itn/08-network-layer.md">Network Layer</a><br />IP packet and hop, IPv4 and IPv6 headers, Routing table, Default gateway.</td>
      <td><a href="../presentations/originals/lecture-05.pdf">Lecture</a><br /><a href="../presentations/originals/lecture-07.pdf">Lecture</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>9</td>
      <td><a href="itn/09-address-resolution.md">Address Resolution</a><br />ARP query and reply, Cache, Local versus remote destinations, IPv6 discovery.</td>
      <td><a href="../presentations/originals/lecture-09.pdf">Lecture</a></td>
      <td>Capture an ARP exchange</td>
    </tr>
    <tr>
      <td>10</td>
      <td><a href="itn/10-basic-router-configuration.md">Basic Router Configuration</a><br />Router configuration modes, LAN interfaces, IPv4 and IPv6 configuration, Verification.</td>
      <td><a href="../presentations/originals/lecture-02.pdf">Lecture</a></td>
      <td><a href="../labs/router-dual-stack/README.md">Dual-stack router</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 3</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>Communicating between networks</strong></td>
      <td><a href="assessments/itn-between-networks.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz itn-between-networks</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>Midterm</strong></td>
      <th scope="row">Practice exam</th>
      <td><strong>ITN midterm</strong>, modules 1-10</td>
      <td><a href="assessments/midterms.md#itn-midterm">Instructions and scoring</a></td>
      <td><code>python3 -m ccna quiz itn-midterm</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>11</td>
      <th scope="rowgroup" rowspan="3">IP addressing</th>
      <td><a href="itn/11-ipv4-addressing.md">IPv4 Addressing</a><br />Network and host portions, Prefix length, Unicast, broadcast, and multicast, Subnetting, VLSM.</td>
      <td><a href="../presentations/originals/lecture-05.pdf">Lecture</a></td>
      <td>Calculate three subnets</td>
    </tr>
    <tr>
      <td>12</td>
      <td><a href="itn/12-ipv6-addressing.md">IPv6 Addressing</a><br />IPv6 compression, Address types, Link-local addresses, Prefixes, SLAAC and DHCPv6.</td>
      <td><a href="../presentations/originals/lecture-06.pdf">Lecture</a></td>
      <td>Verify IPv6 addresses</td>
    </tr>
    <tr>
      <td>13</td>
      <td><a href="itn/13-icmp.md">ICMP</a><br />ICMPv4 and ICMPv6, Echo, Unreachable and Time Exceeded, Ping and traceroute.</td>
      <td><a href="../presentations/originals/lecture-06.pdf">Lecture</a></td>
      <td>Run ping and traceroute</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 4</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>IP addressing</strong></td>
      <td><a href="assessments/itn-addressing.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz itn-addressing</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>14</td>
      <th scope="rowgroup" rowspan="2">Network applications</th>
      <td><a href="itn/14-transport-layer.md">Transport Layer</a><br />Ports and sockets, TCP handshake, Sequencing and flow control, UDP.</td>
      <td><a href="../presentations/originals/lecture-04.pdf">Lecture</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>15</td>
      <td><a href="itn/15-application-layer.md">Application Layer</a><br />DNS, DHCP, HTTP and HTTPS, Email, File transfer.</td>
      <td><a href="../presentations/originals/lecture-03.pdf">Lecture</a></td>
      <td>Lesson self-check</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 5</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>Network application communications</strong></td>
      <td><a href="assessments/itn-applications.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz itn-applications</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>16</td>
      <th scope="rowgroup" rowspan="2">Building and securing networks</th>
      <td><a href="itn/16-network-security-fundamentals.md">Network Security Fundamentals</a><br />Risk and controls, Access hardening, SSH, Segmentation, Updates and verification.</td>
      <td><a href="itn/16-network-security-fundamentals.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>17</td>
      <td><a href="itn/17-build-a-small-network.md">Build a Small Network</a><br />Small-network design, Device and addressing plans, Deployment, Connectivity and troubleshooting.</td>
      <td><a href="itn/17-build-a-small-network.md">Lesson notes</a></td>
      <td><a href="../labs/campus-capstone/README.md">Campus capstone</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 6</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>Building and securing a small network</strong></td>
      <td><a href="assessments/itn-small-network.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz itn-small-network</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>Final</strong></td>
      <th scope="row">Practice assessment</th>
      <td>ITN practice final</td>
      <td><a href="assessments/itn-practice-final.json">Question bank</a></td>
      <td><a href="../docs/packet-tracer-finals.md">Packet Tracer assessments</a></td>
    </tr>
  </tbody>
</table>

## Switching, Routing, and Wireless Essentials

<table>
  <thead>
    <tr><th scope="col">No.</th><th scope="col">Section</th><th scope="col">Topic</th><th scope="col">Readings</th><th scope="col">Due</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <th scope="row">Switching</th>
      <td>Access VLANs, trunk negotiation, native VLANs, and inter-VLAN routing</td>
      <td><a href="extended/01-switching.md#vlans-trunks-and-neighbor-discovery">VLAN and trunk protocols</a></td>
      <td><a href="../labs/vlan-etherchannel/README.md">VLAN and EtherChannel lab</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>2</td>
      <th scope="row">Loop prevention</th>
      <td>STP and RSTP, link aggregation, and basic switch protection</td>
      <td><a href="extended/01-switching.md#loop-prevention-and-link-aggregation">STP, RSTP, and LACP</a></td>
      <td>Verify root bridge and bundled links</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>3</td>
      <th scope="row">Wireless</th>
      <td>Access points, WLAN security, guest VLANs, and client verification</td>
      <td><a href="../docs/srwe-bridge.md">SRWE wireless guide</a></td>
      <td>Build staff and guest WLANs</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>4</td>
      <th scope="row">Address services</th>
      <td>DHCPv4, DHCPv6, SLAAC, and first-hop redundancy</td>
      <td><a href="extended/04-ipv6.md">IPv6 practice</a>, <a href="protocols/catalog/hsrp.md">HSRP</a></td>
      <td>Verify a lease, default route, and failover</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>5</td>
      <th scope="row">Routing</th>
      <td>Static routes, default routes, and floating backups</td>
      <td><a href="extended/02-routing.md">Routing practice</a></td>
      <td><a href="../examples/forwarding/README.md">JavaScript route lookup</a></td>
    </tr>
  </tbody>
</table>

## Enterprise Networking, Security, and Automation

<table>
  <thead>
    <tr><th scope="col">No.</th><th scope="col">Section</th><th scope="col">Topic</th><th scope="col">Readings</th><th scope="col">Due</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <th scope="rowgroup" rowspan="2">OSPF</th>
      <td><a href="ensa/01-single-area-ospfv2-concepts.md">Single-Area OSPFv2 Concepts</a><br />Link-state routing, Areas, Link costs, Neighbor states, DR and BDR.</td>
      <td><a href="../presentations/originals/lecture-08.pdf">Lecture</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>2</td>
      <td><a href="ensa/02-single-area-ospfv2-configuration.md">Single-Area OSPFv2 Configuration</a><br />Router ID, interface and network configuration, passive interfaces, neighbor and route output, troubleshooting.</td>
      <td><a href="../presentations/originals/lecture-08.pdf">Lecture</a></td>
      <td><a href="../labs/ospf-static-default/README.md">OSPF routing lab</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 1</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>OSPF concepts and configuration</strong></td>
      <td><a href="assessments/ensa-ospf.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz ensa-ospf</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>3</td>
      <th scope="rowgroup" rowspan="3">Network security</th>
      <td><a href="ensa/03-network-security-concepts.md">Network Security Concepts</a><br />Threats and risk, Layered controls, Secure management, Monitoring and cryptography.</td>
      <td><a href="ensa/03-network-security-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>4</td>
      <td><a href="ensa/04-acl-concepts.md">ACL Concepts</a><br />First-match evaluation, Standard and extended ACLs, Wildcards, Direction and placement.</td>
      <td><a href="ensa/04-acl-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>5</td>
      <td><a href="ensa/05-acls-for-ipv4-configuration.md">ACLs for IPv4 Configuration</a><br />Named and numbered lists, Interface attachment, Rule order, Counters and authorized testing.</td>
      <td><a href="ensa/05-acls-for-ipv4-configuration.md">Lesson notes</a></td>
      <td><a href="../labs/ipv4-acl/README.md">IPv4 access control lab</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 2</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>Network security</strong></td>
      <td><a href="assessments/ensa-security.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz ensa-security</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>6</td>
      <th scope="rowgroup" rowspan="3">WAN and VPNs</th>
      <td><a href="ensa/06-nat-for-ipv4.md">NAT for IPv4</a><br />Inside and outside roles, Static and dynamic NAT, PAT, Translation verification.</td>
      <td><a href="ensa/06-nat-for-ipv4.md">Lesson notes</a></td>
      <td><a href="../labs/guided/nat-at-the-edge.md">Edge NAT lab</a></td>
    </tr>
    <tr>
      <td>7</td>
      <td><a href="ensa/07-wan-concepts.md">WAN Concepts</a><br />WAN topology, Provider links, Serial and Ethernet options, Resilience trade-offs.</td>
      <td><a href="ensa/07-wan-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>8</td>
      <td><a href="ensa/08-vpn-and-ipsec-concepts.md">VPN and IPsec Concepts</a><br />Tunneling versus encryption, IPsec, IKE, Security associations and verification.</td>
      <td><a href="ensa/08-vpn-and-ipsec-concepts.md">Lesson notes</a></td>
      <td>Sketch an IPsec peer diagram</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 3</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>WAN concepts</strong></td>
      <td><a href="assessments/ensa-wan.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz ensa-wan</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>Midterm</strong></td>
      <th scope="row">Practice exam</th>
      <td><strong>ENSA midterm</strong>, modules 1-8</td>
      <td><a href="assessments/midterms.md#ensa-midterm">Instructions and scoring</a></td>
      <td><code>python3 -m ccna quiz ensa-midterm</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>9</td>
      <th scope="rowgroup" rowspan="4">Operations and troubleshooting</th>
      <td><a href="ensa/09-qos-concepts.md">QoS Concepts</a><br />Classification and marking, Queueing, Scheduling, Shaping and policing.</td>
      <td><a href="ensa/09-qos-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>10</td>
      <td><a href="ensa/10-network-management.md">Network Management</a><br />Time synchronization, Syslog, SNMP, Discovery and operational evidence.</td>
      <td><a href="ensa/10-network-management.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>11</td>
      <td><a href="ensa/11-network-design.md">Network Design</a><br />Hierarchical design, Access and distribution roles, Redundancy and growth.</td>
      <td><a href="../presentations/originals/lecture-10.pdf">Lecture</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>12</td>
      <td><a href="ensa/12-network-troubleshooting.md">Network Troubleshooting</a><br />Baseline, Hypothesis, Layer-by-layer isolation, Return path and verification.</td>
      <td><a href="../presentations/originals/lecture-11.pdf">Lecture</a></td>
      <td>Record baseline and recovery</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 4</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>Optimize, monitor, and troubleshoot networks</strong></td>
      <td><a href="assessments/ensa-operations.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz ensa-operations</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>13</td>
      <th scope="rowgroup" rowspan="2">Emerging technologies</th>
      <td><a href="ensa/13-network-virtualization.md">Network Virtualization</a><br />Virtual machines, Containers, VRFs, Overlays, Virtualized networks.</td>
      <td><a href="ensa/13-network-virtualization.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>14</td>
      <td><a href="ensa/14-network-automation.md">Network Automation</a><br />Structured data, APIs, NETCONF and RESTCONF, Predictive and generative AI, Change validation.</td>
      <td><a href="ensa/14-network-automation.md">Lesson notes</a></td>
      <td><a href="deep-dive/04-automation-change-validation.md">Change validation lab</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>CP 5</strong></td>
      <th scope="row">Checkpoint</th>
      <td><strong>Emerging network technologies</strong></td>
      <td><a href="assessments/ensa-emerging.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz ensa-emerging</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>Final</strong></td>
      <th scope="row">Practice assessment</th>
      <td>ENSA cumulative practice</td>
      <td><a href="assessments/ensa-practice.json">Question bank</a></td>
      <td><code>python3 -m ccna quiz ensa-practice</code></td>
    </tr>
  </tbody>
</table>

## INF 313 companion

These readings follow the order of the [INF 313 practice lectures](../docs/inf313-lecture-guide.md). The original PDFs are hosted here. The ITN, SRWE, ENSA, and supplemental sections remain part of the full CCNA guide.

<table>
  <thead>
    <tr><th scope="col">No.</th><th scope="col">Section</th><th scope="col">Topic</th><th scope="col">Readings</th><th scope="col">Due</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <th scope="rowgroup" rowspan="7">Network fundamentals</th>
      <td><strong>Introduction to Computer Networks</strong></td>
      <td><a href="itn/01-networking-today.md">Networking Today</a>, <a href="itn/03-protocols-and-models.md">Protocols and Models</a><br /><a href="../presentations/originals/lecture-01.pdf">Lecture</a></td>
      <td>Install the simulator, sketch a LAN</td>
    </tr>
    <tr>
      <td>2</td>
      <td><strong>Basic IOS Configuration and CLI</strong></td>
      <td><a href="itn/02-basic-switch-and-end-device-configuration.md">Basic Switch and End Device Configuration</a>, <a href="itn/10-basic-router-configuration.md">Basic Router Configuration</a><br /><a href="../presentations/originals/lecture-02.pdf">Lecture</a></td>
      <td><a href="../labs/switch-access-management/README.md">Practice IOS management</a></td>
    </tr>
    <tr>
      <td>3</td>
      <td><strong>Application Layer Protocols</strong></td>
      <td><a href="itn/15-application-layer.md">Application Layer</a><br /><a href="../presentations/originals/lecture-03.pdf">Lecture</a></td>
      <td>Compare a DNS lookup and an HTTP request</td>
    </tr>
    <tr>
      <td>4</td>
      <td><strong>Transport Layer</strong></td>
      <td><a href="itn/14-transport-layer.md">Transport Layer</a><br /><a href="../presentations/originals/lecture-04.pdf">Lecture</a></td>
      <td>Trace a TCP connection</td>
    </tr>
    <tr>
      <td>5</td>
      <td><strong>Network Layer and IPv4 Subnetting</strong></td>
      <td><a href="itn/08-network-layer.md">Network Layer</a>, <a href="itn/11-ipv4-addressing.md">IPv4 Addressing</a><br /><a href="../presentations/originals/lecture-05.pdf">Lecture</a></td>
      <td>Submit an IPv4 address plan</td>
    </tr>
    <tr>
      <td>6</td>
      <td><strong>IPv6 Subnetting and ICMP</strong></td>
      <td><a href="itn/12-ipv6-addressing.md">IPv6 Addressing</a>, <a href="itn/13-icmp.md">ICMP</a>, <a href="extended/04-ipv6.md">IPv6 practice</a><br /><a href="../presentations/originals/lecture-06.pdf">Lecture</a></td>
      <td><a href="../labs/packet-tracer/lab5-ipv6-icmp.pka">IPv6 and ICMP activity</a></td>
    </tr>
    <tr>
      <td>7</td>
      <td><strong>Routing Concepts and Static Routing</strong></td>
      <td><a href="itn/08-network-layer.md">Network Layer</a>, <a href="extended/02-routing.md">Routing practice</a><br /><a href="../presentations/originals/lecture-07.pdf">Lecture</a></td>
      <td><a href="../labs/packet-tracer/lab12-static-routing.pka">Static routing activity</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>8</td>
      <th scope="row">OSPF</th>
      <td><strong>OSPF Dynamic Routing</strong></td>
      <td><a href="ensa/01-single-area-ospfv2-concepts.md">Single-Area OSPFv2 Concepts</a>, <a href="ensa/02-single-area-ospfv2-configuration.md">Single-Area OSPFv2 Configuration</a><br /><a href="../presentations/originals/lecture-08.pdf">Lecture</a></td>
      <td><a href="../labs/ospf-static-default/README.md">Verify the OSPF adjacency</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td><strong>Midterm</strong></td>
      <th scope="row">Practice exam</th>
      <td><strong>INF 313 review</strong>, lectures 1-8</td>
      <td><a href="assessments/midterms.md#inf-313-midterm">Instructions and scoring</a></td>
      <td><code>python3 -m ccna quiz inf313-midterm</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>9</td>
      <th scope="row">Ethernet</th>
      <td><strong>Ethernet, MAC Addressing and ARP</strong></td>
      <td><a href="itn/07-ethernet-switching.md">Ethernet Switching</a>, <a href="itn/09-address-resolution.md">Address Resolution</a><br /><a href="../presentations/originals/lecture-09.pdf">Lecture</a></td>
      <td>Read a switch address table and an ARP cache</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>10</td>
      <th scope="rowgroup" rowspan="2">Switching</th>
      <td><strong>VLAN and Inter-VLAN Routing</strong></td>
      <td><a href="extended/01-switching.md#worked-lab-routing-across-an-etherchannel-topology">Inter-VLAN routing lab notes</a>, <a href="ensa/11-network-design.md">Network Design</a><br /><a href="../presentations/originals/lecture-10.pdf">Lecture</a></td>
      <td><a href="../labs/packet-tracer/lab8-vlan.pka">VLAN activity</a></td>
    </tr>
    <tr>
      <td>11</td>
      <td><strong>STP and EtherChannel</strong></td>
      <td><a href="extended/01-switching.md">Switching practice</a>, <a href="ensa/12-network-troubleshooting.md">Network Troubleshooting</a><br /><a href="../presentations/originals/lecture-11.pdf">Lecture</a></td>
      <td><a href="../labs/vlan-etherchannel/README.md">Verify the trunk and port-channel</a></td>
    </tr>
  </tbody>
</table>

[Packet Tracer starter activities](../labs/packet-tracer/README.md) | [Campus workshop](../labs/guided/four-segment-campus.md) | [Worked solutions](../docs/worked-solutions.md)

## Supplemental study and reference

| Resource | What to study | What to do with it |
| --- | --- | --- |
| [Advanced study notes](deep-dive/README.md) | Packet size and path MTU, IPv6 discovery, wireless roaming, and change validation | Work through an example and verify the result with command output. |
| [Extended labs](extended/README.md) | Switching, routing resilience, WAN, IPv6, and automation | Build the topology and collect evidence. Frame Relay, DMVPN, EIGRP, and eBGP are supplementary. |
| [SRWE practice guide](../docs/srwe-bridge.md) | Wireless, VLANs, DHCP, and static routing | Practice the skills between the introductory and enterprise tracks. |
| [Protocol reference](protocols/README.md) | The seven OSI layers, a separate protocol catalog, and packet walkthroughs | Look up a protocol and identify the messages or decisions to verify. |
| [Study map](TOPICS.md) | A topic and subtopic index across the course | Find a lesson without following the full syllabus in order. |
| [Glossary](GLOSSARY.md) | Networking abbreviations and their full names | Decode terms used in the lessons and command output. |
| [Cisco 200-301 exam topics](https://learningnetwork.cisco.com/s/ccna-exam-topics) | CCNA v1.1 ends February 2, 2027. CCNA v2.0 starts February 3, 2027. | Check Cisco's objectives for your exam date before booking. |

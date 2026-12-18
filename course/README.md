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
      <td><a href="itn/02-basic-switch-and-end-device-configuration.md">Basic Switch and End Device Configuration</a><br />CLI modes and output filters, IP management, verification, saving, IOS boot, and authorized recovery.</td>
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
      <td><a href="itn/08-network-layer.md">Network Layer</a><br />IP packet and hop, IPv4 and IPv6 headers, default gateway, longest prefix match, administrative distance, and path MTU.</td>
      <td><a href="../presentations/originals/lecture-05.pdf">Lecture</a><br /><a href="../presentations/originals/lecture-07.pdf">Lecture</a><br /><a href="deep-dive/01-mtu-mss-pmtud.md">Path MTU deep dive</a></td>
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
      <td><a href="itn/11-ipv4-addressing.md">IPv4 Addressing</a><br />IPv4 network boundaries, host capacity, broadcast, and worked Variable Length Subnet Masking (VLSM) plans.</td>
      <td><a href="../presentations/originals/lecture-05.pdf">Lecture</a></td>
      <td>Calculate three subnets</td>
    </tr>
    <tr>
      <td>12</td>
      <td><a href="itn/12-ipv6-addressing.md">IPv6 Addressing</a><br />IPv6 compression, global and unique local unicast, link-local, solicited-node multicast, modified EUI-64, /56 and /60 subnetting into /64 LANs, SLAAC, and DHCPv6.</td>
      <td><a href="../presentations/originals/lecture-06.pdf">Lecture</a><br /><a href="deep-dive/02-ipv6-ra-neighbor-discovery.md">IPv6 discovery deep dive</a></td>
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
      <th scope="rowgroup" rowspan="4">Switching fundamentals</th>
      <td><strong>Basic Device Configuration</strong><br />Console, management IP, secure remote access, and saved configuration.</td>
      <td><a href="../docs/srwe-bridge.md#01-basic-device-configuration">Module notes</a></td>
      <td>Verify management access and save a baseline.</td>
    </tr>
    <tr>
      <td>2</td>
      <td><strong>Switching Concepts</strong><br />MAC learning, known and unknown unicast, and forwarding decisions.</td>
      <td><a href="../docs/srwe-bridge.md#02-switching-concepts">Module notes</a></td>
      <td>Compare the MAC table before and after traffic.</td>
    </tr>
    <tr>
      <td>3</td>
      <td><strong>VLANs</strong><br />Access and trunk ports, IEEE 802.1Q, DTP, and VTP.</td>
      <td><a href="../docs/srwe-bridge.md#03-vlans">Module notes</a></td>
      <td>Verify access VLANs and the trunk allowlist.</td>
    </tr>
    <tr>
      <td>4</td>
      <td><strong>Inter-VLAN Routing</strong><br />Legacy routed ports, router-on-a-stick, and Layer 3 switch SVIs.</td>
      <td><a href="../docs/srwe-bridge.md#04-inter-vlan-routing">Module notes</a></td>
      <td>Verify one same-VLAN path and one cross-VLAN path.</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>5</td>
      <th scope="rowgroup" rowspan="2">Redundancy and aggregation</th>
      <td><strong>STP Concepts</strong><br />Root election, roles, Rapid STP, PortFast, and BPDU Guard.</td>
      <td><a href="../docs/srwe-bridge.md#05-stp-concepts">Module notes</a></td>
      <td>Identify the root and a non-forwarding path.</td>
    </tr>
    <tr>
      <td>6</td>
      <td><strong>EtherChannel</strong><br />LACP, PAgP, and compatible member settings.</td>
      <td><a href="../docs/srwe-bridge.md#06-etherchannel">Module notes</a></td>
      <td>Verify both members, then check forwarding after removing one.</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>7</td>
      <th scope="rowgroup" rowspan="3">Address services and gateway resilience</th>
      <td><strong>DHCPv4</strong><br />Lease exchange, pools, and DHCP relay with ip helper-address.</td>
      <td><a href="../docs/srwe-bridge.md#07-dhcpv4">Module notes</a></td>
      <td>Verify a lease from another subnet.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab10-dhcp.pka">Packet Tracer Lab 10 (.pka)</a></td>
    </tr>
    <tr>
      <td>8</td>
      <td><strong>SLAAC and DHCPv6 Concepts</strong><br />Router Advertisements, stateless DHCPv6, and stateful DHCPv6.</td>
      <td><a href="../docs/srwe-bridge.md#08-slaac-and-dhcpv6-concepts">Module notes</a></td>
      <td>Record the source of the address, DNS, and default route.</td>
    </tr>
    <tr>
      <td>9</td>
      <td><strong>FHRP Concepts</strong><br />Virtual gateways, HSRPv1 and v2, priority, and preemption.</td>
      <td><a href="../docs/srwe-bridge.md#09-fhrp-concepts">Module notes</a></td>
      <td>Verify the active gateway before and after failover.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab9-fhrp.pka">Packet Tracer Lab 9 (.pka)</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>10</td>
      <th scope="rowgroup" rowspan="2">LAN security</th>
      <td><strong>LAN Security Concepts</strong><br />Layer 2 trust boundaries, access control, and defensive baselines.</td>
      <td><a href="../docs/srwe-bridge.md#10-lan-security-concepts">Module notes</a></td>
      <td>Match each control to the risk it reduces.</td>
    </tr>
    <tr>
      <td>11</td>
      <td><strong>Switch Security Configuration</strong><br />Port security, sticky MAC, DHCP snooping, DAI, and STP protections.</td>
      <td><a href="../docs/srwe-bridge.md#11-switch-security-configuration">Module notes</a></td>
      <td>Check bindings, trusted uplinks, and port-security state.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab7-port-security.pka">Packet Tracer Lab 7 (.pka)</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>12</td>
      <th scope="rowgroup" rowspan="2">Wireless</th>
      <td><strong>WLAN Concepts</strong><br />Independent and controller-managed APs, CAPWAP, AP modes, and roaming.</td>
      <td><a href="../docs/srwe-bridge.md#12-wlan-concepts">Module notes</a><br /><a href="deep-dive/03-wireless-roaming-and-rf.md">Wireless roaming deep dive</a></td>
      <td>Explain what belongs on the control and data paths.</td>
    </tr>
    <tr>
      <td>13</td>
      <td><strong>WLAN Configuration</strong><br />WLC network mapping, WLAN authentication, and client verification.</td>
      <td><a href="../docs/srwe-bridge.md#13-wlan-configuration">Module notes</a></td>
      <td>Verify association, authentication, and an address lease.</td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>14</td>
      <th scope="rowgroup" rowspan="3">Routing</th>
      <td><strong>Routing Concepts</strong><br />Longest prefix match, route sources, and next-hop selection.</td>
      <td><a href="../docs/srwe-bridge.md#14-routing-concepts">Module notes</a></td>
      <td>Predict which installed route forwards a packet.</td>
    </tr>
    <tr>
      <td>15</td>
      <td><strong>IP Static Routing</strong><br />IPv4 and IPv6 static, default, and floating routes.</td>
      <td><a href="../docs/srwe-bridge.md#15-ip-static-routing">Module notes</a></td>
      <td>Verify primary and backup routes.</td>
    </tr>
    <tr>
      <td>16</td>
      <td><strong>Troubleshoot Static and Default Routes</strong><br />Forward and return paths, next-hop reachability, and diagnosis.</td>
      <td><a href="../docs/srwe-bridge.md#16-troubleshoot-static-and-default-routes">Module notes</a></td>
      <td>Find the first failing hop and confirm the repair.</td>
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
      <td><a href="ensa/02-single-area-ospfv2-configuration.md">Single-Area OSPFv2 Configuration</a><br />Router ID, passive interfaces, Hello and Dead timers, DR and BDR, default-route origination, reference bandwidth, and verification.</td>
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
      <td><a href="ensa/03-network-security-concepts.md">Network Security Concepts</a><br />Social engineering, malware, denial of service, spoofing, secure management, cryptography, and AAA with TACACS+ and RADIUS.</td>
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
      <td><a href="ensa/07-wan-concepts.md">WAN Concepts</a><br />WAN topology, provider links, serial and Ethernet options, resilience, IaaS/PaaS/SaaS, and public/private/hybrid cloud.</td>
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
      <th scope="rowgroup" rowspan="5">Operations and troubleshooting</th>
      <td><a href="ensa/09-qos-concepts.md">QoS Concepts</a><br />Classification and marking, Queueing, Scheduling, Shaping and policing.</td>
      <td><a href="ensa/09-qos-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>10</td>
      <td><a href="ensa/10-network-management.md">Network Management</a><br />NTP roles and stratum, Syslog severities, and SNMPv2c versus SNMPv3.</td>
      <td><a href="ensa/10-network-management.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>10a</td>
      <td><strong>Discovery Protocols</strong><br />CDP and LLDP, device and port identity, and neighbor verification.</td>
      <td><a href="ensa/10-network-management.md#discovery-cdp-and-lldp">Topic notes</a></td>
      <td>Compare discovered ports on the two ends of a link.</td>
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
      <th scope="rowgroup" rowspan="3">Emerging technologies</th>
      <td><a href="ensa/13-network-virtualization.md">Network Virtualization</a><br />Virtual machines, Containers, VRFs, Overlays, Virtualized networks.</td>
      <td><a href="ensa/13-network-virtualization.md">Lesson notes</a></td>
      <td>Lesson self-check</td>
    </tr>
    <tr>
      <td>13a</td>
      <td><strong>SDN and Controller-Based Networking</strong><br />Cisco Catalyst Center, SD-Access, underlay, overlay, network planes, and API direction.</td>
      <td><a href="ensa/13-network-virtualization.md#controller-based-networking-and-sd-access">Topic notes</a></td>
      <td>Map endpoints, the fabric, and controller workflows.</td>
    </tr>
    <tr>
      <td>14</td>
      <td><a href="ensa/14-network-automation.md">Network Automation</a><br />JSON, XML, and YAML, REST methods and status codes, Ansible, Puppet, Chef, NETCONF, RESTCONF, AI, and change validation.</td>
      <td><a href="ensa/14-network-automation.md">Lesson notes</a><br /><a href="deep-dive/04-automation-change-validation.md">Change validation deep dive</a></td>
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
      <td><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab5-ipv6-icmp.pka">Packet Tracer Lab 5 (.pka)</a></td>
    </tr>
    <tr>
      <td>7</td>
      <td><strong>Routing Concepts and Static Routing</strong></td>
      <td><a href="itn/08-network-layer.md">Network Layer</a>, <a href="extended/02-routing.md">Routing practice</a><br /><a href="../presentations/originals/lecture-07.pdf">Lecture</a></td>
      <td><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab12-static-routing.pka">Packet Tracer Lab 12 (.pka)</a></td>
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
      <td><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab8-vlan.pka">Packet Tracer Lab 8 (.pka)</a></td>
    </tr>
    <tr>
      <td>11</td>
      <td><strong>STP and EtherChannel</strong></td>
      <td><a href="extended/01-switching.md">Switching practice</a>, <a href="ensa/12-network-troubleshooting.md">Network Troubleshooting</a><br /><a href="../presentations/originals/lecture-11.pdf">Lecture</a></td>
      <td><a href="../labs/vlan-etherchannel/README.md">Verify the trunk and port-channel</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>11A/B</td>
      <th scope="row">Additional practice</th>
      <td><strong>Packet Tracer Lab 11</strong></td>
      <td>See the instructions inside each activity.</td>
      <td><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab11a.pka">Lab 11A (.pka)</a><br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab11b.pka">Lab 11B (.pka)</a></td>
    </tr>
  </tbody>
</table>

# Curriculum

Read each lesson, open the **Lecture** link where one is available, then complete the task in **Due**. Use **Practice task** for the module assignment. Milestones are relative to your progress, not calendar deadlines.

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
      <td>Lesson self-check<br /><a href="itn/practice/01-networking-today.md">Practice task</a></td>
    </tr>
    <tr>
      <td>2</td>
      <td><a href="itn/02-basic-switch-and-end-device-configuration.md">Basic Switch and End Device Configuration</a><br />CLI modes and output filters, IP management, verification, saving, IOS boot, and authorized recovery.</td>
      <td><a href="../presentations/originals/lecture-02.pdf">Lecture</a></td>
      <td><a href="../labs/switch-access-management/README.md">Switch setup</a><br /><a href="itn/practice/02-basic-switch-and-end-device-configuration.md">Practice task</a></td>
    </tr>
    <tr>
      <td>3</td>
      <td><a href="itn/03-protocols-and-models.md">Protocols and Models</a><br />Rules and protocols, Standards, OSI and TCP/IP, Encapsulation, Data units, Packet walkthrough from DNS to HTTPS.</td>
      <td>Read the linked topic notes.</td>
      <td>Lesson self-check<br /><a href="itn/practice/03-protocols-and-models.md">Practice task</a></td>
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
      <td>Lesson self-check<br /><a href="itn/practice/04-physical-layer.md">Practice task</a></td>
    </tr>
    <tr>
      <td>5</td>
      <td><a href="itn/05-number-systems.md">Number Systems</a><br />Binary, Decimal, Hexadecimal, IPv4 octets, IPv6 notation.</td>
      <td><a href="itn/05-number-systems.md">Lesson notes</a></td>
      <td>Lesson self-check<br /><a href="itn/practice/05-number-systems.md">Practice task</a></td>
    </tr>
    <tr>
      <td>6</td>
      <td><a href="itn/06-data-link-layer.md">Data Link Layer</a><br />Framing and local delivery, MAC addressing, FCS, Media access.</td>
      <td><a href="itn/06-data-link-layer.md">Lesson notes</a></td>
      <td>Lesson self-check<br /><a href="itn/practice/06-data-link-layer.md">Practice task</a></td>
    </tr>
    <tr>
      <td>7</td>
      <td><a href="itn/07-ethernet-switching.md">Ethernet Switching</a><br />Ethernet frames, MAC learning, Unknown unicast, Forwarding choices, Port speed and duplex.</td>
      <td><a href="../presentations/originals/lecture-09.pdf">Lecture</a></td>
      <td>Inspect a MAC address table<br /><a href="itn/practice/07-ethernet-switching.md">Practice task</a></td>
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
      <td><a href="deep-dive/01-mtu-mss-pmtud.md">Path MTU deep dive</a></td>
      <td>Lesson self-check<br /><a href="itn/practice/08-network-layer.md">Practice task</a></td>
    </tr>
    <tr>
      <td>9</td>
      <td><a href="itn/09-address-resolution.md">Address Resolution</a><br />ARP query and reply, Cache, Local versus remote destinations, IPv6 discovery.</td>
      <td>Read the linked topic notes.</td>
      <td>Capture an ARP exchange<br /><a href="itn/practice/09-address-resolution.md">Practice task</a></td>
    </tr>
    <tr>
      <td>10</td>
      <td><a href="itn/10-basic-router-configuration.md">Basic Router Configuration</a><br />Router configuration modes, LAN interfaces, IPv4 and IPv6 configuration, Verification.</td>
      <td>Read the linked topic notes.</td>
      <td><a href="../labs/router-dual-stack/README.md">Dual-stack router</a><br /><a href="itn/practice/10-basic-router-configuration.md">Practice task</a></td>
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
      <td><a href="assessments/itn-midterm.md">Instructions and scoring</a></td>
      <td><code>python3 -m ccna quiz itn-midterm</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>11</td>
      <th scope="rowgroup" rowspan="3">IP addressing</th>
      <td><a href="itn/11-ipv4-addressing.md">IPv4 Addressing</a><br />IPv4 network boundaries, host capacity, broadcast, and worked Variable Length Subnet Masking (VLSM) plans.</td>
      <td><a href="../presentations/originals/lecture-05.pdf">Lecture</a></td>
      <td>Calculate three subnets<br /><a href="itn/practice/11-ipv4-addressing.md">Practice task</a></td>
    </tr>
    <tr>
      <td>12</td>
      <td><a href="itn/12-ipv6-addressing.md">IPv6 Addressing</a><br />IPv6 compression, global and unique local unicast, link-local, solicited-node multicast, modified EUI-64, /56 and /60 subnetting into /64 LANs, SLAAC, and DHCPv6.</td>
      <td><a href="deep-dive/02-ipv6-ra-neighbor-discovery.md">IPv6 discovery deep dive</a><br /><a href="../presentations/originals/lecture-06.pdf">Lecture</a></td>
      <td>Verify IPv6 addresses<br /><a href="itn/practice/12-ipv6-addressing.md">Practice task</a></td>
    </tr>
    <tr>
      <td>13</td>
      <td><a href="itn/13-icmp.md">ICMP</a><br />ICMPv4 and ICMPv6, Echo, Unreachable and Time Exceeded, Ping and traceroute.</td>
      <td>Read the linked topic notes.</td>
      <td>Run ping and traceroute<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab5-ipv6-icmp.pka">Packet Tracer Lab 5 (.pka)</a><br /><a href="itn/practice/13-icmp.md">Practice task</a></td>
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
      <td>Lesson self-check<br /><a href="itn/practice/14-transport-layer.md">Practice task</a></td>
    </tr>
    <tr>
      <td>15</td>
      <td><a href="itn/15-application-layer.md">Application Layer</a><br />DNS, DHCP, HTTP and HTTPS, Email, File transfer.</td>
      <td><a href="../presentations/originals/lecture-03.pdf">Lecture</a></td>
      <td>Lesson self-check<br /><a href="itn/practice/15-application-layer.md">Practice task</a></td>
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
      <td>Lesson self-check<br /><a href="itn/practice/16-network-security-fundamentals.md">Practice task</a></td>
    </tr>
    <tr>
      <td>17</td>
      <td><a href="itn/17-build-a-small-network.md">Build a Small Network</a><br />Small-network design, Device and addressing plans, Deployment, Connectivity and troubleshooting.</td>
      <td><a href="itn/17-build-a-small-network.md">Lesson notes</a></td>
      <td><a href="../labs/campus-capstone/README.md">Campus capstone</a><br /><a href="itn/practice/17-build-a-small-network.md">Practice task</a></td>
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
      <td><a href="../docs/library-link-practice.md">Packet Tracer practice</a></td>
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
      <td>Verify management access and save a baseline.<br /><a href="srwe/practice/01-basic-device-configuration.md">Practice task</a></td>
    </tr>
    <tr>
      <td>2</td>
      <td><strong>Switching Concepts</strong><br />MAC learning, known and unknown unicast, and forwarding decisions.</td>
      <td><a href="../docs/srwe-bridge.md#02-switching-concepts">Module notes</a></td>
      <td>Compare the MAC table before and after traffic.<br /><a href="srwe/practice/02-switching-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>3</td>
      <td><strong>VLANs</strong><br />Access and trunk ports, IEEE 802.1Q, DTP, and VTP.</td>
      <td><a href="../docs/srwe-bridge.md#03-vlans">Module notes</a></td>
      <td>Verify access VLANs and the trunk allowlist.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab8-vlan.pka">Packet Tracer Lab 8 (.pka)</a><br /><a href="srwe/practice/03-vlans.md">Practice task</a></td>
    </tr>
    <tr>
      <td>4</td>
      <td><strong>Inter-VLAN Routing</strong><br />Legacy routed ports, router-on-a-stick, and Layer 3 switch SVIs.</td>
      <td><a href="../docs/srwe-bridge.md#04-inter-vlan-routing">Module notes</a><br /><a href="../presentations/originals/lecture-10.pdf">Lecture</a></td>
      <td>Verify one same-VLAN path and one cross-VLAN path.<br /><a href="../labs/guided/inter-vlan-routing.md">Build the ROAS and SVI topologies</a><br /><a href="srwe/practice/04-inter-vlan-routing.md">Practice task</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>5</td>
      <th scope="rowgroup" rowspan="2">Redundancy and aggregation</th>
      <td><strong>STP Concepts</strong><br />Root election, roles, Rapid STP, PortFast, and BPDU Guard.</td>
      <td><a href="../docs/srwe-bridge.md#05-stp-concepts">Module notes</a></td>
      <td>Identify the root and a non-forwarding path.<br /><a href="srwe/practice/05-stp-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>6</td>
      <td><strong>EtherChannel</strong><br />LACP, PAgP, and compatible member settings.</td>
      <td><a href="../docs/srwe-bridge.md#06-etherchannel">Module notes</a><br /><a href="../presentations/originals/lecture-11.pdf">Lecture</a></td>
      <td>Verify both members, then check forwarding after removing one.<br /><a href="srwe/practice/06-etherchannel.md">Practice task</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>7</td>
      <th scope="rowgroup" rowspan="3">Address services and gateway resilience</th>
      <td><strong>DHCPv4</strong><br />Lease exchange, pools, and DHCP relay with ip helper-address.</td>
      <td><a href="../docs/srwe-bridge.md#07-dhcpv4">Module notes</a></td>
      <td>Verify a lease from another subnet.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab10-dhcp.pka">Packet Tracer Lab 10 (.pka)</a><br /><a href="srwe/practice/07-dhcpv4.md">Practice task</a></td>
    </tr>
    <tr>
      <td>8</td>
      <td><strong>SLAAC and DHCPv6 Concepts</strong><br />Router Advertisements, stateless DHCPv6, and stateful DHCPv6.</td>
      <td><a href="../docs/srwe-bridge.md#08-slaac-and-dhcpv6-concepts">Module notes</a></td>
      <td>Record the source of the address, DNS, and default route.<br /><a href="srwe/practice/08-slaac-and-dhcpv6-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>9</td>
      <td><strong>FHRP Concepts</strong><br />Virtual gateways, HSRPv1 and v2, priority, and preemption.</td>
      <td><a href="../docs/srwe-bridge.md#09-fhrp-concepts">Module notes</a></td>
      <td>Verify the active gateway before and after failover.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab9-fhrp.pka">Packet Tracer Lab 9 (.pka)</a><br /><a href="srwe/practice/09-fhrp-concepts.md">Practice task</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>10</td>
      <th scope="rowgroup" rowspan="2">LAN security</th>
      <td><strong>LAN Security Concepts</strong><br />Layer 2 trust boundaries, access control, and defensive baselines.</td>
      <td><a href="../docs/srwe-bridge.md#10-lan-security-concepts">Module notes</a></td>
      <td>Match each control to the risk it reduces.<br /><a href="srwe/practice/10-lan-security-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>11</td>
      <td><strong>Switch Security Configuration</strong><br />Port security, sticky MAC, DHCP snooping, DAI, and STP protections.</td>
      <td><a href="../docs/srwe-bridge.md#11-switch-security-configuration">Module notes</a></td>
      <td>Check bindings, trusted uplinks, and port-security state.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab7-port-security.pka">Packet Tracer Lab 7 (.pka)</a><br /><a href="srwe/practice/11-switch-security-configuration.md">Practice task</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>12</td>
      <th scope="rowgroup" rowspan="2">Wireless</th>
      <td><strong>WLAN Concepts</strong><br />Independent and controller-managed APs, CAPWAP, AP modes, and roaming.</td>
      <td><a href="../docs/srwe-bridge.md#12-wlan-concepts">Module notes</a><br /><a href="deep-dive/03-wireless-roaming-and-rf.md">Wireless roaming deep dive</a></td>
      <td>Explain what belongs on the control and data paths.<br /><a href="srwe/practice/12-wlan-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>13</td>
      <td><strong>WLAN Configuration</strong><br />WLC network mapping, WLAN authentication, and client verification.</td>
      <td><a href="../docs/srwe-bridge.md#13-wlan-configuration">Module notes</a></td>
      <td>Verify association, authentication, and an address lease.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab11a.pka">Lab 11A (.pka)</a><br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab11b.pka">Lab 11B (.pka)</a><br /><a href="srwe/practice/13-wlan-configuration.md">Practice task</a></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>14</td>
      <th scope="rowgroup" rowspan="3">Routing</th>
      <td><strong>Routing Concepts</strong><br />Longest prefix match, route sources, and next-hop selection.</td>
      <td><a href="../docs/srwe-bridge.md#14-routing-concepts">Module notes</a></td>
      <td>Predict which installed route forwards a packet.<br /><a href="srwe/practice/14-routing-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>15</td>
      <td><strong>IP Static Routing</strong><br />IPv4 and IPv6 static, default, and floating routes.</td>
      <td><a href="../docs/srwe-bridge.md#15-ip-static-routing">Module notes</a><br /><a href="../presentations/originals/lecture-07.pdf">Lecture</a></td>
      <td>Verify primary and backup routes.<br /><a href="https://raw.githubusercontent.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/lab12-static-routing.pka">Packet Tracer Lab 12 (.pka)</a><br /><a href="srwe/practice/15-ip-static-routing.md">Practice task</a></td>
    </tr>
    <tr>
      <td>16</td>
      <td><strong>Troubleshoot Static and Default Routes</strong><br />Forward and return paths, next-hop reachability, and diagnosis.</td>
      <td><a href="../docs/srwe-bridge.md#16-troubleshoot-static-and-default-routes">Module notes</a></td>
      <td>Find the first failing hop and confirm the repair.<br /><a href="srwe/practice/16-troubleshoot-static-and-default-routes.md">Practice task</a></td>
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
      <td>Read the linked topic notes.</td>
      <td>Lesson self-check<br /><a href="ensa/practice/01-single-area-ospfv2-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>2</td>
      <td><a href="ensa/02-single-area-ospfv2-configuration.md">Single-Area OSPFv2 Configuration</a><br />Router ID, passive interfaces, Hello and Dead timers, DR and BDR, default-route origination, reference bandwidth, and verification.</td>
      <td><a href="../presentations/originals/lecture-08.pdf">Lecture</a></td>
      <td><a href="../labs/ospf-static-default/README.md">OSPF routing lab</a><br /><a href="ensa/practice/02-single-area-ospfv2-configuration.md">Practice task</a></td>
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
      <td><strong>Midterm</strong></td>
      <th scope="row">Practice exam</th>
      <td><strong>Cross-book practice midterm</strong>, INF 313 lectures 1-8</td>
      <td><a href="assessments/inf313-midterm.md">Instructions and scoring</a></td>
      <td><code>python3 -m ccna quiz inf313-midterm</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>3</td>
      <th scope="rowgroup" rowspan="3">Network security</th>
      <td><a href="ensa/03-network-security-concepts.md">Network Security Concepts</a><br />Social engineering, malware, denial of service, spoofing, secure management, cryptography, and AAA with TACACS+ and RADIUS.</td>
      <td><a href="ensa/03-network-security-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check<br /><a href="ensa/practice/03-network-security-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>4</td>
      <td><a href="ensa/04-acl-concepts.md">ACL Concepts</a><br />First-match evaluation, Standard and extended ACLs, Wildcards, Direction and placement.</td>
      <td><a href="ensa/04-acl-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check<br /><a href="ensa/practice/04-acl-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>5</td>
      <td><a href="ensa/05-acls-for-ipv4-configuration.md">ACLs for IPv4 Configuration</a><br />Named and numbered lists, Interface attachment, Rule order, Counters and authorized testing.</td>
      <td><a href="ensa/05-acls-for-ipv4-configuration.md">Lesson notes</a></td>
      <td><a href="../labs/ipv4-acl/README.md">IPv4 access control lab</a><br /><a href="ensa/practice/05-acls-for-ipv4-configuration.md">Practice task</a></td>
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
      <td><a href="../labs/guided/nat-at-the-edge.md">Edge NAT lab</a><br /><a href="ensa/practice/06-nat-for-ipv4.md">Practice task</a></td>
    </tr>
    <tr>
      <td>7</td>
      <td><a href="ensa/07-wan-concepts.md">WAN Concepts</a><br />WAN topology, provider links, serial and Ethernet options, resilience, IaaS/PaaS/SaaS, and public/private/hybrid cloud.</td>
      <td><a href="ensa/07-wan-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check<br /><a href="ensa/practice/07-wan-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>8</td>
      <td><a href="ensa/08-vpn-and-ipsec-concepts.md">VPN and IPsec Concepts</a><br />Tunneling versus encryption, IPsec, IKE, Security associations and verification.</td>
      <td><a href="ensa/08-vpn-and-ipsec-concepts.md">Lesson notes</a></td>
      <td>Sketch an IPsec peer diagram<br /><a href="ensa/practice/08-vpn-and-ipsec-concepts.md">Practice task</a></td>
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
      <td><a href="assessments/ensa-midterm.md">Instructions and scoring</a></td>
      <td><code>python3 -m ccna quiz ensa-midterm</code></td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td>9</td>
      <th scope="rowgroup" rowspan="5">Operations and troubleshooting</th>
      <td><a href="ensa/09-qos-concepts.md">QoS Concepts</a><br />Classification and marking, Queueing, Scheduling, Shaping and policing.</td>
      <td><a href="ensa/09-qos-concepts.md">Lesson notes</a></td>
      <td>Lesson self-check<br /><a href="ensa/practice/09-qos-concepts.md">Practice task</a></td>
    </tr>
    <tr>
      <td>10</td>
      <td><a href="ensa/10-network-management.md">Network Management</a><br />NTP roles and stratum, Syslog severities, and SNMPv2c versus SNMPv3.</td>
      <td><a href="ensa/10-network-management.md">Lesson notes</a></td>
      <td>Lesson self-check<br /><a href="ensa/practice/10-network-management.md">Practice task</a></td>
    </tr>
    <tr>
      <td>10a</td>
      <td><strong>Discovery Protocols</strong><br />CDP and LLDP, device and port identity, and neighbor verification.</td>
      <td><a href="ensa/10-network-management.md#discovery-cdp-and-lldp">Topic notes</a></td>
      <td>Compare discovered ports on the two ends of a link.<br /><a href="ensa/practice/15-discovery-cdp-and-lldp.md">Practice task</a></td>
    </tr>
    <tr>
      <td>11</td>
      <td><a href="ensa/11-network-design.md">Network Design</a><br />Hierarchical design, Access and distribution roles, Redundancy and growth.</td>
      <td>Read the linked topic notes.</td>
      <td>Lesson self-check<br /><a href="ensa/practice/11-network-design.md">Practice task</a></td>
    </tr>
    <tr>
      <td>12</td>
      <td><a href="ensa/12-network-troubleshooting.md">Network Troubleshooting</a><br />Baseline, Hypothesis, Layer-by-layer isolation, Return path and verification.</td>
      <td>Read the linked topic notes.</td>
      <td>Record baseline and recovery<br /><a href="ensa/practice/12-network-troubleshooting.md">Practice task</a></td>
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
      <td>Lesson self-check<br /><a href="ensa/practice/13-network-virtualization.md">Practice task</a></td>
    </tr>
    <tr>
      <td>13a</td>
      <td><strong>SDN and Controller-Based Networking</strong><br />Cisco Catalyst Center, SD-Access, underlay, overlay, network planes, and API direction.</td>
      <td><a href="ensa/13-network-virtualization.md#controller-based-networking-and-sd-access">Topic notes</a></td>
      <td>Map endpoints, the fabric, and controller workflows.<br /><a href="ensa/practice/16-controller-based-networking-and-sd-access.md">Practice task</a></td>
    </tr>
    <tr>
      <td>14</td>
      <td><a href="ensa/14-network-automation.md">Network Automation</a><br />JSON, XML, and YAML, REST methods and status codes, Ansible, Puppet, Chef, NETCONF, RESTCONF, AI, and change validation.</td>
      <td><a href="ensa/14-network-automation.md">Lesson notes</a><br /><a href="deep-dive/04-automation-change-validation.md">Change validation deep dive</a></td>
      <td><a href="deep-dive/04-automation-change-validation.md">Change validation lab</a><br /><a href="ensa/practice/14-network-automation.md">Practice task</a></td>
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

## Final practical tasks

Open an assignment to see its requirements and scoring.

| Assignment | Environment | Open |
| --- | --- | --- |
| Hogwarts | Cisco Packet Tracer | [Final task](assessments/hogwarts-final.md) |
| Campus Access | Cisco Packet Tracer | [Final task](../docs/campus-access-final.md) |
| Campus Capstone | Cisco IOS configuration checker | [Final task](../labs/campus-capstone/README.md) |

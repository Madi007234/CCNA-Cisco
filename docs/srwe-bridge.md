# SRWE: from switching to Wi-Fi and backup routing

Switching, Routing, and Wireless Essentials (SRWE) builds on the ITN lessons. Work through the modules in order, or use the diagnostic prompts to practice explaining an observed fault. These are original exercises, not Cisco quiz questions. The [CCNA exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf) describe the certification objectives separately.

Use an isolated Packet Tracer project or equipment you are authorized to configure. Take a baseline, change one variable, then restore and retest. Commands are IOS or IOS XE examples unless a different platform is named. Device models and releases differ. Record unavailable commands or results as **not verified**, not as a pass.

## 01. Basic Device Configuration

A switch can forward frames without an IP address. Its management SVI gives operators an IP endpoint. On a Layer 2 switch, an `ip default-gateway` gives that endpoint a return path to administrators outside its subnet. This is distinct from the gateways used by PCs.

Use VLAN 99 for management in this lab. Connect a trusted management PC on Fa0/1 with 10.10.99.10/24. Set SW1 to 10.10.99.2/24. The configured gateway below is useful only if a router actually owns 10.10.99.1.

```text
enable
configure terminal
hostname SW1
vlan 99
 name MANAGEMENT
exit
interface fastEthernet 0/1
 description Lab management PC
 switchport mode access
 switchport access vlan 99
 no shutdown
exit
interface vlan 99
 ip address 10.10.99.2 255.255.255.0
 no shutdown
exit
ip default-gateway 10.10.99.1
end
show vlan brief
show ip interface brief
copy running-config startup-config
```

An enabled SVI can still be down if its VLAN has no active forwarding ports. Check its VLAN and a live port before changing the address. Prefer SSH over Telnet for remote administration. On supported images, SSH requires a management address, keys, a local or centrally managed identity, and an SSH-only VTY policy. Use private lab credentials, never publish them with a config export. Confirm the saved configuration with `show startup-config`.

## 02. Switching Concepts

Switches learn from the source MAC of incoming frames. They forward a known unicast through the matching port in the same VLAN. A broadcast and an unknown unicast are flooded within that VLAN, except back through the arrival port. Flooding does not rewrite the unicast destination into a broadcast MAC. If the destination is reachable through the arrival port, the switch filters the frame rather than sending it back.

Connect two PCs in the same VLAN. Run `show mac address-table dynamic`, send a ping, and repeat. Record the VLAN and port for each PC. Move one PC to another access port in the same VLAN and let it send traffic. The learned port should change. An empty table before traffic is not a fault.

Full-duplex point-to-point links support sending and receiving together. A bad physical link, incorrect media, or a speed and duplex mismatch can mimic a forwarding fault. Compare `show interfaces status`, `show interfaces`, and the MAC table before drawing a conclusion. Error counters on real equipment matter more when they rise during the failing test than when they show a historical total.

## 03. VLANs

An access port normally carries one endpoint VLAN. A trunk can carry several VLANs over one physical link. On a typical 802.1Q trunk, frames for the native VLAN are untagged unless native VLAN tagging is enabled. The two ends must agree. Use matching idle VLAN 999 as the native VLAN in this example, do not put management or user endpoints in it, and carry only the VLANs needed for the topology.

On supported Cisco switches, Dynamic Trunking Protocol (DTP) can negotiate a trunk. Dynamic desirable actively negotiates, dynamic auto waits. Desirable plus auto can form a trunk, while auto plus auto does not initiate one. Prefer explicit access and trunk roles. On supported models, `switchport nonegotiate` turns off DTP on a statically configured trunk. It does not set the link mode on the peer.

```text
configure terminal
vlan 10
 name STAFF
exit
vlan 20
 name GUEST
exit
vlan 99
 name MANAGEMENT
exit
vlan 999
 name UNUSED_NATIVE
exit
interface gigabitEthernet 0/1
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,99
end
show interfaces trunk
show vlan brief
```

Run those checks on both ends. Make sure VLAN 20 appears in the **allowed**, **active**, and **forwarding** categories where expected. An allowlist does not create the VLAN or provide Layer 3 routing.

VTP can distribute VLAN information among participating Cisco switches using a compatible domain, version, and mode. Server mode can participate in distributing changes, client mode generally learns VLAN information, and transparent mode supports local VLAN configuration rather than synchronizing its local database. Forwarding behavior in transparent mode and availability of off mode depend on the release. VTP is not needed for a trunk. Use manually created VLANs and transparent or off mode where appropriate to keep this lab deterministic. Before introducing a switch to a real VTP domain, review its configuration, version, and revision through the normal change procedure. Use `show vtp status` for observation, not as a reason to experiment on a shared domain.

## 04. Inter-VLAN Routing

For device-by-device builds, use the [ROAS and multilayer SVI topologies](../labs/guided/inter-vlan-routing.md).

Hosts in different VLANs need a Layer 3 path even if they connect to the same switch. Keep VLAN 10 on 10.10.10.0/24 and VLAN 20 on 10.10.20.0/24, with gateway .1 in each subnet. Try each method in a separate copy of the lab to avoid duplicate gateway IPs.

| Method | Link between the switch and routing device | Required configuration | Useful limitation |
| --- | --- | --- | --- |
| Legacy router per physical interface | One access link per VLAN | Match each access VLAN to a router port with its gateway IP | Consumes one router port and cable per VLAN |
| Router-on-a-stick | One 802.1Q trunk | Use a subinterface with a VLAN tag and gateway IP for each VLAN | VLANs share the bandwidth and availability of the trunk |
| Multilayer switch SVIs | Internal Layer 3 switching, with access ports or trunks where needed | Create both VLANs and SVIs, then enable IP routing on the multilayer switch | Requires a device and feature set that actually support routing |

**Physical interfaces.** Put SW1's port toward R1 G0/0 in access VLAN 10 and the port toward R1 G0/1 in access VLAN 20. Apply this to R1:

```text
interface gigabitEthernet 0/0
 ip address 10.10.10.1 255.255.255.0
 no shutdown
exit
interface gigabitEthernet 0/1
 ip address 10.10.20.1 255.255.255.0
 no shutdown
```

**Router-on-a-stick.** Replace the access connections with one static trunk allowing VLANs 10 and 20. The physical router interface is up and has no IP address in this design. Configure the logical interfaces:

```text
interface gigabitEthernet 0/0
 no ip address
 no shutdown
exit
interface gigabitEthernet 0/0.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
exit
interface gigabitEthernet 0/0.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
```

**Multilayer switch.** Create VLANs 10 and 20 and keep at least one forwarding member in each. On a multilayer model with IPv4 routing support, enable routing and set the gateway addresses on the SVIs:

```text
ip routing
interface vlan 10
 ip address 10.10.10.1 255.255.255.0
 no shutdown
exit
interface vlan 20
 ip address 10.10.20.1 255.255.255.0
 no shutdown
```

Set the PC gateways, ping the local gateway first, and then ping the other-VLAN PC. Look for connected routes with `show ip route`. If router subinterfaces are up but one VLAN fails, check whether the trunk permits that VLAN. If an SVI is down, inspect active VLAN members before changing the subnet mask. For a larger combined example, use the [trunks, routing, and EtherChannel deep dive](../course/extended/01-switching.md#worked-lab-routing-across-an-etherchannel-topology). [Cisco: Inter-VLAN routing with an external router](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/14976-50.html)

## 05. STP Concepts

Spanning Tree Protocol prevents Layer 2 loops while allowing redundant links in the topology. Switches compare Bridge IDs to elect a root for the spanning-tree instance. Each non-root switch selects the best path toward the root as its root port. A designated port forwards for its segment. A redundant alternative can remain discarding or blocking until it is needed.

Build an isolated three-switch triangle and carry VLAN 10 end to end. On SW1, use `spanning-tree vlan 10 root primary` on an image that supports the command. On every switch, inspect `show spanning-tree vlan 10`. Identify the root, the root ports on the other switches, and the non-forwarding port. Disconnect one forwarding inter-switch link. Record the new path and confirm connectivity after convergence. Restore the link and compare the result with your baseline.

PortFast is for intended endpoint-facing links, not arbitrary switch-to-switch links. BPDU Guard can protect an edge port that receives a BPDU. Root Guard and Loop Guard address different failure modes. Choose protection according to port role and verify which commands your image actually supports. Module 11 shows an edge example. Changing spanning tree to make every redundant path forward is not a troubleshooting fix.

## 06. EtherChannel

An EtherChannel bundles compatible physical links into one logical port-channel. STP sees the logical bundle, and the implementation usually hashes conversations to member links. One bulk transfer does not necessarily run at the sum of all member speeds.

| Mechanism | Initiator | Responding mode | Pair that does not initiate |
| --- | --- | --- | --- |
| LACP | `active` | `passive` or `active` | `passive` and `passive` |
| [PAgP](../course/protocols/catalog/pagp.md), if supported on both platforms | `desirable` | `auto` or `desirable` | `auto` and `auto` |
| Static | `on`, no negotiation | Matching `on` | Do not mix static and negotiation modes |

LACP ports cannot form a bundle with PAgP ports. Agree on interface speed, duplex, access or trunk role, VLAN parameters, and intended peers. The channel group number is locally significant, although this lab uses 1 on both switches for clarity.

Use the existing [VLAN trunks and LACP EtherChannel lab](../labs/vlan-etherchannel/README.md). Its two switches use Fa0/23 and Fa0/24. This example applies to both ends after both trunks have matching parameters:

```text
interface range fastEthernet 0/23 - 24
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 channel-group 1 mode active
 no shutdown
exit
interface port-channel 1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
```

Use `show etherchannel summary` to confirm the bundle is in use and both members are attached. Use `show interfaces trunk` to confirm VLAN carriage. A physical port that shows up does not prove it joined the bundle. Disconnect one link during a lab ping, confirm that the other forwards after convergence, and then reconnect. If one port is suspended or standalone, compare protocol and trunk settings, rather than forcing the bundle with `on`. [Cisco Catalyst 2960 EtherChannel guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960/software/release/15-2_2_e/configuration/guide/b_1522e_2960_2960c_2960s_2960sf_2960p_cg/m_1522e_layer2_etherchanl_2960_2960s_cg.html)

## 07. DHCPv4

A DHCPv4 client typically uses Discover, Offer, Request, and Acknowledgment to obtain a lease. If the server is not on the client subnet, the router does not simply forward the original broadcast as normal IP traffic. A DHCP relay on the client-facing gateway receives the request and forwards it to the server. The relay address in `giaddr` helps the server select the client's subnet pool.

Set up a client LAN 172.16.30.0/24 on R1 G0/0. Put the DHCP server at 172.16.40.10/24 on a separate LAN with gateway 172.16.40.1 on R1 G0/1. On the server, create a client pool for 172.16.30.0/24 with default router 172.16.30.1. Exclude statically assigned addresses when choosing the pool range. If you supply DNS settings, use a real DNS service within this isolated exercise.

```text
interface gigabitEthernet 0/0
 ip address 172.16.30.1 255.255.255.0
 ip helper-address 172.16.40.10
 no shutdown
exit
interface gigabitEthernet 0/1
 ip address 172.16.40.1 255.255.255.0
 no shutdown
```

Use DHCP on the PC. Check its address, mask, gateway, and DNS setting with `ipconfig /all` if supported. In Simulation Mode, compare the client broadcast with the relayed request if shown. If there is no lease, check whether the helper is on the client interface, whether the server pool matches the relay subnet, and whether the server has a route back. IOS `ip helper-address` can relay other UDP broadcasts depending on policy and platform. Follow the approved relay policy outside this lab. Do not expect `show ip dhcp binding` on the relay to list leases issued by an external server.

## 08. SLAAC and DHCPv6 Concepts

IPv6 Router Advertisements (RAs) carry the router lifetime and can advertise prefixes. A suitable prefix with the Autonomous flag lets a host form its own address with SLAAC. Stateless DHCPv6 supplies supplemental settings such as DNS rather than assigning the host address. Stateful DHCPv6 can assign addresses. In all three cases, a host normally learns an IPv6 default router through RA, not DHCPv6.

Extend the client LAN from Module 07 with `2001:db8:30::/64`. On the router, enable IPv6 routing and configure the client-facing interface:

```text
ipv6 unicast-routing
interface gigabitEthernet 0/0
 ipv6 address 2001:db8:30::1/64
 no shutdown
```

Start with IPv6 Auto Config on the PC. Confirm a global address inside the /64 and an RA-learned default router. If supported, try SLAAC plus stateless DHCPv6 by adding the supplemental service and the Other Configuration flag. A lab with stateful DHCPv6 can compare the Managed flag and a server-assigned address. RA flags guide client behavior, which varies by implementation. A Managed flag does not by itself disable SLAAC when the Autonomous flag is still set.

Use `show ipv6 interface gigabitEthernet 0/0` and the PC's address and route information. Test IPv4, IPv6, and DNS separately. If the simulator cannot show DHCPv6 options or RA flags, demonstrate SLAAC and mark those fields not verified. The [IPv6 RA and Neighbor Discovery deep dive](../course/deep-dive/02-ipv6-ra-neighbor-discovery.md) traces router discovery and neighbor resolution separately.

## 09. FHRP Concepts

A first-hop redundancy protocol provides a stable default gateway to LAN hosts even if the device forwarding for it changes. HSRP is Cisco's implementation with active and standby states. VRRP is a standards-based alternative. A redundant gateway does not automatically protect all upstream paths. An active router can still be reachable on the LAN while its upstream route fails.

| IPv4 HSRP property | Version 1 | Version 2 |
| --- | --- | --- |
| Group range | 0-255 | 0-4095 |
| Hello multicast | 224.0.0.2 | 224.0.0.102 |
| Virtual MAC range | 0000.0c07.ac00 to 0000.0c07.acff | 0000.0c9f.f000 to 0000.0c9f.ffff |

Do not mix versions within a group. Connect R1 and R2 to the same isolated client VLAN. Use R1 10.10.10.2/24, R2 10.10.10.3/24, and virtual gateway 10.10.10.1. On R1's client interface:

```text
standby version 2
standby 10 ip 10.10.10.1
standby 10 priority 110
standby 10 preempt
```

On R2's matching interface, configure version 2, group 10, the same virtual IP, and priority 100. The clients use the virtual IP, never the two distinct physical router addresses as substitute gateways during the test. If only version 1 is supported, use it on both routers and record which version was tested.

Use `show standby brief` on both routers. Confirm active and standby before changing anything. Establish a test destination reachable through either router, including working return routes, or limit the test to gateway availability if there is no such destination. Shut R1's **lab LAN interface**, wait for failover, and repeat the test without changing the client gateway. Restore R1 and verify the intended preempt behavior. Tracking upstream health is a separate controlled test, not proven by a local link shutdown. [Cisco HSRP FAQ](https://www.cisco.com/c/en/us/support/docs/ip/hot-standby-router-protocol-hsrp/9281-3.html)

## 10. LAN Security Concepts

Start with port roles and trust boundaries. User PCs, guests, and untrusted endpoints should not manage switches or behave as infrastructure. Restrict management access and explicitly document which uplink leads to approved DHCP infrastructure. Disable unused ports, configure expected access VLANs, and expose only required VLANs on trunks.

Four controls protect different things. Port security limits which source MAC addresses an edge port accepts, but does not authenticate a person. DHCP snooping distinguishes trusted DHCP directions and can build bindings from permitted leases. Dynamic ARP Inspection (DAI) checks ARP against trusted information such as those bindings. BPDU Guard helps maintain a deliberate STP edge role. These mechanisms complement segmentation, authentication, and operational change review. Do not switch them on everywhere without first mapping the topology.

Draw a switch with a client port, a DHCP-server-facing uplink, and a management station. Mark the role of each. Write one positive test for allowed behavior and one containment expectation, such as a client port not being trusted to deliver server-side DHCP messages. Keep the exercise observational or confine any configuration changes to the isolated lab.

## 11. Switch Security Configuration

Stage controls in a small test VLAN. This example assumes Fa0/1 serves a single DHCPv4 client in VLAN 10 and Gi0/1 is the approved infrastructure uplink on this switch. Trust is a property of what should arrive on an interface, not a blanket statement about all trunks. A different topology may require a different trust boundary. The syntax below varies by device and simulator image.

```text
configure terminal
ip dhcp snooping
ip dhcp snooping vlan 10
interface gigabitEthernet 0/1
 ip dhcp snooping trust
exit
interface fastEthernet 0/1
 switchport mode access
 switchport access vlan 10
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
end
show port-security interface fastEthernet 0/1
show ip dhcp snooping
show ip dhcp snooping binding
```

Let the approved client renew its lease and verify that the binding lists the expected address, MAC, interface, and VLAN where supported. Check whether the DHCP server accepts relay or Option 82 behavior in your design before enabling a new snooping policy. If a legitimate lease fails, inspect the trust direction and server policy rather than blindly trusting every edge port.

Then consider DAI. Verify that the DHCP client has a usable binding. Define how static-address hosts are validated before applying an inspection policy to their VLAN. If the documented topology requires accepting ARP from the approved upstream on this interface, mark it as a distinct DAI trust step. DHCP snooping and ARP inspection trust are separate.

```text
configure terminal
ip arp inspection vlan 10
interface gigabitEthernet 0/1
 ip arp inspection trust
end
show ip arp inspection vlan 10
show ip arp inspection statistics
```

Test that the legitimate client can renew, resolve its gateway, and reach a lab service. If a static host stops resolving neighbors, check its approved static mapping or ARP ACL rather than disabling inspection globally. For a PortFast edge with BPDU Guard, check interface status and logs before recovering a disabled port. Verify that the connected device is really an endpoint. If these features are unsupported in Packet Tracer, label the command path and expected evidence without claiming enforcement was verified.

## 12. WLAN Concepts

[View a real device photo: Cisco Aironet wireless access point](hardware-gallery.md). The Aironet 1131AG is an example of an access point, not a recommendation for a current deployment. [Photo credits and license](hardware-gallery.md).

An SSID is the network name a client selects. An AP provides the radio connection. An autonomous AP is configured individually. In a controller-based architecture, a WLC manages AP and WLAN settings centrally, while the AP provides radio access. [CAPWAP](../course/protocols/catalog/capwap.md) supports AP-controller communication. The presence of a WLC alone does not identify the forwarding path.

```mermaid
flowchart LR
    Client["Wireless client"] --> Radio["AP radio and SSID"]
    Radio --> Policy["Authentication policy"]
    Policy --> VLAN["Assigned VLAN"]
    VLAN --> Gateway["IP addressing and gateway"]
    Gateway --> Service["Permitted network service"]
```

| AP deployment or mode | What to check |
| --- | --- |
| Autonomous AP | Local configuration, authentication settings, and uplink VLANs |
| Controller-based Local mode | AP join, advertised WLAN, policy, and controller-side user traffic when centrally switched |
| FlexConnect, where supported | Site and Flex profiles plus whether each WLAN is centrally or locally switched |
| Monitor mode, where supported | Radio observation role rather than a normal WLAN providing client access |

CAPWAP control reaches the controller even when a WLAN is locally switched at a FlexConnect site. For a centrally switched WLAN, client traffic is commonly carried toward the controller. For a locally switched WLAN, the AP's local switch connection and VLAN availability matter. Do not assume every AP model offers every mode. [Cisco: Catalyst 9800 configuration model](https://www.cisco.com/c/en/us/support/docs/wireless/catalyst-9800-series-wireless-controllers/213911-understand-catalyst-9800-wireless-contro.html)

WPA2-Personal uses a shared key in the typical small lab. WPA3-Personal uses SAE and requires compatible AP and client configurations. Enterprise modes commonly use 802.1X, EAP, and RADIUS with individual authentication. A guest captive portal and Wi-Fi authentication serve different purposes. None of those choices replaces correct VLAN mapping and policy. A successful association alone does not prove that the client joined the intended network.

## 13. WLAN Configuration

**Packet Tracer lab.** Build Staff VLAN 10 at 10.10.10.0/24, Guest VLAN 20 at 10.10.20.0/24, and Management VLAN 99 at 10.10.99.0/24. Use two clients, a switch, a router, and a test server. If available, use the simulated controller with a supported lightweight AP. If the selected model lacks those workflows, use two supported APs with one SSID each and map their wired ports to the intended access VLAN. Do not assume a Packet Tracer controller implements Catalyst 9800 menus or WPA3.

1. Bring up the management path first. Verify the WLC can be reached and that a controller-managed AP joins before troubleshooting an SSID.
2. For a controller model with a WLAN-to-interface mapping, define the Staff and Guest interfaces or policies and associate each WLAN with the correct VLAN. Enable the WLANs. Where the deployment needs a trunk, use a static trunk and match the native VLAN on both ends. Do not use Management VLAN 99 as the native VLAN or as the guest segment.
3. Choose a security mode supported by your simulator and clients, such as WPA2-Personal with distinct lab keys. Compare the design with 802.1X, but do not report an Enterprise or WPA3 result if you did not run that mode.
4. Complete DHCP and gateway configuration. Configure guest access to a separate test resource, while limiting guest access to the internal Staff server and management network. Define the intended result for each test rather than relying on a generic ping.

**Catalyst 9800 reference workflow, not a Packet Tracer click guide.** On a real IOS XE Catalyst 9800 deployment, create a WLAN Profile for the SSID and security, create a Policy Profile for VLAN and forwarding behavior, map the two in a Policy Tag, and apply the appropriate tags to the AP. Review Site Tags and Flex Profiles separately in a FlexConnect deployment. Older AireOS interfaces use a different configuration model with WLANs and interface mappings. A tag change can cause the AP to rejoin, so schedule real changes appropriately. [Cisco: Configuring Catalyst 9800 profiles](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/config-guide/newconfigmodel/b_catalyst-9800-configuration-model/m_configuring-profiles.html), [Cisco: FlexConnect example](https://www.cisco.com/c/en/us/support/docs/wireless/catalyst-9800-series-wireless-controllers/213921-flexconnect-configuration-with-central-a.html)

**Verify.** Staff gets a 10.10.10.x address and Guest a 10.10.20.x address. Staff can open the internal resource. Guest can open the allowed test resource but cannot open the internal one. Confirm the client mapping on the controller if supported. On the switch, use `show vlan brief` and `show interfaces trunk`. If association succeeds but DHCP fails, inspect the mapped VLAN, forwarding mode, and DHCP path before changing the Wi-Fi password.

## 14. Routing Concepts

A host decides whether its destination is on-link. For a remote destination, it addresses the local frame to its gateway while retaining the final destination in the IP header. A router selects the longest matching destination prefix in its routing table. Administrative distance helps choose among route sources for the same prefix, not between different-length matches during packet forwarding.

Consider three installed routes: 192.0.2.0/24 toward R2, 192.0.2.64/26 toward R3, and 0.0.0.0/0 toward R4. A packet for 192.0.2.95 matches the /26 and travels toward R3. A packet for 192.0.2.130 matches the /24 and travels toward R2. An otherwise unmatched destination can use the default route if installed. The route's outgoing interface and next hop determine which local neighbor needs resolution.

Use `show ip route` and `show ipv6 route` in an isolated lab. Identify which entries are directly connected and which are static. Compare a destination-by-destination traceroute with the selected route. Remember that a return route, a responding endpoint, and policy still matter. A route table entry is not by itself proof of application reachability.

For a supplementary comparison, [EIGRP](../course/protocols/catalog/eigrp.md) exchanges routes within a routing domain. External [BGP](../course/protocols/catalog/bgp.md), or eBGP, exchanges reachability and policy between autonomous systems. This module focuses on interpreting route sources and forwarding decisions, not configuring either protocol.

## 15. IP Static Routing

A static route specifies a destination prefix and an exit interface, a next hop, or both, depending on topology. IPv4 default uses `0.0.0.0 0.0.0.0`, and IPv6 default uses `::/0`. A host route uses /32 for IPv4 or /128 for IPv6. An IPv6 link-local next hop requires the outgoing interface because the address is scoped to that link.

Use a distinct practice topology. R1 connects to R2 over a primary link and R3 over backup. R2 and R3 both lead to R4. Put 192.0.2.0/24 and 2001:db8:40::/64 behind R4. Set R1's R2-side link to 10.1.12.1/30 and 2001:db8:12::1/64, with R2 at .2 and ::2. Set the R3-side link to 10.1.13.1/30 and 2001:db8:13::1/64, with R3 at .2 and ::2. Configure the intermediate and return routes before measuring failover.

```text
ip route 192.0.2.0 255.255.255.0 10.1.12.2
ip route 192.0.2.0 255.255.255.0 10.1.13.2 20
ipv6 unicast-routing
ipv6 route 2001:db8:40::/64 2001:db8:12::2
ipv6 route 2001:db8:40::/64 2001:db8:13::2 20
```

Both pairs describe the same destination prefixes. The higher distance makes each R3 route a floating backup. With the primary present, confirm the R2 next hop with `show ip route static` and `show ipv6 route static`. Shut R1's primary interface in the isolated lab, then confirm that R3 is selected for each family and test end-to-end reachability. Restore the primary and confirm the original path returns. If an upstream failure leaves the primary next hop reachable, an untracked static route may remain installed. This test shows path redundancy, not gateway redundancy.

## 16. Troubleshoot Static and Default Routes

Start with one failed destination and one known working destination in each address family. Check the source route and gateway, then the first router's interface, route, next hop, and outgoing link. Repeat from the far network toward the original source. Check application behavior only after the network path is understood.

| Observation | Next check |
| --- | --- |
| No route installed | Check the destination prefix, mask, configured route, outgoing interface, and next-hop reachability |
| Correct IPv4 prefix but unexpected exit | Look for a more specific installed route and verify the actual destination |
| IPv6 link-local next hop but route is unusable | Confirm the specified outgoing interface and neighbor entry |
| Backup does not take over | Check whether the primary route really left the table, then test the backup next hop |
| Forward path works but there is no response | Verify the return route, gateway, and any relevant service policy |
| Ping by IP passes but name fails | Check the DNS service and client resolver separately |

For the Module 15 topology, remove one **backup return route** in your isolated copy. Verify the baseline with the primary path up. Run the primary failure test again. If R1 correctly installs its backup but the test traffic still fails, collect output from both sides and locate the missing return route. Restore that route, repeat the test through the backup, and then restore the primary. Write down the exact evidence that distinguishes a missing return route from a missing forward route. Use `show ip route static`, `show ipv6 route static`, ping, and traceroute as supported. An expected result on paper does not count as a measured result.

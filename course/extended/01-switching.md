# 01. VLANs, trunks, Rapid PVST+ and LACP

## How it works

```mermaid
flowchart LR
  A["PC-A in VLAN 10"] --> B["S1 access port"]
  B --> C["Po1 trunk"]
  C --> D["S2 access port"]
  D --> E["PC-B in VLAN 10"]
```

An access port accepts a host frame and associates it with its configured VLAN. The switch learns the source MAC in that VLAN. VLAN 10 crosses the trunk as tagged traffic in this lab because VLAN 99 is native. The receiving switch forwards the frame inside VLAN 10 and sends it out its access port without a trunk tag. A host in VLAN 20 needs a Layer 3 gateway to reach a host in VLAN 10.

LACP checks which physical links can form Po1. Once they are bundled, STP treats Po1 as one logical port. Traffic is distributed according to a hash, so a single flow need not use both physical members. After you remove one member, confirm that Po1 stays up and that the other member still carries traffic. When you add the separate Fa0/3 trunk, STP can keep a second path available without forwarding user traffic over both paths in the same VLAN.

DHCP snooping uses the port's assigned trust role. The client can request a lease from its access port, and valid server replies arrive on the trusted port. A binding entry, when supported, is better evidence than a ping alone because it ties the learned lease to a VLAN and interface. For 802.1X, verify the authorization state of a legitimate client separately from DHCP address assignment.

## VLANs, trunks, and neighbor discovery

- [IEEE 802.1Q](../protocols/catalog/dot1q.md) - Tags frames so a trunk can carry multiple VLANs.
- [**DTP** (Dynamic Trunking Protocol)](../protocols/catalog/dtp.md) - Negotiates trunking on supported Cisco ports. It does not tag frames.
- [**VTP** (VLAN Trunking Protocol)](../protocols/catalog/vtp.md) - Distributes VLAN database information in compatible Cisco domains. It does not negotiate trunks.
- [**CDP** (Cisco Discovery Protocol)](../protocols/catalog/cdp.md) - Identifies directly connected Cisco neighbors for cabling and uplink checks. It does not establish a trunk.
- [**LLDP** (Link Layer Discovery Protocol)](../protocols/catalog/lldp.md) - Provides standards-based neighbor discovery for the same operational checks across vendors.

Use `show interfaces trunk` to verify tagging and the allowed VLAN list. Use `show cdp neighbors` or `show lldp neighbors` to confirm which device and port are on the other end. A reported neighbor is not evidence that the link carries the intended VLANs.

## Loop prevention and link aggregation

- [**STP** (Spanning Tree Protocol)](../protocols/catalog/stp.md) - Prevents Layer 2 loops by selecting a loop-free forwarding topology.
- [**RSTP** (Rapid Spanning Tree Protocol)](../protocols/catalog/rstp.md) - Converges faster than classic spanning tree under supported conditions.
- [**LACP** (Link Aggregation Control Protocol)](../protocols/catalog/lacp.md) - Negotiates a bundle of compatible links. STP still evaluates the resulting logical link.

## Topology

- Connect S1 and S2 using Fa0/1 and Fa0/2. These two links form Port-channel 1.
- PC-A is on S1 Fa0/10 and PC-B is on S2 Fa0/10. Put both in VLAN 10 with addresses 10.20.10.10/24 and 10.20.10.11/24.
- VLAN 20 is for a second group. VLAN 99 is the native VLAN. The first ping does not require a router.
- Add a separate link on Fa0/3 only after confirming that Port-channel 1 works. This extra trunk gives STP a redundant path to evaluate.

## Base configuration

On both switches:

~~~text
vlan 10
 name STUDENTS
vlan 20
 name STAFF
vlan 99
 name NATIVE
spanning-tree mode rapid-pvst
interface fa0/10
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 spanning-tree bpduguard enable
interface range fa0/1 - 2
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,99
 channel-group 1 mode active
 no shutdown
interface port-channel 1
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,99
~~~

On S1, select the primary root for all three VLANs:

~~~text
spanning-tree vlan 10,20,99 root primary
~~~

On S2, select the secondary root:

~~~text
spanning-tree vlan 10,20,99 root secondary
~~~

If the simulator does not accept the comma-separated VLAN list, configure one VLAN per command. Match member speed, duplex, trunk mode, native VLAN and allowed VLANs across the bundle. Active/active and active/passive can negotiate LACP. Passive/passive does not initiate it.

## Verify LACP and STP

1. Run show vlan brief, show interfaces trunk and show etherchannel summary on each switch. Both physical links should be bundled under Po1. On common Cisco output, P next to a member means it is bundled.
2. Ping PC-B from PC-A. Shut down only S1 Fa0/1, record Po1 state and ping again. Restore the port with no shutdown. The second member should carry traffic. Record actual packet loss rather than assuming there will be none.
3. Configure Fa0/3 as a trunk with the same native and allowed VLANs but no channel-group, then connect it. On both switches run show spanning-tree vlan 10. S2 should have one root path and one path not forwarding for the VLAN. Use the observed roles and path costs rather than assuming which interface wins.
4. Use PortFast only on ports facing end devices. Use BPDU Guard where BPDUs are not expected, not on Po1 or the extra trunk. Root Guard stops an unexpected switch from becoming root through the protected port. Loop Guard helps prevent a non-designated port from starting to forward after it stops receiving expected BPDUs. The protections do different jobs.

### VTP as an optional topic

VTP distributes VLAN database information. A trunk carries frames. In this lab you create VLANs by hand. If supported, show vtp status displays version, mode, domain and revision. Transparent mode keeps VLAN management local. Whether a transparent switch forwards VTP advertisements depends on the version and platform. Experiment with server and client modes only in a separate copy with its own domain and no connection to other networks.

## DHCP and port protection

On a separate S3, use Fa0/10 for a client and Fa0/24 for the authorized lab DHCP server, both in VLAN 10. Give the server 10.20.10.2/24 and a pool, for example 10.20.10.100-10.20.10.150. Configure a default gateway only if it exists. A lease test within one VLAN does not need routing.

On a supported model:

~~~text
ip dhcp snooping
ip dhcp snooping vlan 10
interface fa0/24
 ip dhcp snooping trust
interface fa0/10
 no ip dhcp snooping trust
~~~

Run show ip dhcp snooping and show ip dhcp snooping binding. Enable DHCP on the client and record the assigned address and binding if supported. If leasing fails, check the VLAN, pool, trusted port and the DHCP server's treatment of Option 82. Do not trust every port to make the symptom go away. If the server is in a different subnet, configure ip helper-address on the gateway interface for the client VLAN and verify the return path.

### 802.1X and AAA

AAA separates authentication, authorization and accounting. An AAA client can authenticate a device administrator through a local user database or a central server. For 802.1X access, an end device is the supplicant, the switch is the authenticator, and the authentication server commonly uses RADIUS. The client and switch exchange EAPOL.

Use this plan on an isolated lab with RADIUS and a suitable supplicant:

1. Verify console access first. Do not replace a working remote login method without confirming backup access.
2. Create a RADIUS profile using a dedicated lab secret and apply an 802.1X policy to one client port. Legacy IOS and IOS XE can use different commands.
3. Connect the configured client. Use show authentication sessions interface <port> details or show access-session interface <port> details as appropriate, and compare the session with RADIUS logs. Check that an ordinary client without credentials does not get access when the policy requires successful authentication.
4. If Packet Tracer cannot model the full supplicant, authenticator and RADIUS interaction, draw the exchanges and mark authorization NOT VERIFIED.

Cisco references: [LACP EtherChannel](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/etherchannel/etherchannel-configuration-guide/etherchannels.html), [DHCP snooping](https://www.cisco.com/c/en/us/support/docs/ip/dynamic-host-configuration-protocol-dhcp-dhcpv6/217055-operate-and-troubleshoot-dhcp-snooping.html) and [802.1X configuration guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/sec_usr_8021x/configuration/xe-3se/3650/sec-user-8021x-xe-3se-3650-book.pdf).

## Worked lab: routing across an EtherChannel topology

If you are new to inter-VLAN routing, build the [basic ROAS and SVI topologies](../../labs/guided/inter-vlan-routing.md) first. This extension adds a second switch and a bundled trunk.

Start with the repository's [VLAN trunks and LACP EtherChannel lab](../../labs/vlan-etherchannel/README.md). That lab has two switches and deliberately no router. Its expected result is successful communication within a VLAN and no communication across VLANs. This lesson adds an external router to a separate copy of that topology. It does not change the original lab or its checker.

### What you will build

Keep SW1 and SW2 connected by two FastEthernet links bundled into Port-channel1. Add R1 to SW1 using one 802.1Q trunk. The trunk carries VLANs 10 and 20 to two router subinterfaces. Each subinterface acts as the gateway for one VLAN. This design is often called router-on-a-stick.

```mermaid
flowchart LR
    A["SW1 PCs in VLAN 10 and 20"] --> S1["SW1"]
    S1 -->|Po1 trunk| S2["SW2"]
    S2 --> B["SW2 PCs in VLAN 10 and 20"]
    S1 -->|802.1Q trunk| R["R1 with two gateways"]
```

| VLAN | Access port on both switches | SW1 PC | SW2 PC | Default gateway |
| --- | --- | --- | --- | --- |
| 10, USERS | Fa0/1 | 192.168.10.11/24 | 192.168.10.12/24 | 192.168.10.1 |
| 20, LABS | Fa0/2 | 192.168.20.21/24 | 192.168.20.22/24 | 192.168.20.1 |

Use two Catalyst 2960 switches and a router model that supports Ethernet subinterfaces. Connect SW1 Fa0/23 to SW2 Fa0/23 and SW1 Fa0/24 to SW2 Fa0/24. Connect SW1 Gi0/1 to R1 Gi0/0. If your device numbers interfaces differently, adjust the interface names consistently. Use only your isolated simulation or lab.

### Configure the switches

On clean switches, configure this common block on both devices. If you already built the original lab, compare this block with the existing configuration instead of rebuilding it. LACP active mode is used on both ends. Leave live links disconnected while making the initial configuration, then connect the member links after both sides are ready.

```text
enable
configure terminal
vlan 10
 name USERS
exit
vlan 20
 name LABS
exit
interface fastEthernet 0/1
 switchport mode access
 switchport access vlan 10
 no shutdown
exit
interface fastEthernet 0/2
 switchport mode access
 switchport access vlan 20
 no shutdown
exit
interface range fastEthernet 0/23 - 24
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 channel-group 1 mode active
 no shutdown
exit
interface port-channel 1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 no shutdown
end
```

Use the following additional block on **SW1 only**. This port is a plain trunk to the router, not a member of the EtherChannel.

```text
configure terminal
interface gigabitEthernet 0/1
 description 802.1Q trunk to R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 no shutdown
end
```

Most 2960 models already use 802.1Q as their trunk encapsulation. The block does not include a command to select the trunk encapsulation. Keep the member ports consistent. Use Port-channel1 for changes to the bundled trunk, rather than changing one member port on its own.

### Configure the router and PCs

```text
enable
configure terminal
interface gigabitEthernet 0/0
 no shutdown
exit
interface gigabitEthernet 0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
exit
interface gigabitEthernet 0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
end
show ip interface brief
show ip route
```

The physical R1 interface does not need an IP address for this example. Both data VLANs are tagged. The encapsulation command, not the subinterface number by itself, binds a subinterface to a VLAN ID. Set each PC's IP, mask, and default gateway using the table. This router already connects directly to both IP networks. It does not need a static route between them. [Cisco: Configure inter-VLAN routing with an external router](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/14976-50.html)

### Follow an actual packet

PC on SW2 in VLAN 10, 192.168.10.12, pings PC on SW2 in VLAN 20, 192.168.20.22.

1. The sender recognizes that 192.168.20.22 is outside its /24. It uses ARP for 192.168.10.1, not for the remote PC. Its first ICMP frame carries the gateway's MAC and the remote PC's final IP address.
2. SW2 classifies the untagged access frame into VLAN 10. It sends the frame over one selected physical member of Port-channel1 with VLAN 10 in the tag. SW1 forwards it toward R1 over its separate router trunk.
3. R1 accepts the frame on Gi0/0.10, selects the directly connected 192.168.20.0/24 route, and reduces the IPv4 TTL. It resolves the VLAN 20 destination MAC on that VLAN if necessary and sends a new frame via Gi0/0.20.
4. SW1 receives a VLAN 20 frame and forwards it back to SW2 over Port-channel1. SW2 sends it untagged out its VLAN 20 access port. The reply follows the same routing logic in reverse.

The packet crosses the same switch-to-switch bundle in both directions in this example. EtherChannel combines links for aggregate capacity and redundancy. It normally hashes traffic to member links rather than splitting a single frame or guaranteeing that one conversation uses every link.

### Verify one layer at a time

| Test | Expected observation |
| --- | --- |
| `show vlan brief` on each switch | Fa0/1 belongs to VLAN 10 and Fa0/2 belongs to VLAN 20 |
| `show etherchannel summary` | Po1 is in use as a Layer 2 channel, with both attached ports bundled, often shown as `Po1(SU)` and `(P)` |
| `show interfaces trunk` | Po1 carries VLANs 10 and 20 on both switches, and SW1 Gi0/1 carries both VLANs toward R1 |
| `show ip route` on R1 | Connected routes exist for both /24 networks |
| Ping the same-VLAN PC on the other switch | Verifies the path across the bundle without requiring routing |
| Ping the local gateway, then the other-VLAN PC | Verifies the router-facing VLAN and then the forward and return routed paths |

If an initial ping times out while ARP resolves, repeat it. For a failover check, disconnect only Fa0/24 after the baseline passes. Wait for convergence and check Po1 again. With Fa0/23 still bundled and forwarding, both the same-VLAN and routed tests should work. Reconnect Fa0/24 and confirm that it rejoins the bundle. Do not expect each simulator to expose identical timing or hash behavior.

### Defensive troubleshooting exercise

On an isolated copy, a maintainer has accidentally restricted SW1's router-facing trunk to VLAN 10. Assume no other configuration changed. Both links still show as bundled. Both same-VLAN tests still pass. VLAN 10 PCs reach their gateway, but VLAN 20 PCs cannot reach 192.168.20.1.

1. Find the last place the failing frame can travel. A VLAN 20 PC can reach another VLAN 20 PC across Po1, so there is evidence that its access VLAN and the switch-to-switch trunk work.
2. On SW1, compare the allowed VLAN list for Po1 with the list for Gi0/1 using `show interfaces trunk`. The missing VLAN belongs on Gi0/1, not on an individual channel member.
3. Check R1 with `show ip interface brief` and `show ip route`. An up subinterface and a connected route do not prove that the switch carries the VLAN to that subinterface.
4. On the authorized lab copy, restore the complete allowlist on the affected port. Record the original state before changing it.

```text
configure terminal
interface gigabitEthernet 0/1
 switchport trunk allowed vlan 10,20
end
show interfaces trunk
```

First retest the VLAN 20 gateway, then retest cross-VLAN reachability in both directions. If VLAN 20 gateway communication succeeds but a cross-VLAN ping still fails, confirm the far PC's default gateway and return path. Save the configuration only after the verification passes.

**Check your understanding:** Why can the original lab pass same-VLAN pings before R1 exists? The two switch access ports belong to the same logical network and Po1 carries its frames. Routing is only needed when a host must send to a different IP network.

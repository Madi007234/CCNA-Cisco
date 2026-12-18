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

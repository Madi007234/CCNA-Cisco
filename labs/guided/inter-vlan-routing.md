# Inter-VLAN Routing Lab: Router-on-a-Stick and Multilayer Switch SVIs

Build two independent Packet Tracer projects. In the first, a router provides both VLAN gateways across one trunk. In the second, a multilayer switch provides the same gateways through switched virtual interfaces (SVIs). Each path starts from blank devices. Do not connect the two topologies together because their addresses are reused.

## Goals and equipment

- Create two broadcast domains and assign each endpoint port to the intended VLAN.
- Configure a static 802.1Q trunk and verify what it actually carries.
- Route between the VLANs using two different gateway designs.
- Troubleshoot a failed local gateway test separately from a failed inter-VLAN test.

Use two PC-PT devices per topology. Design A uses a Catalyst 2960 and a router with 802.1Q Ethernet subinterfaces, such as a Packet Tracer 1941. Design B uses a Catalyst 2960 access switch and a multilayer switch with IPv4 routing support, such as a Packet Tracer 3560. Interface names and commands vary across images. Check the port list before cabling and substitute names consistently. Use Ethernet copper connections or Packet Tracer's automatic cable choice. Work only in an isolated simulator or on authorized lab equipment.

The addresses in both projects are identical for comparison:

| VLAN | Name | Subnet | Host | Default gateway |
| --- | --- | --- | --- | --- |
| 10 | USERS | 192.168.10.0/24 | PC10, 192.168.10.11 | 192.168.10.1 |
| 20 | LABS | 192.168.20.0/24 | PC20, 192.168.20.21 | 192.168.20.1 |

On each PC, open **Desktop > IP Configuration** and choose static IPv4 addressing. Set the subnet mask to `255.255.255.0` and use the address and gateway from the table. No DNS server is required because the lab tests IP addresses directly.

## Design A. Router-on-a-stick

### Physical topology

```mermaid
flowchart LR
    P10["PC10 FastEthernet0, 192.168.10.11/24, gateway 192.168.10.1"]
    P20["PC20 FastEthernet0, 192.168.20.21/24, gateway 192.168.20.1"]
    SW["SW-A, Catalyst 2960"]
    R["R1 Gi0/0, no IP, Gi0/0.10 192.168.10.1/24, Gi0/0.20 192.168.20.1/24"]
    P10 ---|"Fa0 to SW-A Fa0/1, access VLAN 10"| SW
    P20 ---|"Fa0 to SW-A Fa0/2, access VLAN 20"| SW
    SW ---|"SW-A Gi0/1 to R1 Gi0/0, 802.1Q VLANs 10 and 20"| R
```

| Cable | Endpoint 1 | Endpoint 2 | Link role |
| --- | --- | --- | --- |
| A1 | PC10 FastEthernet0 | SW-A FastEthernet0/1 | Untagged access in VLAN 10 |
| A2 | PC20 FastEthernet0 | SW-A FastEthernet0/2 | Untagged access in VLAN 20 |
| A3 | SW-A GigabitEthernet0/1 | R1 GigabitEthernet0/0 | 802.1Q, both data VLANs tagged |

### Configure SW-A

Enter the commands on a blank switch. Lines beginning with `!` are explanations. Type commands without IOS prompts. Keep the default native VLAN setting for this exercise. VLANs 10 and 20 are both tagged on the trunk, and this design does not provide a router service for untagged traffic.

```text
enable
configure terminal
hostname SW-A
! Create both VLANs before assigning access ports.
vlan 10
 name USERS
exit
vlan 20
 name LABS
exit
! PC10 sends ordinary untagged Ethernet frames.
interface fastEthernet 0/1
 description PC10 access to VLAN 10
 switchport mode access
 switchport access vlan 10
 no shutdown
exit
! PC20 belongs to a different Layer 2 broadcast domain.
interface fastEthernet 0/2
 description PC20 access to VLAN 20
 switchport mode access
 switchport access vlan 20
 no shutdown
exit
! Force a static trunk to the router and carry only the lab VLANs.
interface gigabitEthernet 0/1
 description 802.1Q trunk to R1 Gi0/0
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 no shutdown
end
```

### Configure R1

The link uses one parent interface and two logical subinterfaces. Give the IP addresses to the subinterfaces, not the parent. The VLAN number in the `encapsulation dot1Q` command is what identifies the tag. The subinterface suffix is an administrative choice.

```text
enable
configure terminal
hostname R1
! Enable the physical link without assigning a parent IP address.
interface gigabitEthernet 0/0
 description 802.1Q trunk to SW-A Gi0/1
 no ip address
 no shutdown
exit
! Create the gateway that receives and sends VLAN 10 tagged frames.
interface gigabitEthernet 0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
exit
! Create the separate VLAN 20 gateway on the same physical link.
interface gigabitEthernet 0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
end
```

### Verify Design A

| Where | Command or test | Expected evidence |
| --- | --- | --- |
| SW-A | `show vlan brief` | Fa0/1 is in VLAN 10 and Fa0/2 is in VLAN 20 |
| SW-A | `show interfaces trunk` | Gi0/1 is trunking, with VLANs 10 and 20 allowed, active, and forwarding |
| R1 | `show ip interface brief` | Gi0/0 is up, and Gi0/0.10 and Gi0/0.20 are up/up with the assigned addresses |
| R1 | `show ip route` | Connected routes include 192.168.10.0/24 and 192.168.20.0/24 |
| PC10 | `ping 192.168.10.1`, then `ping 192.168.20.21` | Local and inter-VLAN tests pass after ARP has time to resolve |
| PC20 | `ping 192.168.20.1`, then `ping 192.168.10.11` | Local and reverse inter-VLAN tests pass |

**Follow the packet.** For a ping from PC10 to PC20, PC10 sends a frame to the VLAN 10 gateway's MAC, while retaining PC20's IP as the destination. SW-A tags the frame for VLAN 10 on its uplink. R1 receives it through Gi0/0.10, selects its connected VLAN 20 route, and sends a new frame through Gi0/0.20. The frame returns over the same physical trunk, now tagged VLAN 20. SW-A sends it to PC20 untagged. In Simulation, filter ARP and ICMP, and inspect the MAC and IP destinations. If your Packet Tracer version does not expose the tag, use the trunk and subinterface output to corroborate the VLAN path.

## Design B. Inter-VLAN routing on a multilayer switch

### Physical topology

```mermaid
flowchart LR
    P10["PC10 FastEthernet0, 192.168.10.11/24, gateway 192.168.10.1"]
    P20["PC20 FastEthernet0, 192.168.20.21/24, gateway 192.168.20.1"]
    ASW["SW-B, Catalyst 2960 access switch"]
    DSW["MLS-B, Catalyst 3560, SVI Vlan10 192.168.10.1/24, SVI Vlan20 192.168.20.1/24"]
    P10 ---|"Fa0 to SW-B Fa0/1, access VLAN 10"| ASW
    P20 ---|"Fa0 to SW-B Fa0/2, access VLAN 20"| ASW
    ASW ---|"SW-B Gi0/1 to MLS-B Gi0/1, 802.1Q VLANs 10 and 20"| DSW
```

| Cable | Endpoint 1 | Endpoint 2 | Link role |
| --- | --- | --- | --- |
| B1 | PC10 FastEthernet0 | SW-B FastEthernet0/1 | Untagged access in VLAN 10 |
| B2 | PC20 FastEthernet0 | SW-B FastEthernet0/2 | Untagged access in VLAN 20 |
| B3 | SW-B GigabitEthernet0/1 | MLS-B GigabitEthernet0/1 | Layer 2 trunk, carrying VLANs 10 and 20 |

The trunk remains a Layer 2 switchport on MLS-B. The IP gateways live on `interface vlan 10` and `interface vlan 20`. Do not use `no switchport` on the trunk.

### Configure SW-B

```text
enable
configure terminal
hostname SW-B
! Create the local VLANs on this access switch.
vlan 10
 name USERS
exit
vlan 20
 name LABS
exit
! Assign the VLAN 10 endpoint.
interface fastEthernet 0/1
 description PC10 access to VLAN 10
 switchport mode access
 switchport access vlan 10
 no shutdown
exit
! Assign the VLAN 20 endpoint.
interface fastEthernet 0/2
 description PC20 access to VLAN 20
 switchport mode access
 switchport access vlan 20
 no shutdown
exit
! Carry the two tagged VLANs up to the multilayer gateways.
interface gigabitEthernet 0/1
 description 802.1Q trunk to MLS-B Gi0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 no shutdown
end
```

### Configure MLS-B

Some multilayer models offer `switchport trunk encapsulation dot1q` and require it before `switchport mode trunk` when encapsulation is set to negotiate. The block uses that form for an image with the selectable command. On fixed-802.1Q models, omit the encapsulation-selection line. Use an image that accepts `ip routing`. A 2960 used as a Layer 2 access switch is not a substitute for this routing role.

```text
enable
configure terminal
hostname MLS-B
! Enable IPv4 forwarding on the multilayer switch.
ip routing
! Create the VLANs locally so the trunk has active VLANs to carry.
vlan 10
 name USERS
exit
vlan 20
 name LABS
exit
! Keep the inter-switch link at Layer 2.
interface gigabitEthernet 0/1
 description 802.1Q trunk to SW-B Gi0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 no shutdown
exit
! Configure the VLAN 10 gateway on its switch virtual interface.
interface vlan 10
 ip address 192.168.10.1 255.255.255.0
 no shutdown
exit
! Configure the VLAN 20 gateway on its own switch virtual interface.
interface vlan 20
 ip address 192.168.20.1 255.255.255.0
 no shutdown
end
```

### Verify Design B

| Where | Command or test | Expected evidence |
| --- | --- | --- |
| SW-B and MLS-B | `show vlan brief` | VLANs 10 and 20 exist locally. SW-B lists Fa0/1 and Fa0/2 in the intended VLANs |
| SW-B and MLS-B | `show interfaces trunk` | Gi0/1 shows the same intended VLANs, both active and forwarding |
| MLS-B | `show ip interface brief` | Vlan10 and Vlan20 show up/up and the correct gateway addresses |
| MLS-B | `show ip route` | Both /24 networks appear as connected routes |
| PC10 | `ping 192.168.10.1`, then `ping 192.168.20.21` | Local gateway and far PC respond |
| PC20 | `ping 192.168.20.1`, then `ping 192.168.10.11` | Local gateway and reverse path respond |

**Follow the packet.** SW-B first trunks the VLAN 10 frame toward MLS-B. MLS-B routes using its SVIs and creates a new frame for the outgoing VLAN 20 link. In this topology it sends that frame back down the same physical trunk, tagged VLAN 20. Unlike Design A, the Layer 3 forwarding decision takes place inside the multilayer switch, not at an external router. Neither design needs a static route between these two connected networks.

## Troubleshooting practice

Run the working baseline first. Change only one item in an isolated copy, record the fault and repair, and retest both directions.

| Symptom | Evidence to collect | Likely cause and repair |
| --- | --- | --- |
| One PC cannot reach its own gateway | `ipconfig`, `show vlan brief`, and switch link status | Check the PC mask and IP, the access VLAN, and the physical port before blaming routing |
| VLAN 10 works but VLAN 20's gateway fails in Design A | SW-A `show interfaces trunk`, R1 `show ip interface brief`, and the R1 VLAN 20 subinterface config | Restore VLAN 20 to the complete switch allowlist if absent. If present, verify the subinterface tag is 20. An up subinterface alone is not proof that the VLAN can cross the trunk |
| Vlan20 is not up/up in Design B | `show vlan brief`, `show interfaces trunk`, and `show spanning-tree vlan 20` if supported | Create VLAN 20 locally if missing. Restore an active forwarding port or trunk for VLAN 20 and check that the SVI is not shut down |
| Both PCs reach their own gateway, but a remote PC does not reply | Check both PC gateways and `show ip route`. Compare request and reply separately in Simulation | A gateway entry is needed for the return path. Verify `ip routing` on MLS-B and check that the far endpoint accepts the test |
| One initial ping fails, then later pings pass | Look for ARP Request and Reply before the first successful Echo | This can be normal neighbor resolution. A repeated failure after ARP completes is a separate problem |

**Fault drill A.** On SW-A Gi0/1, set `switchport trunk allowed vlan 10` temporarily. Compare local gateway reachability from both PCs. Restore `switchport trunk allowed vlan 10,20`. Both gateway tests and both inter-VLAN tests should recover.

**Fault drill B.** Temporarily remove PC20's default gateway in Design B. PC20 can still reach its gateway's IP because it is local. PC10's cross-VLAN Echo Request may reach PC20, but the reply to PC10 is off-link and lacks a route. Restore 192.168.20.1 as PC20's gateway and demonstrate the difference in both directions.

Once the results match the baseline, save the IOS configurations from privileged EXEC with `copy running-config startup-config`. Record the actual show output and ping results. The evidence listed in this guide is expected, not a claim that a simulator file has been built or tested for you.

## References

- [Cisco: Configure Inter-VLAN Routing with an External Router](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/14976-50.html)
- [Cisco: Configure Inter-VLAN Routing with Catalyst Switches](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/41260-189.html)

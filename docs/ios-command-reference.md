# Cisco IOS Command Guide

A practical command reference for the CCNA course, not a complete catalog of every IOS command. Each section shows where commands run, what they configure or reveal, and how to verify the result.

**Before you configure:** use a simulator or equipment you are authorized to change. Examples are independent and use lab addresses. Adapt interface names to your device and run one block at a time. Lines starting with `!` are comments to read, not commands to enter. Packet Tracer does not implement every IOS or IOS XE feature. Confirm syntax with `?` and verify before saving.

| Prompt or mode | How to read it |
| --- | --- |
| `Device>` | User EXEC, limited operational commands |
| `Device#` | Privileged EXEC, operational checks and entry to configuration |
| `Device(config)#` | Global configuration |
| `Device(config-if)#` | Interface or subinterface configuration |
| `Device(config-router)#` | Routing process configuration |
| `Device(config-line)#` | Console or virtual terminal line configuration |

## CLI navigation and configuration files

| Command | Mode | What it does |
| --- | --- | --- |
| `enable` | User EXEC | Enter privileged EXEC when authorized. |
| `configure terminal` | Privileged EXEC | Enter global configuration. |
| `hostname S1` | Global | Identify the device in its prompt. |
| `exit` | Configuration | Move up one configuration level. |
| `end` | Configuration | Return directly to privileged EXEC. |
| `show version` | Privileged EXEC | Check the platform, software version, and running image. |
| `show inventory` | Privileged EXEC | Identify installed hardware where supported. |
| `show running-config` | Privileged EXEC | Read the active configuration. |
| `show startup-config` | Privileged EXEC | Read the saved startup configuration. |
| `show running-config \| section ^interface` | Privileged EXEC | Display matching interface sections and their subordinate lines. |
| `show running-config \| include ^hostname` | Privileged EXEC | Keep only lines that match the expression. |
| `show running-config \| begin ^interface` | Privileged EXEC | Start output at the first matching line. |
| `show running-config \| exclude ^!` | Privileged EXEC | Omit matching separator lines. |
| `copy running-config startup-config` | Privileged EXEC | Save a configuration after checking it. |

### Example: create and verify a switch baseline

```ios
enable
configure terminal
! Set a meaningful prompt before taking a configuration snapshot.
hostname S1
! Leave configuration mode so the following show command runs in EXEC.
end
show running-config | include ^hostname
! Expected: hostname S1. Save only after reviewing the rest of the baseline.
show startup-config
```

On authorized real equipment, check [console and change procedures](real-equipment.md) before recovering a boot problem or changing an existing configuration.

## Physical links and interface status

| Command | Mode | What it does |
| --- | --- | --- |
| `show interfaces status` | Privileged EXEC, Catalyst switch | Compare link, speed, duplex, and VLAN across ports. |
| `show interfaces GigabitEthernet0/2` | Privileged EXEC | Inspect one link, including line protocol, traffic, and errors. |
| `show interfaces counters errors` | Privileged EXEC, supported Catalyst switch | Find ports with CRC, alignment, or other interface errors. |
| `interface GigabitEthernet0/2` | Global | Select the isolated lab port. |
| `description LAB-UPLINK-TO-SW2` | Interface | Record the expected link peer and purpose. |
| `no shutdown` | Interface | Allow the selected interface to operate. |

### Example: document and verify a newly cabled lab port

Connect only the two ports assigned to this exercise. Note their current state before bringing up the known lab link.

```ios
show interfaces status
configure terminal
interface GigabitEthernet0/2
 ! Label the connected peer so a later operator can confirm the wiring.
 description LAB-UPLINK-TO-SW2
 ! Enable only the newly assigned lab port.
 no shutdown
end
show interfaces GigabitEthernet0/2
```

Compare both ends. Administratively down points to configuration, while an enabled port without physical carrier prompts a cable, module, or peer check. Compare error counters over an interval rather than attributing a historical counter to a new cable.

## Switch management and SSH

| Command | Mode | What it does |
| --- | --- | --- |
| `vlan 99` | Global | Create a dedicated management VLAN in this lab. |
| `interface Vlan99` | Global | Open its switch virtual interface. |
| `ip address 192.0.2.2 255.255.255.0` | Interface | Assign the management address. |
| `no shutdown` | Interface | Administratively enable an interface. |
| `ip default-gateway 192.0.2.1` | Global | Set the exit for switch-originated traffic on a Layer 2 switch. |
| `ip domain-name example.test` | Global | Set the lab domain before generating device keys on this IOS platform. |
| `username lab-admin secret REPLACE_WITH_UNIQUE_LAB_SECRET` | Global | Create a local lab account. Replace the placeholder before running. |
| `crypto key generate rsa` | Global | Generate an RSA host key on platforms that use the interactive command. |
| `ip ssh version 2` | Global | Select SSH version 2 where supported. |
| `line vty 0 4` | Global | Select the first five virtual terminal lines. |
| `login local` | Line | Use the local user database for authentication. |
| `transport input ssh` | Line | Allow SSH, not Telnet, on the configured lines. |
| `exec-timeout 5 0` | Line | Close an idle terminal session after five minutes. |
| `show ip ssh` | Privileged EXEC | Check whether SSH is enabled and which version is active. |
| `show ip interface brief` | Privileged EXEC | Confirm management IP and interface status. |

### Example: bring up management on a clean lab switch

Use the console. Connect a test PC in VLAN 99 with `192.0.2.10/24`. An SVI needs a live forwarding port in its VLAN. For a same-LAN SSH test you do not need a working gateway, but use the stated gateway if you later test from another subnet.

```ios
configure terminal
hostname SW-MGMT
! Create a VLAN before assigning a live access port to it.
vlan 99
 name MANAGEMENT
exit
interface FastEthernet0/10
 switchport mode access
 switchport access vlan 99
 no shutdown
exit
! Give the Layer 2 switch an IP endpoint for management, not for user transit.
interface Vlan99
 ip address 192.0.2.2 255.255.255.0
 no shutdown
exit
ip default-gateway 192.0.2.1
! Set identity and replace the example secret before entering the account line.
ip domain-name example.test
username lab-admin secret REPLACE_WITH_UNIQUE_LAB_SECRET
! If prompted, select a key size supported by the model and local policy.
crypto key generate rsa
ip ssh version 2
! Set the lab access policy from console. Verify all additional VTY lines separately.
line vty 0 4
 login local
 transport input ssh
 exec-timeout 5 0
end
show ip interface brief
show ip ssh
```

Verify both the IP interface and a successful authorized login from the test PC. On a different platform, check the available VTY ranges, SSH algorithms, and key-generation syntax before using the example. [Cisco SSH configuration guide](https://www.cisco.com/c/en/us/td/docs/routers/ncs5xx/ncs520/configuration/guide/sec-usr-ssh/17-1-1/b-sec-ur-ssh-xe-17-1-1-ncs520.pdf#page=15)

## AAA and local authentication

| Command | Mode | What it does |
| --- | --- | --- |
| `aaa new-model` | Global | Enable the AAA configuration model on a fresh IOS lab device. |
| `aaa authentication login LAB-SSH local` | Global | Define a named login method that uses the device's local database. |
| `line vty 0 4` | Global | Select the lab SSH terminal lines. |
| `login authentication LAB-SSH` | Line | Apply the named login method to the selected lines. |
| `transport input ssh` | Line | Permit SSH as the incoming remote terminal transport on these lines. |
| `show users` | Privileged EXEC | Inspect current sessions during the verification. |
| `show running-config \| section ^aaa` | Privileged EXEC | Review the configured AAA lines. |

### Example: apply a named SSH login list

AAA means Authentication, Authorization, and Accounting. This example configures only authentication. Start with a fresh lab device with a working console, a tested local account, and working SSH key material. This is an alternative to the simpler `login local` example, not a command to paste into a live deployment.

```ios
configure terminal
! Enable AAA only after verifying local console and login credentials.
aaa new-model
! Define a named method for this lab rather than replacing every line's policy.
aaa authentication login LAB-SSH local
line vty 0 4
 ! Apply the method only to the selected lab terminal lines.
 login authentication LAB-SSH
 transport input ssh
end
show running-config | section ^aaa
show users
```

Keep the console active and verify an authorized SSH login from the test PC before saving. RADIUS is common for network access, while TACACS+ is commonly used for device administration and command authorization. Neither central service is needed for this local exercise.

## VLANs, trunks, DTP, and VTP

Use SW1 and SW2 with a link between their Gi0/1 ports. Attach one VLAN 10 PC to Fa0/1 and one VLAN 20 PC to Fa0/2 on each switch. Give the VLAN 10 PCs 192.168.10.11/24 and 192.168.10.12/24. Give their VLAN 20 counterparts 192.168.20.21/24 and 192.168.20.22/24. No gateway is required for the same-VLAN tests in this first step.

| Command | IOS mode | Why you enter it |
| --- | --- | --- |
| `enable` | User EXEC | Enter privileged EXEC to inspect or configure the switch |
| `configure terminal` | Privileged EXEC | Open global configuration |
| `vtp mode transparent` | Global configuration | Keep this switch's VLAN changes local rather than synchronizing its VLAN database in a participating VTP domain |
| `vlan 10` | Global configuration | Create VLAN 10 and enter its configuration mode |
| `name USERS` | VLAN configuration | Label VLAN 10 in the VLAN database |
| `exit` | VLAN or interface configuration | Return to the enclosing configuration mode |
| `interface fastEthernet 0/1` | Global configuration | Select the endpoint port |
| `switchport mode access` | Interface configuration | Force the port to be an access port |
| `switchport access vlan 10` | Interface configuration | Assign untagged endpoint traffic to VLAN 10 |
| `interface gigabitEthernet 0/1` | Global configuration | Select the switch-to-switch uplink |
| `switchport mode trunk` | Interface configuration | Force the port to trunk rather than relying on DTP |
| `switchport trunk native vlan 999` | Interface configuration | Match the peer's native VLAN in this exercise |
| `switchport trunk allowed vlan 10,20` | Interface configuration | Carry only the two tagged data VLANs in this lab |
| `switchport nonegotiate` | Interface configuration | Disable DTP transmission on this static trunk where supported |
| `no shutdown` | Interface configuration | Allow an interface to operate |
| `end` | Configuration | Return to privileged EXEC for verification |

Apply this block to both switches on clean, owned lab equipment. VLAN 999 is a matching native VLAN choice, not an endpoint VLAN and not in this trunk's data allowlist. Use `switchport mode trunk` directly on fixed-802.1Q platforms, such as typical 2960 models. If the selected image does not implement `vtp mode transparent` or `switchport nonegotiate`, record the limitation rather than substituting a dynamic mode.

```text
enable
configure terminal
! Keep VLAN changes local in this lab.
vtp mode transparent
! Create the two endpoint VLANs and the unused native VLAN.
vlan 10
 name USERS
exit
vlan 20
 name LABS
exit
vlan 999
 name UNUSED_NATIVE
exit
! Place each endpoint port into its intended VLAN.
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
! Set both uplink ends to a static trunk with the same parameters.
interface gigabitEthernet 0/1
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20
 switchport nonegotiate
 no shutdown
end
```

DTP and VTP solve different problems. DTP negotiates trunk mode on supported ports. A desirable port can initiate with an auto or desirable peer, while two auto ports do not initiate. VTP distributes VLAN information among participating switches. Transparent mode does not mean that the device will never forward a VTP advertisement. Forwarding and off mode vary by release. Do not connect a spare switch to a live VTP domain without checking its mode and revision first.

| Verify | Expected evidence |
| --- | --- |
| `show vlan brief` | VLANs 10 and 20 exist and the access ports appear in the intended VLANs |
| `show interfaces trunk` | Gi0/1 is trunking and has the same native VLAN and intended active, forwarding VLANs on both ends |
| `show interfaces gigabitEthernet 0/1 switchport` | Administrative and operational mode agree with the stated trunk design |
| `show vtp status` | The switch reports the intended VTP mode if supported |
| Same-VLAN ping across switches | Each pair works once its links are forwarding. The two VLANs do not communicate with each other yet |

## Inter-VLAN routing with router-on-a-stick or SVIs

Use one method at a time. A PC in VLAN 10 uses gateway 192.168.10.1 and a PC in VLAN 20 uses 192.168.20.1. Router-on-a-stick (ROAS) puts both gateways on router subinterfaces. The SVI method puts them on a multilayer switch. Do not configure the same gateway IPs on both devices in one topology.

| Command | IOS mode | Why you enter it |
| --- | --- | --- |
| `interface gigabitEthernet 0/0` | Router global configuration | Select the physical link to the switch |
| `no ip address` | Router physical interface configuration | Leave addressing to subinterfaces in this clean lab |
| `no shutdown` | Interface configuration | Bring the selected physical or logical interface into service when the link and platform prerequisites are met |
| `interface gigabitEthernet 0/0.10` | Router global configuration | Create the first router subinterface |
| `encapsulation dot1Q 10` | Router subinterface configuration | Associate tagged VLAN 10 frames with this subinterface |
| `ip address 192.168.10.1 255.255.255.0` | Router subinterface or switch SVI configuration | Set the VLAN 10 gateway |
| `interface gigabitEthernet 0/0.20` | Router global configuration | Create the separate VLAN 20 subinterface |
| `encapsulation dot1Q 20` | Router subinterface configuration | Associate tagged VLAN 20 frames with this subinterface |
| `ip address 192.168.20.1 255.255.255.0` | Router subinterface or switch SVI configuration | Set the VLAN 20 gateway |
| `ip routing` | Multilayer switch global configuration | Enable IPv4 routing on a suitable switch platform |
| `interface vlan 10` | Multilayer switch global configuration | Create or select the VLAN 10 SVI |
| `interface vlan 20` | Multilayer switch global configuration | Create or select the VLAN 20 SVI |

With legacy inter-VLAN routing, use one physical routed port per VLAN and attach each to a switch access port. For both modern designs, build the complete [ROAS and SVI topologies](../labs/guided/inter-vlan-routing.md) to compare the packet paths.

**Option A: ROAS.** Add R1 Gi0/0 to an unused SW1 port such as Gi0/2. Configure that SW1 port as a static trunk allowing VLANs 10 and 20. On R1 use the block below. VLANs 10 and 20 are both tagged. This example does not provide a service for untagged traffic.

```text
enable
configure terminal
! Bring up the parent link without placing a gateway on it.
interface gigabitEthernet 0/0
 no ip address
 no shutdown
exit
! Terminate VLAN 10 on its own Layer 3 subinterface.
interface gigabitEthernet 0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
exit
! Terminate VLAN 20 on a different subinterface.
interface gigabitEthernet 0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
end
```

**Option B: multilayer SVIs.** Replace the Layer 2 gateway switch with a model that can route. Create the VLANs first and ensure each has an active member port or trunk in forwarding state. Remove R1 from this separate topology.

```text
enable
configure terminal
! Allow the multilayer switch to forward between IP subnets.
ip routing
! Provide one gateway per VLAN.
interface vlan 10
 ip address 192.168.10.1 255.255.255.0
 no shutdown
exit
interface vlan 20
 ip address 192.168.20.1 255.255.255.0
 no shutdown
end
```

An inter-VLAN packet keeps its destination IP as it moves across the routing boundary. The router or multilayer switch uses different link-layer addressing on the outgoing VLAN. In ROAS, the router receives and sends across the same physical link using different VLAN tags. The tag in `encapsulation dot1Q` is decisive. The subinterface number is only an identifier.

| Verify | Expected evidence |
| --- | --- |
| `show ip interface brief` | Both router subinterfaces or both SVIs are up and hold the intended IPs |
| `show ip route` | Connected routes appear for the two /24 networks |
| `show interfaces trunk` | The switch's router-facing trunk carries both VLANs in ROAS |
| PC pings local gateway, then other-VLAN PC | First test checks the local gateway path, second checks routing and the return path |

If a VLAN 20 PC reaches its same-VLAN peer but not its ROAS gateway, check the VLAN 20 allowlist on the router-facing trunk. An up subinterface can coexist with a missing switch-side VLAN. [Cisco: Inter-VLAN routing with an external router](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/14976-50.html)

## STP and port protections

Build a three-switch triangle in a separate lab and carry VLAN 10 on all inter-switch connections. STP prevents a forwarding loop. One redundant port can remain blocking or discarding. The exact port depends on priorities, port costs, and tie-breaks. Root Guard protects an intended designated port from a superior BPDU. Loop Guard protects suitable redundant non-edge ports when expected BPDUs stop. They solve different problems and should not be applied together on the same interface.

| Command | IOS mode | Why you enter it |
| --- | --- | --- |
| `spanning-tree vlan 10 root primary` | Global configuration | Set a priority intended to make the chosen distribution switch the root for VLAN 10 |
| `interface fastEthernet 0/1` | Global configuration | Select an endpoint-facing access port |
| `spanning-tree portfast` | Interface configuration | Let the intended edge port enter forwarding quickly |
| `spanning-tree bpduguard enable` | Interface configuration | Protect the edge by disabling the port if it receives a BPDU on supported IOS |
| `interface gigabitEthernet 0/2` | Global configuration | Select a downstream switch link in the declared topology |
| `spanning-tree guard root` | Interface configuration | Prevent an unintended downstream root path on a link meant to remain designated |
| `spanning-tree guard loop` | Interface configuration | Prevent a suitable redundant non-edge port from incorrectly forwarding when expected BPDUs stop |

On SW1, select it as the intended root. Gi0/2 connects to a downstream switch and is expected to remain designated on SW1. Fa0/1 must connect to an endpoint, not a switch. For Loop Guard, plan the topology and protected port role separately. Do not apply it to the endpoint port or the Root Guard interface shown below.

```text
enable
configure terminal
! Choose SW1 as the root candidate for the lab VLAN.
spanning-tree vlan 10 root primary
! Protect the host-facing edge.
interface fastEthernet 0/1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
! Preserve the intended root boundary on the designated downstream link.
interface gigabitEthernet 0/2
 spanning-tree guard root
end
```

| Verify | Expected evidence |
| --- | --- |
| `show spanning-tree vlan 10` | SW1 is root and switches agree on the root ID. Inspect the root and alternate roles on the other switches |
| `show spanning-tree inconsistentports` | Healthy links do not appear as inconsistent. The command is image-dependent |
| `show interfaces status` | The ordinary client link remains active and has not entered err-disabled state |
| Planned disconnect of one forwarding inter-switch link | After convergence a suitable redundant path forwards. Record the changed roles and retest before restoring the cable |

Avoid using PortFast as a fix for an inter-switch convergence issue. Diagnose cable continuity and the actual STP role first. If a protection command is unavailable, document the intended guard and use only the test that your simulator supports.

## EtherChannel with LACP or PAgP

Use the repository's two-switch [VLAN trunks and EtherChannel lab](../labs/vlan-etherchannel/README.md). Connect Fa0/23 to Fa0/23 and Fa0/24 to Fa0/24. During first setup, configure ports on both ends before connecting them. The two physical links must match the speed, duplex, Layer 2 role, and VLAN settings expected for the bundle. Do not mix LACP and PAgP in a channel.

| Command | IOS mode | Why you enter it |
| --- | --- | --- |
| `interface range fastEthernet 0/23 - 24` | Global configuration | Select both physical uplink members |
| `switchport mode trunk` | Interface configuration | Set the matching Layer 2 trunk role |
| `switchport trunk allowed vlan 10,20` | Interface configuration | Keep both ports in the same allowed VLAN set |
| `channel-group 1 mode active` | Interface configuration | Join group 1 and initiate LACP negotiation |
| `channel-group 1 mode passive` | Interface configuration | Join group 1 and respond to LACP without initiating |
| `channel-group 1 mode desirable` | Interface configuration | Join group 1 and initiate PAgP on supported devices |
| `channel-group 1 mode auto` | Interface configuration | Join group 1 and respond to PAgP without initiating |
| `interface port-channel 1` | Global configuration | Select the logical bundle and configure its trunk policy |

Install one mode per device. For LACP, active plus active or active plus passive can form. For PAgP, desirable plus desirable or desirable plus auto can form. Passive plus passive and auto plus auto do not initiate negotiation. PAgP is Cisco-specific and may be unsupported on the selected simulator model. An `on` configuration is static and does not negotiate. It is not a workaround for a settings mismatch.

Apply this LACP baseline on both switches:

```text
enable
configure terminal
! Set both members to compatible trunk parameters.
interface range fastEthernet 0/23 - 24
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 channel-group 1 mode active
 no shutdown
exit
! Treat the entire bundle as one Layer 2 trunk.
interface port-channel 1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
 no shutdown
end
```

Practice PAgP only in a separate clean copy. Substitute `channel-group 1 mode desirable` on SW1 and `channel-group 1 mode auto` on SW2 for the LACP line in the block, leaving the rest of the design unchanged. Do not paste both alternatives on the same active member interfaces.

| Verify | Expected evidence |
| --- | --- |
| `show etherchannel summary` | The protocol matches the intended mode. Po1 is in use, typically `SU`, and each expected member is bundled, typically `P` |
| `show lacp neighbor` | LACP peer information is visible when the platform supports the command |
| `show pagp neighbor` | PAgP peer information is visible for a supported PAgP bundle |
| `show interfaces trunk` | Po1, not two separate competing trunks, carries VLANs 10 and 20 |
| Disconnect one lab member | Po1 continues using the other bundled member. Reconnect and verify both rejoin |

A single conversation is typically hashed to a member. Do not expect it to use the entire aggregate bandwidth. See the [Cisco Catalyst 2960 EtherChannel guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960/software/release/15-2_2_e/configuration/guide/b_1522e_2960_2960c_2960s_2960sf_2960p_cg/m_1522e_layer2_etherchanl_2960_2960s_cg.html) for platform-specific behavior and compatibility.

## Defensive Layer 2 controls

Use a fresh lab with one DHCPv4 client on SW1 Fa0/1 in VLAN 10 and an approved DHCP service reached through SW1 Gi0/1. Confirm that the client can lease an address and reach its gateway before enabling controls. Port security limits source MAC use on an access port. DHCP snooping checks DHCP directions and can learn DHCP bindings. Dynamic ARP Inspection (DAI) uses trusted information such as those bindings to validate ARP. A trusted interface designation is specific to the control and the direction in which trusted traffic arrives.

| Command | IOS mode | Why you enter it |
| --- | --- | --- |
| `ip dhcp snooping` | Global configuration | Enable the DHCP snooping feature globally |
| `ip dhcp snooping vlan 10` | Global configuration | Apply snooping to the declared lab VLAN |
| `ip dhcp snooping trust` | Interface configuration | Accept server-side DHCP traffic arriving on the approved infrastructure ingress |
| `switchport port-security` | Access interface configuration | Enable source MAC limits on the client-facing port |
| `switchport port-security maximum 1` | Access interface configuration | Allow one source MAC in this single-PC lab |
| `switchport port-security violation restrict` | Access interface configuration | Drop violating source traffic and record violations without the shutdown mode behavior |
| `ip arp inspection vlan 10` | Global configuration | Enable DAI for VLAN 10 after checking validation data and topology |
| `ip arp inspection trust` | Interface configuration | Exempt approved upstream ARP from inspection on that ingress when the design calls for it |

Stage one consists of port security and DHCP snooping. Gi0/1 is the known approved ingress in this lab. Do not generalize the example to all trunks.

```text
enable
configure terminal
! Enable DHCP snooping only in the intended test VLAN.
ip dhcp snooping
ip dhcp snooping vlan 10
! Trust the upstream ingress facing approved DHCP infrastructure.
interface gigabitEthernet 0/1
 ip dhcp snooping trust
exit
! Leave the endpoint untrusted and enforce the expected MAC count.
interface fastEthernet 0/1
 switchport mode access
 switchport access vlan 10
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation restrict
end
```

Renew the legitimate client's lease and record the binding before applying stage two. A static-IP client may need an approved ARP ACL or other supported binding design rather than a DHCP entry. Check that before enabling DAI. For this declared lab role, the upstream router's ARP arrives on Gi0/1 from approved infrastructure. If the topology does not justify trust, omit that trust command and design a verified validation policy.

```text
configure terminal
! Mark approved upstream ARP ingress according to this lab's design.
interface gigabitEthernet 0/1
 ip arp inspection trust
exit
! Inspect ARP on the selected VLAN after the trust policy is in place.
ip arp inspection vlan 10
end
```

| Verify | Expected evidence |
| --- | --- |
| `show port-security interface fastEthernet 0/1` | Feature enabled, maximum 1, restrict mode, normal client traffic passes |
| `show ip dhcp snooping` | VLAN 10 is enabled and only intended infrastructure ingress is trusted |
| `show ip dhcp snooping binding` | Legitimate dynamic entry matches the client's IP, MAC, VLAN, and port |
| `show ip arp inspection vlan 10` | Inspection is enabled on the intended VLAN where supported |
| `show ip arp inspection statistics` | Legitimate traffic passes. Compare counters before and after the test rather than assuming every historical drop is related |
| Client renewal and local gateway ping | The allowed client can still lease and resolve the gateway after both stages |

If an approved endpoint loses connectivity, separate lease acquisition from ARP and IP reachability. Check whether the binding exists, whether the intended infrastructure ingress is on the right switch, and whether the DHCP infrastructure accepts the lab's relay or Option 82 behavior. Avoid trusting the client port just to make the symptom disappear. Some Packet Tracer images omit snooping details or DAI entirely. Mark unsupported enforcement and counters as **not verified**, even if ordinary ping succeeds.

## IPv4 and IPv6 Interfaces

Connect R1 G0/0 directly to R2 G0/0 in a disposable lab. On R2 use 192.0.2.2/30 and 2001:db8:1::2/64. Enable IPv6 routing on both devices before adding routed IPv6 LANs. Substitute actual interface names from your image. These are documentation addresses.

| Command | Mode | What it does |
| --- | --- | --- |
| `ipv6 unicast-routing` | Global config | Enables IPv6 forwarding on a supported router |
| `interface g0/0` | Global config | Selects the routed Ethernet interface |
| `ip address 192.0.2.1 255.255.255.252` | Interface config | Assigns R1 an IPv4 /30 address |
| `ipv6 address 2001:db8:1::1/64` | Interface config | Assigns a global IPv6 address and activates IPv6 on the interface |
| `no shutdown` | Interface config | Administratively enables the interface |
| `show ip interface brief` | Privileged EXEC | Shows IPv4 addresses and interface states |
| `show ipv6 interface brief` | Privileged EXEC | Shows IPv6 addresses and interface states |
| `ping 192.0.2.2` | Privileged EXEC | Tests IPv4 reachability to R2 |
| `ping ipv6 2001:db8:1::2` | Privileged EXEC | Tests IPv6 reachability to R2 on supported IOS images |

~~~text
! R1 global configuration
ipv6 unicast-routing
interface g0/0
 ! Add one address per protocol, then enable the link
 ip address 192.0.2.1 255.255.255.252
 ipv6 address 2001:db8:1::1/64
 no shutdown
~~~

Verify G0/0 is up/up and both configured addresses appear. Both peer pings should succeed after resolution. If administratively down appears, check configuration. If the physical interface is down, check cabling and the other endpoint.

## Static and Default Routing

Extend the previous pair with an isolated LAN on each G0/1. R1 owns 10.10.10.0/24 and 2001:db8:10::/64. R2 owns 10.20.20.0/24 and 2001:db8:20::/64. Assign each LAN interface a usable gateway and set that as the attached client's default gateway.

| Command | Mode | What it does |
| --- | --- | --- |
| `ip route 10.20.20.0 255.255.255.0 192.0.2.2` | Global config | Installs an IPv4 route to the far LAN through R2 |
| `ipv6 route 2001:db8:20::/64 2001:db8:1::2` | Global config | Installs the corresponding IPv6 route |
| `ip route 0.0.0.0 0.0.0.0 192.0.2.2` | Global config | Points otherwise unmatched IPv4 destinations toward R2 |
| `ipv6 route ::/0 2001:db8:1::2` | Global config | Points otherwise unmatched IPv6 destinations toward R2 |
| `show ip route` | Privileged EXEC | Shows active IPv4 routes and a candidate default as applicable |
| `show ipv6 route` | Privileged EXEC | Shows active IPv6 routes |

~~~text
! On R1 use specific routes first
ip route 10.20.20.0 255.255.255.0 192.0.2.2
ipv6 route 2001:db8:20::/64 2001:db8:1::2
! Optional R1 defaults for a designated lab exit, not reciprocal defaults
ip route 0.0.0.0 0.0.0.0 192.0.2.2
ipv6 route ::/0 2001:db8:1::2
~~~

On R2, enter the return routes in its own configuration session. Do not paste these into R1.

~~~text
! Point the return path to R1.
ip route 10.10.10.0 255.255.255.0 192.0.2.1
ipv6 route 2001:db8:10::/64 2001:db8:1::1
~~~

Verify the specific LAN routes are marked S. If the optional defaults are installed, look for 0.0.0.0/0 and ::/0. A matching longer prefix takes precedence over either default. Test both directions between hosts. A route entry alone does not prove end-to-end reachability.

## OSPFv2 and OSPFv3

Use a new copy of the same two-router topology. Remove the static routes from both routers so they do not hide the OSPF results. The IPv6 example uses classic IOS syntax, not the separate IOS XE OSPFv3 address-family syntax.

| Command | Mode | What it does |
| --- | --- | --- |
| `router ospf 10` | Global config | Starts the IPv4 OSPF process |
| `router-id 1.1.1.1` | OSPF router config | Sets an explicit unique 32-bit router ID |
| `passive-interface g0/1` | OSPF router config | Advertises an enabled LAN without forming adjacencies there |
| `network 192.0.2.0 0.0.0.3 area 0` | IPv4 OSPF router config | Matches transit IPv4 interfaces into area 0 |
| `network 10.10.10.0 0.0.0.255 area 0` | IPv4 OSPF router config | Matches the local LAN interface into area 0 |
| `ipv6 router ospf 20` | Global config, classic IOS | Starts OSPFv3 for IPv6 |
| `ipv6 ospf 20 area 0` | Interface config, classic IOS | Enables OSPFv3 on the selected interface |
| `show ip ospf neighbor` | Privileged EXEC | Checks OSPFv2 adjacency |
| `show ipv6 ospf neighbor` | Privileged EXEC, classic IOS | Checks OSPFv3 adjacency |
| `show ip route ospf` | Privileged EXEC | Shows installed IPv4 OSPF routes |
| `show ipv6 route ospf` | Privileged EXEC | Shows installed IPv6 OSPF routes |

~~~text
! R1 process and interface selection
router ospf 10
 router-id 1.1.1.1
 passive-interface g0/1
 network 192.0.2.0 0.0.0.3 area 0
 network 10.10.10.0 0.0.0.255 area 0
exit
! Classic IOS IPv6 OSPF syntax
ipv6 router ospf 20
 router-id 1.1.1.1
 passive-interface g0/1
exit
interface g0/0
 ipv6 ospf 20 area 0
exit
interface g0/1
 ipv6 ospf 20 area 0
~~~

On R2 use router ID 2.2.2.2 in both processes, its own IPv4 LAN network, and the same area on corresponding links. Expect FULL on the two-router transit and an O route to the remote LAN for each protocol. The IPv6 next hop can appear as a link-local address. Verify reachability after confirming the return route. If the IOS image uses different syntax, consult the [Cisco IPv6 command reference](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipv6/command/ipv6-cr-book/ipv6-i4.html) or the [IOS XE OSPFv3 address-family guide](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_ip6-route-ospfv3-add-fam-xe.html).

## DHCP and First-Hop Redundancy

Connect two routers and a client through an isolated switch. Configure G0/0 as 10.60.10.2/24 on R1 and 10.60.10.3/24 on R2. R1 supplies a DHCP pool for this exercise. The client uses shared gateway 10.60.10.1. DHCP redundancy is separate and is not configured here.

| Command | Mode | What it does |
| --- | --- | --- |
| `ip dhcp excluded-address 10.60.10.1 10.60.10.20` | Global config | Reserves the gateway and infrastructure addresses |
| `ip dhcp pool LAB` | Global config | Opens the DHCP pool |
| `network 10.60.10.0 255.255.255.0` | DHCP pool config | Selects the client subnet |
| `default-router 10.60.10.1` | DHCP pool config | Advertises the shared client gateway |
| `ip helper-address 10.70.0.50` | Client LAN interface config | Relays DHCP to a remote authorized server in the separate relay variant |
| `standby 10 ip 10.60.10.1` | Interface config | Sets the HSRP group virtual IPv4 address |
| `standby 10 priority 110` | Interface config | Prefers R1 over a peer using priority 100 |
| `standby 10 preempt` | Interface config | Lets the higher-priority router reclaim the Active role |
| `show standby brief` | Privileged EXEC | Checks HSRP roles and virtual IP |
| `show ip dhcp binding` | Privileged EXEC on DHCP server | Checks assigned leases |

~~~text
! On R1 only, reserve addresses and offer the virtual gateway
ip dhcp excluded-address 10.60.10.1 10.60.10.20
ip dhcp pool LAB
 network 10.60.10.0 255.255.255.0
 default-router 10.60.10.1
exit
! On R1, prefer this gateway
interface g0/0
 standby 10 ip 10.60.10.1
 standby 10 priority 110
 standby 10 preempt
! On R2 G0/0 use the same standby group and virtual IP
! Keep R2 priority at 100 and configure its physical address separately
~~~

Expect a client lease outside the exclusion range with gateway 10.60.10.1, R1 Active and R2 Standby. With a lease in place, shut R1's lab LAN port and verify that R2 becomes Active and connectivity to the virtual gateway returns. This does not prove new leases are issued after R1 fails. For relaying, use a separate copy with a reachable server and a scope for 10.60.10.0/24, then configure the helper on the client-facing gateway. Verify the reply path to that subnet and stop the local pool for the separate test.

Reference: [Cisco first-hop redundancy configuration guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipapp_fhrp/configuration/xe-16-6/fhp-xe-16-6-book.pdf).

## IPv4 ACLs and NAT/PAT

Use a lab edge with G0/0 at 10.80.10.1/24 and G0/1 at 203.0.113.2/30. Connect a test server at 203.0.113.1/30 and a client at 10.80.10.10/24 using the edge as gateway. Enable a test HTTP page on the server. This is a closed lab, not an Internet connection.

| Command | Mode | What it does |
| --- | --- | --- |
| `ip access-list extended LAB-WEB` | Global config | Creates the IPv4 filter |
| `permit tcp host 10.80.10.10 host 203.0.113.1 eq 80` | Extended ACL config | Permits the designated client's HTTP request |
| `deny ip any host 203.0.113.1` | Extended ACL config | Blocks other traffic to that server after the permitted exception |
| `permit ip any any` | Extended ACL config | Permits unmatched traffic not directed at the lab server |
| `ip access-group LAB-WEB in` | Inside interface config | Applies the filter as packets arrive from the client |
| `access-list 10 permit 10.80.10.0 0.0.0.255` | Global config | Selects inside source addresses for translation, not packet filtering |
| `ip nat inside` | Inside interface config | Identifies the inside interface |
| `ip nat outside` | Outside interface config | Identifies the outside interface |
| `ip nat inside source list 10 interface g0/1 overload` | Global config | Translates selected flows to the outside interface address with PAT |
| `show access-lists LAB-WEB` | Privileged EXEC | Shows filter entries and counters when modeled |
| `show ip nat translations` | Privileged EXEC | Shows active translations |
| `show ip nat statistics` | Privileged EXEC | Shows translation statistics and interface roles |

~~~text
! Global config, keep the filter separate from the translation selector
ip access-list extended LAB-WEB
 permit tcp host 10.80.10.10 host 203.0.113.1 eq 80
 deny ip any host 203.0.113.1
 permit ip any any
exit
access-list 10 permit 10.80.10.0 0.0.0.255
interface g0/0
 ip access-group LAB-WEB in
 ip nat inside
exit
interface g0/1
 ip nat outside
exit
ip nat inside source list 10 interface g0/1 overload
~~~

First confirm HTTP worked before applying the filter. Then the .10 client should open the page, while another configured client from the same subnet should fail to reach that server. A ping is not an HTTP permit test. During a successful request, look for an inside local address of 10.80.10.10 and an inside global address of 203.0.113.2 in NAT output. The ACL counters should identify the permitted and denied requests where supported. NAT overload does not replace the ACL or routing. For a separate PAT concurrency check, temporarily authorize a second lab client for HTTP, start overlapping requests and compare both translation tuples.

Reference: [Cisco IOS XE address translation guide](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-addressing/ip-addressing/m_iadnat-cgn.html).

## WAN links and tunnel verification

| Command | Mode | What it does |
| --- | --- | --- |
| `interface Serial0/0/0` | Global | Select a serial interface on a router with a compatible lab module. |
| `encapsulation ppp` | Interface | Select Point-to-Point Protocol framing. Both ends must agree. |
| `ip address 192.0.2.1 255.255.255.252` | Interface | Assign one endpoint of a /30 example link. |
| `show interfaces serial 0/0/0` | Privileged EXEC | Check line/protocol state and encapsulation. |
| `show controllers serial 0/0/0` | Privileged EXEC | Check serial hardware and DCE/DTE role where supported. |
| `show crypto ikev2 sa` | Privileged EXEC | Inspect IKEv2 negotiation state on an existing authorized VPN. |
| `show crypto ipsec sa` | Privileged EXEC | Inspect IPsec security associations and packet counters. |

### Example: create a point-to-point serial link

This legacy lab requires a router image with serial interfaces. Call the endpoints R1 and R2. If the simulator uses a DCE adapter, set its required clocking on the correct side according to the lab device documentation.

```ios
configure terminal
interface Serial0/0/0
 ! Configure PPP on both sides of the same serial link.
 encapsulation ppp
 ! R2 uses 192.0.2.2 with the same mask.
 ip address 192.0.2.1 255.255.255.252
 no shutdown
end
show interfaces serial 0/0/0
ping 192.0.2.2
```

Expect an up/up interface with PPP encapsulation and an Echo Reply. These checks prove the link and its assigned IPv4 path, not a tunnel or an encrypted session. For an existing VPN, compare IKE state and IPsec counters during approved test traffic.

## Quality of Service

| Command | Mode | What it does |
| --- | --- | --- |
| `class-map match-any LAB-VOICE` | Global | Create a class that accepts any listed match criterion. |
| `match dscp ef` | Class map | Match packets marked Expedited Forwarding. |
| `policy-map LAB-WAN` | Global | Create a policy for the lab WAN output. |
| `class LAB-VOICE` | Policy map | Open the action section for the selected class. |
| `priority percent 10` | Policy class | Request a strict-priority class with the specified bandwidth percentage where supported. |
| `service-policy output LAB-WAN` | Interface | Attach the policy to outbound traffic. |
| `show policy-map interface GigabitEthernet0/1` | Privileged EXEC | Verify the attachment and read class counters. |

### Example: attach and verify a voice policy

Use a lab router with support for the Modular Quality of Service CLI and priority percentage on the selected egress interface. The example classifies already marked, authorized traffic. It does not decide whether an arbitrary sender can be trusted to mark its own packets.

```ios
configure terminal
! Classify packets by their existing DSCP marking.
class-map match-any LAB-VOICE
 match dscp ef
exit
! Give this class priority on the lab egress, leaving other traffic in the default class.
policy-map LAB-WAN
 class LAB-VOICE
  priority percent 10
 exit
exit
interface GigabitEthernet0/1
 ! Apply in the transmit direction, not on the wrong interface or direction.
 service-policy output LAB-WAN
end
show policy-map interface GigabitEthernet0/1
```

Look for the output service policy and an increasing class counter with matching traffic. A policy name in the running configuration does not prove it is attached or receiving any matching packets. [Cisco QoS command reference](https://www.cisco.com/c/en/us/td/docs/ios/qos/command/reference/qos_book/qos_s1.html)

## Monitoring and Neighbor Discovery

CDP and LLDP describe adjacent Layer 2 devices, not an entire routed path. NTP aligns clocks. Syslog records events, while SNMP can report current state and send notifications.

| IOS command | Mode | Why and how to verify |
|---|---|---|
| `cdp run` | Global config | Enables Cisco neighbor discovery. |
| `no cdp enable` | Interface config | Disables CDP on a link where policy prohibits it. |
| `show cdp neighbors detail` | Privileged EXEC | Compare the local interface, peer identity and peer port against your cable plan. |
| `lldp run` | Global config | Enables LLDP where supported. |
| `no lldp transmit` | Interface config | Stops advertising local LLDP information on that link. |
| `no lldp receive` | Interface config | Stops processing inbound LLDP on that link. |
| `show lldp neighbors detail` | Privileged EXEC | Confirm the expected chassis ID and remote port. |
| `ntp server 192.0.2.51` | Global config | Identifies a reachable lab time source. |
| `show ntp associations` | Privileged EXEC | Check which source was selected, typically marked with an asterisk on IOS. A listed peer is not enough. |
| `show clock detail` | Privileged EXEC | Compare time, time zone and source with the collector. |
| `service timestamps log datetime msec` | Global config | Adds date and millisecond precision to log entries. |
| `logging host 192.0.2.50` | Global config | Sends events to a prepared lab collector. Check its listener and transport. |
| `show logging` | Privileged EXEC | Compare the local event with the collector record. Local logging does not prove delivery. |
| `snmp-server view LAB-READ system included` | Global config | Defines an example view limited to the system subtree. |
| `snmp-server group LAB-MON v3 priv read LAB-READ` | Global config | Requires authenticated and encrypted SNMPv3 access and assigns a read view. |
| `show snmp group` | Privileged EXEC | Verify the group security model and read view. |
| `show snmp user` | Privileged EXEC | Verify the provisioned user and group without publishing credentials. |

```ios
configure terminal
! The lab collector and time source must be reachable.
ntp server 192.0.2.51
service timestamps log datetime msec
logging host 192.0.2.50
! Limit the monitoring example to a read-only view.
snmp-server view LAB-READ system included
snmp-server group LAB-MON v3 priv read LAB-READ
end
show ntp associations
show logging
show snmp group
```

Provision the SNMPv3 user privately with approved image-supported algorithms and management-source restrictions. Poll a permitted object such as system uptime. Generate one ordinary link-state event on an unused lab port and compare the local and collector timestamps.

[Official IOS XE network management guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/netmgmt/configuration/xe-17/nm-xe-17-book.html)

## Wireless LANs

Use a supported Catalyst 9800 IOS XE controller and registered lab AP. The commands and configuration model below are not Packet Tracer or legacy AireOS instructions. Simulator capabilities vary.

| Catalyst 9800 command | Mode | Why and how to verify |
|---|---|---|
| `show ap summary` | Privileged EXEC | Find the registered lab AP. |
| `show wlan summary` | Privileged EXEC | Confirm the intended WLAN and SSID are enabled. |
| `show wireless tag policy summary` | Privileged EXEC | Check that the intended policy tag exists. AP assignment is a separate check. |
| `show wireless client summary` | Privileged EXEC | Check that the lab client appears on the expected WLAN and AP. |
| `show wireless client mac-address 0200.0000.0010 detail` | Privileged EXEC | Replace the invented address with the authorized client's current MAC. Compare association, policy, and IP information. |

### Build one WLAN in the controller GUI

1. Create a WLAN profile with a test SSID, a free WLAN ID, and the lab's approved WPA2 or WPA3 security. Enter credentials privately if the lab requires them.
2. Create a policy profile with the correct client VLAN and switching model. For central switching, confirm that the client VLAN is reachable where the controller forwards it. FlexConnect local switching uses different prerequisites.
3. Map the WLAN to the policy profile inside a policy tag. Assign that tag only to the designated lab AP.
4. Join from an authorized test client. Verify association, addressing, and an approved application separately. A connected client without a valid address may still point to a VLAN or DHCP problem.

Run this after creating the WLAN and joining the authorized test client:

```ios
! Confirm the AP actually joined the controller.
show ap summary
! Check the WLAN state and configured policy tag.
show wlan summary
show wireless tag policy summary
! Verify the test client association, then confirm its address and application access.
show wireless client summary
```

[Catalyst 9800 configuration model](https://www.cisco.com/c/en/us/support/docs/wireless/catalyst-9800-series-wireless-controllers/213911-understand-catalyst-9800-wireless-contro.html) and [verification commands](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/config-guide/newconfigmodel/b_catalyst-9800-configuration-model/m_validating_configuration.html).

## Network Automation

Use an approved management segment and read-only account. Service enablement changes device configuration. The host examples only read a model that is available on the prepared IOS XE device.

| Command | Mode | Why and how to verify |
|---|---|---|
| `netconf-yang` | Global config | Enables NETCONF on a supported image. Restrict reachability to authorized management hosts. |
| `ip http secure-server` | Global config | Enables the HTTPS service where supported. Configure the correct trusted certificate. |
| `restconf` | Global config | Enables RESTCONF after HTTPS is prepared. |
| `show netconf-yang sessions` | Privileged EXEC | Confirms the expected NETCONF session while a client is connected. |
| `show netconf-yang statistics` | Privileged EXEC | Compare counters before and after a read-only RPC. |
| `show ip http server status` | Privileged EXEC | Checks HTTPS state. It does not prove that a YANG resource is available. |
| `ssh -p 830 -s lab-reader@router.example.test netconf` | Host shell | Opens the NETCONF SSH subsystem. Verify server identity and use a NETCONF-aware client to send correctly framed RPCs. |
| `curl --cacert lab-ca.pem --user lab-reader --header "Accept: application/yang-data+json" https://router.example.test/restconf/data/ietf-interfaces:interfaces` | Host shell | Makes a GET and prompts for the password privately. Use the actual approved hostname and CA. |

### Example: prepare an isolated NETCONF lab

Begin with an approved management network, authenticated read-only access, and a reachable IOS XE router. Enable the server only on the isolated exercise. For RESTCONF, use a controller or IOS XE device with HTTPS, a trusted certificate, and an approved read-only API account already prepared.

```ios
configure terminal
! Start NETCONF on the isolated model-driven management lab device.
netconf-yang
end
! Run this while the management client is connected.
show netconf-yang sessions
```

NETCONF exchanges capabilities in hello messages. After verifying support for the interface model, send this example read-only payload through a NETCONF client. XML framing is not manual IOS CLI input.

```xml
<rpc message-id="104" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <get>
    <filter type="subtree">
      <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"/>
    </filter>
  </get>
</rpc>
```

A useful NETCONF result matches the message ID and returns the requested data. A useful RESTCONF result reports HTTP success and the expected modeled data. Authentication, authorization and model support fail for different reasons. Do not disable host or certificate verification, or publish credentials and full configuration responses.

[Cisco IOS XE NETCONF](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/1716/b_1716_programmability_cg/netconf-protocol.html) and [Cisco IOS XE RESTCONF](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/26x/26x-programmability-cg/restconf_protocol.html).

## Troubleshooting and Evidence

Pick one reproducible failure and one known-good control. Collect read-only evidence first. Change only one confirmed variable in the approved lab and repeat the same checks.

| Command | Mode | Why and how to verify |
|---|---|---|
| `show interfaces gigabitEthernet0/1` | Privileged EXEC | Check link and line protocol. Compare error counters at two points in time. |
| `show ip interface brief` | Privileged EXEC | Verify intended IP addresses and interface states. |
| `show interfaces trunk` | Privileged EXEC | Check that the intended VLAN is carried and forwarding on a switch trunk. |
| `show spanning-tree vlan 20` | Privileged EXEC | Compare root and port roles to the VLAN design. |
| `show etherchannel summary` | Privileged EXEC | Check which members actually joined the bundle. |
| `show ip route 198.51.100.10` | Privileged EXEC | Check matched destination prefix and next hop, then check the reverse path independently. |
| `show ip arp` | Privileged EXEC | Confirm next-hop IPv4-to-MAC mapping after normal traffic. |
| `show ipv6 neighbors` | Privileged EXEC | Check IPv6 next-hop link-layer entries and state. |
| `show ip access-lists` | Privileged EXEC | Compare first-match order and available counters against an approved flow. |
| `ping 198.51.100.10` | Privileged EXEC | Checks ICMP reachability, not DNS or application health. Router and client source addresses can differ. |
| `traceroute 198.51.100.10` | Privileged EXEC | Observe replies from some hops. A missing reply does not alone prove forwarding failure. |
| `show logging` | Privileged EXEC | Look for relevant events around the reported time and verify clock accuracy first. |

### Example: build a repeatable troubleshooting check

Use a test server at 198.51.100.10 in a routed lab. First record the good state. If the check later fails, use the same source and destination and compare the two sets of evidence.

```ios
! Verify that the expected physical connection is up before troubleshooting routing.
show interfaces gigabitEthernet0/1
! Record the route's prefix and next hop.
show ip route 198.51.100.10
! Test from the router, then repeat the application check from the client.
ping 198.51.100.10
```

If a client can reach the same application by IP but not by name, check its resolver and the returned address before changing routing. Record source, destination, expected and actual state, the smallest correction, and the retest result. Redact confidential addresses or identifiers from any public report.

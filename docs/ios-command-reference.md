# Cisco IOS command reference

IOS usually shows `>` for user EXEC, `#` for privileged EXEC, `(config)#` for global configuration, and a more specific prompt for a submode. Complete command support depends on platform and version. Use `?` on the device to check syntax. Do not paste a lab configuration into an existing network.

## Navigation and working configuration

| Command | Where | What it does |
| --- | --- | --- |
| `enable` | User EXEC | Requests privileged EXEC |
| `configure terminal` | Privileged EXEC | Opens global configuration |
| `interface GigabitEthernet0/0` | Global | Selects an interface |
| `exit`, `end` | Configuration | Leave the current mode or return to privileged EXEC |
| `show running-config` | Privileged EXEC | Shows current active configuration |
| `show startup-config` | Privileged EXEC | Shows the configuration used at the next start |
| `copy running-config startup-config` | Privileged EXEC | Saves changes for the next start, with approval |

## Switching

| Task | Configure | Verify |
| --- | --- | --- |
| VLAN 10 | `vlan 10`, then `name USERS` | `show vlan brief` |
| Member port | `switchport mode access`, `switchport access vlan 10` | `show interfaces <port> switchport` |
| Trunk | `switchport mode trunk`, `switchport trunk allowed vlan 10,20` | `show interfaces trunk` |
| STP | Choose a root deliberately for the assigned VLAN and platform | `show spanning-tree vlan 10` |
| LACP | `channel-group 1 mode active` on compatible member ports | `show etherchannel summary` |
| MAC table | No change required | `show mac address-table` |

A trunk port may not appear in the access-port column of `show vlan brief`. Confirm the operational trunk and allowed VLAN list separately.

## Routing and addressing

| Task | Configure | Verify |
| --- | --- | --- |
| IPv4 interface | `ip address 192.0.2.1 255.255.255.0`, `no shutdown` in the empty lab | `show ip interface brief` |
| IPv6 interface | `ipv6 address 2001:db8:10::1/64`. Enable forwarding on a router with `ipv6 unicast-routing` | `show ipv6 interface brief`, `show ipv6 neighbors` |
| IPv4 route | `ip route 198.51.100.0 255.255.255.0 192.0.2.2` | `show ip route 198.51.100.0` |
| IPv6 route | `ipv6 route 2001:db8:20::/64 2001:db8:10::2` | `show ipv6 route` |
| OSPFv2 | `router ospf 1`, select lab interfaces with an area 0 statement | `show ip ospf neighbor`, `show ip route ospf` |
| DHCPv4 relay | `ip helper-address 192.0.2.2` on the client-facing interface | `show ip dhcp binding` on the server |
| NAT overload | Mark lab inside/outside interfaces and select translated source traffic | `show ip nat translations`, `show ip nat statistics` |

An OSPF neighbor reaching FULL is not proof that the remote prefix is usable. Check installation, forwarding, and the return path separately.

## Management and troubleshooting

| Command | What you learn |
| --- | --- |
| `show version`, `show inventory` | Platform and software identity |
| `show interfaces`, `show interfaces status` | Port state, counters, speed, and duplex where supported |
| `show arp`, `show ipv6 neighbors` | Neighbor resolution for the respective address family |
| `show access-lists` | ACL rule order and counters |
| `show cdp neighbors detail`, `show lldp neighbors` | Directly attached neighbors when discovery is configured |
| `show logging` | Recent local log messages |
| `ping <lab-address>` | ICMP reachability to one test address |
| `traceroute <lab-address>` | Route clues for a test destination, subject to filtering |

Read [real equipment procedures](real-equipment.md) before using an assigned hardware console. For short command reminders, use the [quick reference](cli-reference.md). All numeric examples above are for isolated labs.

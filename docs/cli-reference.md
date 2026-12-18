# IOS command reference

Check the device name, port number, and addressing plan before you change a lab configuration. Do not apply lab commands to production devices or systems you do not have permission to manage.

| Check | Command | What to look for |
| --- | --- | --- |
| Configuration | `show running-config` | Settings in the relevant interface or configuration section |
| IPv4 interfaces | `show ip interface brief` | Address, Status, and Protocol |
| IPv6 interfaces | `show ipv6 interface brief` | Addresses and interface state |
| VLANs | `show vlan brief` | VLAN IDs and access ports |
| Trunks | `show interfaces trunk` | Trunk state and allowed VLANs |
| STP | `show spanning-tree vlan 10` | Root bridge, port roles, and port states |
| EtherChannel | `show etherchannel summary` | Port-channel and member status |
| IPv4 routes | `show ip route` | Prefix, route source, and next hop |
| IPv6 routes | `show ipv6 route` | Expected prefix and next hop |
| OSPF neighbors | `show ip ospf neighbor` | Adjacency state for the expected neighbor |
| ACLs | `show access-lists` | Rule order and match counters |
| DHCP | `show ip dhcp binding` | Active address bindings |
| NAT | `show ip nat translations` | Translation entries after test traffic |

## Troubleshoot in five steps

1. Identify the source, destination, and service that fail.
2. Check cabling, interface states, and addressing. Do not start by rewriting routes.
3. Check VLANs, trunks, and the path to the nearest gateway. Inspect ARP for IPv4 or Neighbor Discovery for IPv6.
4. Check both forward and return routes. Watch for different masks and ACL directions. A successful ping does not verify HTTP.
5. Change one setting and repeat the same test. Record what you expected and what actually happened before and after the change.

The built-in trainer models configuration as text. Run the other commands in Packet Tracer or in an authorized lab.

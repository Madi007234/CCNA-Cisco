# Library Link - Packet Tracer practice

Build the topology from scratch and save your work as a regular Packet Tracer file. This task does not include a starter file or hidden grading. All addresses and device names are for the lab only.

Library staff and guest kiosks are on separate VLANs, but both need access to a training server in another building. Build the network, configure routing, and verify that traffic can travel in both directions.

### Devices and cabling

Use two Cisco 1941 routers, one Catalyst 2960 switch, two PC-PT hosts, and one Server-PT host.

| From | To | Purpose |
| --- | --- | --- |
| STAFF-PC Fa0 | LIB-SW Fa0/1 | VLAN 11 access port |
| KIOSK-PC Fa0 | LIB-SW Fa0/2 | VLAN 22 access port |
| LIB-SW Gi0/1 | LIB-RTR Gi0/0 | Trunk for VLANs 11 and 22 |
| LIB-RTR Gi0/1 | SRV-RTR Gi0/0 | Routed link |
| SRV-RTR Gi0/1 | LIB-SERVER Fa0 | Server subnet |

### Address plan

| Segment | Subnet | Addresses |
| --- | --- | --- |
| Staff | 10.44.11.0/24 | Gateway 10.44.11.1, STAFF-PC 10.44.11.10 |
| Kiosks | 10.44.22.0/24 | Gateway 10.44.22.1, KIOSK-PC 10.44.22.10 |
| Router-to-router link | 10.44.255.0/30 | LIB-RTR 10.44.255.1, SRV-RTR 10.44.255.2 |
| Server | 10.44.99.0/24 | Gateway 10.44.99.1, LIB-SERVER 10.44.99.10 |

### Configure and verify

1. Create VLANs 11 and 22, assign the access ports, and allow only those two VLANs on the trunk.
2. Configure one subinterface on LIB-RTR for each VLAN. No domain name or DNS configuration is needed.
3. Add a static route to the server subnet on LIB-RTR and return routes to both VLANs on SRV-RTR. Use the adjacent router's transit address as the next hop.
4. Ping each PC's gateway, ping the server from both PCs, and ping both PCs from the server. Check `show vlan brief`, `show interfaces trunk`, `show ip interface brief`, and `show ip route` on the relevant devices.
5. To practice troubleshooting, temporarily remove one return route from SRV-RTR. Verify that the PC in that VLAN can still reach its gateway but can no longer reach the server. Restore the route and retest both PCs.

| Symptom | First things to check |
| --- | --- |
| Only one PC cannot reach its gateway | Access port, subinterface VLAN tag, PC address and mask |
| Neither gateway responds | Status of LIB-RTR Gi0/0 and the trunk's allowed VLAN list |
| The gateway responds, but only one VLAN cannot reach the server | Return route and destination mask on SRV-RTR |
| The adjacent router does not respond | Transit link addresses, masks, and interface status |

### Practice rubric

| Criterion | Points |
| --- | ---: |
| Devices, names, cabling, and link status | 10 |
| VLANs, access ports, and restricted trunk | 20 |
| IPv4 addresses and correct subinterface tags | 20 |
| Three static routes and correct next hops | 25 |
| Bidirectional checks and recovery after removing a route | 25 |
| **Total** | **100** |

Before you start, review the [VLAN and trunk lab](../labs/vlan-etherchannel/README.md) and the [routing lab](../labs/ospf-static-default/README.md).

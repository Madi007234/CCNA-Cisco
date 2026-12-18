# Cisco Packet Tracer practice and final assessment

Build both topologies from scratch and save your work as a regular Packet Tracer file. No starter `.pkt` or `.pka` files or hidden grading are provided. The device names and address ranges below are for the lab only.

## Practice: Library Link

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

## Final assessment: Campus Access

A training center connects two switches using an aggregated link. Staff and guest PCs obtain IPv4 addresses through DHCP, and the routers exchange routes to the service network through OSPF. Guests can ping the server but cannot open its HTTP page. Staff retain HTTP access.

### Devices and cabling

Use two Cisco 1941 routers, two Catalyst 2960 switches, two PC-PT hosts, and one Server-PT host.

| From | To | Purpose |
| --- | --- | --- |
| STAFF-PC Fa0 | SW-A Fa0/2 | VLAN 15 access port |
| GUEST-PC Fa0 | SW-B Fa0/2 | VLAN 25 access port |
| SW-A Fa0/23 | SW-B Fa0/23 | First LACP member |
| SW-A Fa0/24 | SW-B Fa0/24 | Second LACP member |
| SW-A Gi0/1 | GW-RTR Gi0/0 | Trunk for VLANs 15 and 25 |
| GW-RTR Gi0/1 | EDGE-RTR Gi0/0 | OSPF area 0 link |
| EDGE-RTR Gi0/1 | WEB-SRV Fa0 | Server subnet |

### Address plan

| Segment | IPv4 | IPv6 |
| --- | --- | --- |
| VLAN 15, STAFF | 10.55.15.0/24, gateway 10.55.15.1, PC via DHCP | Gateway 2001:db8:55:15::1/64, PC 2001:db8:55:15::10/64 |
| VLAN 25, GUEST | 10.55.25.0/24, gateway 10.55.25.1, PC via DHCP | Gateway 2001:db8:55:25::1/64, PC 2001:db8:55:25::10/64 |
| Transit | 10.55.254.0/30, GW-RTR .1, EDGE-RTR .2 | Not used |
| Server | 10.55.90.0/24, gateway 10.55.90.1, WEB-SRV 10.55.90.10 | Not used |

### Configure the network

1. Create both VLANs on both switches. Build LACP Port-channel 1 from two links with matching settings. Allow VLANs 15 and 25 on both trunks.
2. Configure two subinterfaces on GW-RTR. Create two DHCP pools, each with its own gateway. Exclude addresses `.1` through `.20` from each pool. Configure IPv6 manually on the subinterfaces and PCs. Enable IPv6 forwarding on GW-RTR.
3. Configure OSPFv2 process 1 in area 0 between GW-RTR and EDGE-RTR. Advertise both VLAN subnets and the server subnet. Make the PC-facing and server-facing interfaces passive so they do not send OSPF hellos. No default route or Internet connection is needed.
4. Enable HTTP on WEB-SRV. Create a named extended IPv4 ACL that denies only guest TCP/80 traffic to WEB-SRV, then permits all other IPv4 traffic. Apply it in the `out` direction on EDGE-RTR Gi0/1. This is an HTTP rule for the lab's IPv4 topology, not a policy for all traffic or for IPv6.
5. Save the topology as `Campus-Access.pkt`. Submit a short test table with the source, action, expected result, and actual result for each check.

### Verification matrix

| Check | Expected result |
| --- | --- |
| `show etherchannel summary` on SW-A and SW-B | One operational Layer 2 Port-channel with both links bundled |
| `show interfaces trunk` on SW-A | VLANs 15 and 25 are allowed on the Port-channel and on the link to GW-RTR |
| `show ip dhcp binding` on GW-RTR | Each PC has a lease outside the excluded range |
| `show ip ospf neighbor` on both routers | One adjacency in FULL state |
| `show ip route` on both routers | GW-RTR knows the server subnet, and EDGE-RTR knows both user subnets |
| Ping WEB-SRV over IPv4 from STAFF-PC and GUEST-PC | Both pings succeed |
| Open `http://10.55.90.10` from both PCs | STAFF-PC can load the page, but GUEST-PC cannot |
| Ping GUEST-PC over IPv6 from STAFF-PC | The ping succeeds through GW-RTR |
| Temporarily disconnect one LACP member and ping WEB-SRV from GUEST-PC | The ping succeeds after convergence. Reconnect the member when finished |

### Troubleshooting

- **A PC receives an IPv4 address from the wrong pool:** Check its access port, VLAN assignment, and the router's subinterface tag.
- **The OSPF neighbor does not appear:** Check the transit interfaces, `/30` masks, area number, and whether a transit interface was made passive.
- **Ping works, but even STAFF-PC cannot load HTTP:** Check that HTTP is enabled on WEB-SRV and that the ACL permits the remaining IPv4 traffic after the deny rule.
- **GUEST-PC can load HTTP:** Check the ACL order, application direction, and destination match for TCP port 80.
- **IPv4 works, but the PCs cannot reach each other over IPv6:** Check prefixes, gateways, and IPv6 forwarding on GW-RTR.
- **Disconnecting one member breaks connectivity:** The other link may not have joined the LACP bundle. Compare the settings on the physical ports and Port-channel at both ends.

### Final assessment rubric

| Criterion | Points |
| --- | ---: |
| Correct topology, device names, and active interfaces | 10 |
| Access ports, trunks, and a working two-link LACP bundle | 15 |
| IPv4 and IPv6 subinterface and gateway settings | 15 |
| Two working DHCP pools with correct exclusions | 15 |
| OSPF adjacency, advertisements, passive interfaces, and routes | 15 |
| ACL in the correct location and direction, with the specified HTTP behavior | 10 |
| Verification matrix, including denied guest HTTP and operation with one LACP member down | 10 |
| The `.pkt` opens and the verification table records actual results | 10 |
| **Total** | **100** |

See the [DHCP and routing capstone](../labs/campus-capstone/README.md), the [IPv4 ACL lab](../labs/ipv4-acl/README.md), and the [dual-stack lab](../labs/router-dual-stack/README.md). If your Packet Tracer model uses different interface names, record the actual ports in your cabling table. The repository's text configuration checker does not grade these `.pkt` assignments. Assess the results you observe in the simulator.

# Lab: four-segment campus workshop

This English public adaptation of the INF 313 practical lab uses a fresh address plan. It is suitable for a standalone Packet Tracer file or a supervised, isolated teaching rack. Do not connect it to a campus or production network.

| Role | Port | VLAN | IPv4 network | IPv6 prefix |
| --- | --- | --- | --- | --- |
| Learner PC | S1 Fa0/1 | 10 | 10.70.10.0/24 | 2001:db8:70:10::/64 |
| Staff PC | S1 Fa0/2 | 20 | 10.70.20.0/24 | 2001:db8:70:20::/64 |
| Operations PC | S2 Fa0/1 | 30 | 10.70.30.0/24 | 2001:db8:70:30::/64 |
| Local web service | S2 Fa0/2 | 40 | 10.70.40.0/24 | 2001:db8:70:40::/64 |

Connect S1 Fa0/24 to S2 Fa0/23 and S2 Fa0/24 to R1 G0/0. Those links are trunks. Use `.1` and `::1` for gateways, and reserve `.10` and `::10` on VLAN 40 for the server.

## Tasks

1. Create all four VLANs on both switches, assign the listed access ports, and permit VLANs 10, 20, 30 and 40 over both trunks.
2. Use Router-on-a-Stick on R1. Each subinterface needs the matching dot1q tag and its own IPv4 and IPv6 gateway. Bring the parent interface up.
3. Provide DHCPv4 to the learner VLAN. Reserve the gateway and infrastructure addresses. Configure the web server manually. If using Packet Tracer, use the Server device's HTTP service.
4. Verify IPv4 and IPv6 independently. Open the local HTTP page using the IPv4 address. Use Packet Tracer Simulation mode or a permitted capture of your own lab traffic to distinguish ARP, IPv6 neighbor discovery, TCP setup, and the application exchange. Do not capture other users' traffic.

## Worked path

The learner's PC recognizes that the server is on a different IPv4 network and sends the packet to the gateway's MAC. The switches move the tagged frame across the trunks. R1 handles it on the VLAN 10 subinterface, routes toward VLAN 40, and sends a new Ethernet frame toward the server. The reply must reach the learner's subnet through its own gateway.

Verification commands include `show vlan brief`, `show interfaces trunk`, `show ip interface brief`, `show ipv6 interface brief`, and `show ip dhcp binding`. If the learner cannot even ping its own gateway, check its VLAN and trunk membership before debugging HTTP.

Marking: physical layout and access VLANs 20, trunks and IPv4 routing 30, IPv6 addressing and reachability 20, DHCP and HTTP 20, trace explanation 10. This manual workshop is separate from the text grader.

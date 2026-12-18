# Worked lab solutions

Attempt the lab before reading the reference files. Then compare one device at a time, verify the running network separately, and write down the first difference that explains any failed test.

| Lab | Reference configurations | Confirm the result |
| --- | --- | --- |
| Switch management | [SW1](../labs/switch-access-management/examples/SW1.cfg) | Confirm the SVI address and active VLAN member. Check both VTY ranges for SSH-only access. The lab still requires locally generated keys and a temporary lab user for a live SSH test. |
| Dual-stack router | [R1](../labs/router-dual-stack/examples/R1.cfg) | Confirm both interfaces are up with the expected IPv4 and IPv6 addresses. Test each stack separately against its gateway before attempting inter-LAN traffic. |
| VLAN and EtherChannel | [SW1](../labs/vlan-etherchannel/examples/SW1.cfg), [SW2](../labs/vlan-etherchannel/examples/SW2.cfg) | Verify that both physical ports are bundled and the logical trunk carries the intended VLANs. A live port by itself is not proof that LACP formed. |
| OSPF and default routing | [EDGE](../labs/ospf-static-default/examples/EDGE.cfg), [BRANCH](../labs/ospf-static-default/examples/BRANCH.cfg), [ISP](../labs/ospf-static-default/examples/ISP.cfg) | Verify the adjacency, then the learned prefix and default route. If only one direction works, check the return route on ISP. |
| IPv4 ACL | [R1](../labs/ipv4-acl/examples/R1.cfg) | Confirm the named ACL is on the guest-facing interface in the correct direction. The specific deny must precede the broader permit. Test both an expected denial and an allowed flow. |
| Campus capstone | [CAMPUS-SW](../labs/campus-capstone/examples/CAMPUS-SW.cfg), [CAMPUS-RTR](../labs/campus-capstone/examples/CAMPUS-RTR.cfg) | Check trunking, router subinterfaces, DHCP leases, IPv4 gateways, and IPv6 reachability in that order. |

## Work through a comparison

```sh
python3 -m ccna grade campus-capstone labs/campus-capstone/starter
python3 -m ccna grade campus-capstone labs/campus-capstone/examples
```

Use `py -3` in Windows PowerShell. The starter result is intentionally incomplete. The examples should earn full text-configuration marks. Those marks do not prove packet forwarding, correct cabling, or reachability.

## Guided Packet Tracer tasks

- [Edge NAT](../labs/guided/nat-at-the-edge.md): check the default route before the translation table. The inside local address is the client IP. The inside global address is the outside interface used by PAT.
- [DHCP relay](../labs/guided/dhcp-relay-troubleshooting.md): check the helper on the client-facing interface, then the route back to the client pool. A lease in the correct range matters more than seeing a DHCP packet.
- [SLAAC and stateless DHCPv6](../labs/guided/ipv6-slaac-dhcpv6.md): check the prefix and RA first. Router discovery and DHCPv6 options are separate functions.

These are new reference solutions to this repository's lab configurations. They are not copied answers to restricted classroom exams.

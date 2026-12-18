# Lab: NAT at the edge

Build a client, edge router, upstream router, and server on an isolated Packet Tracer workspace. The goal is to observe PAT and explain the difference between a route and a translation.

| Segment | Device addresses |
| --- | --- |
| Client LAN | Client 10.20.10.10/24, edge G0/0 10.20.10.1/24 |
| Transit link | Edge G0/1 192.0.2.1/30, upstream 192.0.2.2/30 |
| Server LAN | Upstream 198.51.100.1/24, server 198.51.100.10/24 |

Use 10.20.10.1 as the client gateway and 198.51.100.1 as the server gateway. On the edge, configure the default route toward 192.0.2.2. Connect the upstream router's LAN port to the server. Enable HTTP on the lab server.

## Configure PAT

On the edge router:

```text
interface GigabitEthernet0/0
 ip nat inside
 no shutdown
exit
interface GigabitEthernet0/1
 ip nat outside
 no shutdown
exit
ip access-list standard LAB-NAT
 permit 10.20.10.0 0.0.0.255
exit
ip nat inside source list LAB-NAT interface GigabitEthernet0/1 overload
ip route 0.0.0.0 0.0.0.0 192.0.2.2
```

## Deliverables

- Capture the pre-test route and interface state.
- Open the test server from the client. Record `show ip nat translations` and identify the inside local and inside global values.
- Explain why the named ACL selects traffic for NAT rather than filtering traffic on an interface.
- On your own lab, remove the overload rule temporarily, repeat the same request, and compare the result. Restore it and verify the service again.

Marking: addressing and routing 25, correct inside/outside and translation 40, evidence 25, explanation 10. Grade in Packet Tracer. The configuration autograder does not evaluate this exercise.

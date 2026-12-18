# Lab: compare SLAAC and stateless DHCPv6

Connect two hosts to the same access switch and a router's LAN port. Use `2001:db8:66:1::/64`. Set the router to `2001:db8:66:1::1/64`, enable IPv6 unicast routing, and enable its LAN interface. Do not connect the topology to a live network.

## Pass A: SLAAC

Set both hosts to IPv6 auto configuration. Observe the router advertisement in Simulation mode if your model displays it. Verify a global address in the expected prefix and a default router. Record the address and successful IPv6 reachability to the router. Do not assume the assigned interface identifier will match the example in another simulator.

## Pass B: stateless DHCPv6, where supported

In a copy of your lab, create a stateless DHCPv6 pool and advertise the other-configuration flag from the LAN interface. Use an isolated example DNS address if your lab includes a DNS server. A model that does not implement DHCPv6 is not a failed configuration. Record the limit and use CML or a compatible teaching image to verify that part.

```text
ipv6 dhcp pool LAN-OPTIONS
 dns-server 2001:db8:66:1::53
 domain-name training.example
exit
interface GigabitEthernet0/0
 ipv6 nd other-config-flag
 ipv6 dhcp server LAN-OPTIONS
```

## Deliverables

| Observation | Explain |
| --- | --- |
| Global IPv6 address | SLAAC still assigns the address in this lab |
| Default router | The host learns it from an RA, not from DHCPv6 |
| DNS options | Stateless DHCPv6 may provide these without assigning an address |

Marking: SLAAC and router reachability 40, explanation of flags and DHCPv6 25, observations and troubleshooting 35. Grade in Packet Tracer or on a compatible isolated teaching image.

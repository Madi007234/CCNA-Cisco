# Ethernet

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 2 framing and Layer 1 signaling. No TCP or UDP ports.

## How it works

A switch receives an Ethernet frame, learns the source MAC address on the arrival port in the frame's VLAN, and then considers the destination. If the destination MAC is known in that VLAN, the switch sends the frame to the matching port. If it is unknown, the switch floods it to eligible ports in the VLAN, except the port where the frame entered. A broadcast reaches those ports regardless of whether the switch has learned other devices' MAC addresses.

1. The sender builds a frame with destination and source MAC addresses. In Ethernet II, EtherType identifies the carried protocol, such as IPv4 or IPv6.
2. The local interface transmits the frame, including its Frame Check Sequence. The receiver can use the FCS to detect corruption.
3. A router removes the incoming frame and builds an appropriate outgoing frame for the next link. The Ethernet destination is not necessarily the destination of the IP packet inside it.

## Verify in a lab

Connect two PCs to a Cisco switch in an isolated Packet Tracer topology. Assign 192.168.47.10/24 and 192.168.47.20/24, and ping between them. Compare `show mac address-table dynamic` before and after the exchange. In Simulation, distinguish the ARP broadcast from the ICMP frame addressed directly to the other host.

## Common pitfall

A known MAC in one VLAN does not supply a forwarding decision in another VLAN. If the entries are missing, check active ports, VLAN membership, and traffic from the devices before concluding that the switch failed.

## Primary reference

- [RFC 894: IP datagrams over Ethernet](https://www.rfc-editor.org/rfc/rfc894.html)

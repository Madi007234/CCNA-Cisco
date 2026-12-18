# Internet Protocol Version 4 (IPv4)

**IPv4** (Internet Protocol version 4). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 3. The IPv4 Protocol field identifies the next protocol. IPv4 itself has no ports.

## How it works

IPv4 carries packets between addresses. A subnet mask or prefix length tells a host which addresses it can reach on the local link. Consider a PC with 192.168.48.10/24 and gateway 192.168.48.1. It can address a same-subnet host directly, but it sends a packet for 192.168.49.10 to the gateway in a local frame.

1. The source creates an IPv4 header containing source, destination, TTL, and Protocol fields. It chooses an outgoing interface and a next hop.
2. The local data link carries the IPv4 packet to that next hop. On Ethernet, the sender normally uses ARP for an unknown next-hop MAC.
3. A router selects the longest matching destination prefix, decreases the TTL, and forwards the packet using a new data-link frame.
4. The destination passes the packet contents to the indicated protocol, such as ICMP or TCP.

## Verify in a lab

Use two isolated /24 LANs and a router. On IOS, use `show ip interface brief` to check interface states and addresses, then `show ip route` to find connected routes. Ping the local gateway before the far PC. Packet Tracer Simulation can show that the destination IP remains the far PC while the destination MAC changes between links.

## Common pitfall

A successful one-way path does not guarantee a return path. If each host can ping its own gateway but the hosts cannot ping each other, check both default gateways and both directions through the routing table.

## Primary reference

- [RFC 791: Internet Protocol](https://www.rfc-editor.org/rfc/rfc791.html)

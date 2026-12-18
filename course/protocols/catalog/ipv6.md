# Internet Protocol Version 6 (IPv6)

**IPv6** (Internet Protocol version 6). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 3. IPv6 uses a Next Header field, not a TCP or UDP port number of its own.

## How it works

IPv6 addresses are 128 bits long. Global and link-local addresses can coexist on the same interface. A link-local address is scoped to its own link, so a router does not forward a packet with a link-local source or destination to another link. There is no IPv6 broadcast address. Neighbor Discovery uses multicast or unicast as appropriate.

1. A host selects a source address, outgoing interface, and next hop for the destination.
2. If the destination is on-link, the host can resolve that destination's link-layer address. For a remote prefix, it chooses a router as the next hop.
3. A router forwards based on the longest matching destination prefix, decreases the Hop Limit, and constructs a frame for the outgoing link.
4. The Next Header field identifies what follows, such as an extension header, ICMPv6, or TCP.

## Verify in a lab

Use two private Packet Tracer LANs with documentation prefixes `2001:db8:48:1::/64` and `2001:db8:48:2::/64`. Inspect `show ipv6 interface brief`, `show ipv6 route`, and `show ipv6 neighbors` on the router. Ping the local router address first, then the far host. Compare the IP and Ethernet destinations captured on each segment.

## Common pitfall

A link-local address proves neither a global address nor a default route. Check the host's addresses and route table independently. IPv6 routers do not fragment packets in transit, so IPv4 fragmentation behavior is not a useful assumption here.

## Primary reference

- [RFC 8200: Internet Protocol, Version 6](https://www.rfc-editor.org/rfc/rfc8200.html)

# Internet Control Message Protocol for IPv6 (ICMPv6)

**ICMPv6** (Internet Control Message Protocol for IPv6). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 3 control. IPv6 Next Header 58. It has no TCP or UDP ports.

## How it works

ICMPv6 does more than carry ping messages. It reports IPv6 forwarding problems, conveys Path MTU feedback, and carries the Neighbor Discovery messages used to find routers and neighbors. Echo Request and Echo Reply are types 128 and 129. Neighbor and router discovery have their own message types and should not be mistaken for ping.

1. For a diagnostic ping, a source sends Echo Request and expects Echo Reply from the destination if the path and policies allow it.
2. When a router cannot forward a packet because it is too large for the next link, it discards the packet and sends Packet Too Big (type 2). An IPv6 router does not fragment this traffic in transit.
3. Separately, IPv6 hosts use ICMPv6 for Router Solicitations, Router Advertisements, Neighbor Solicitations, and Neighbor Advertisements on their local link.

## Verify in a lab

On two private IPv6 LANs in Packet Tracer, ping the router's local global address and then the far host. In Simulation, identify which events are Echo and which are part of Neighbor Discovery. Use `show ipv6 neighbors` and `show ipv6 route` on IOS to confirm what you see. If the simulator does not expose Packet Too Big or every field, use the documented trace instead of treating the missing event as a result.

## Common pitfall

Seeing a Neighbor Advertisement proves neither that the far host received a packet nor that an application responded. A neighbor lookup confirms data-link reachability to a selected local neighbor, not the whole path.

## Primary reference

- [RFC 4443: ICMPv6](https://www.rfc-editor.org/rfc/rfc4443.html) and [RFC 4861: IPv6 Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861.html)

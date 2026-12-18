# Internet Control Message Protocol for IPv4 (ICMPv4)

**ICMPv4** (Internet Control Message Protocol for IPv4). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 3 control. IPv4 protocol number 1. It has no TCP or UDP ports.

## How it works

ICMPv4 reports conditions that accompany IPv4 forwarding and provides diagnostic messages. A ping uses Echo Request (type 8) and Echo Reply (type 0). Routers can also send Destination Unreachable or Time Exceeded messages. A single missing reply does not tell you which device, direction, or rule caused the failure.

1. For an Echo test, the source sends an ICMP Echo Request inside an IPv4 packet.
2. If the destination receives the request and permits it, it sends an Echo Reply back to the source. Both the outward and return paths must work.
3. During forwarding, routers reduce the TTL. An IPv4 packet whose TTL expires can result in an ICMP Time Exceeded response.
4. A router can report an IPv4 packet that needs fragmentation but has Don't Fragment (DF) set by sending Destination Unreachable, type 3 code 4.

## Verify in a lab

Place a router between two private Packet Tracer LANs. Run a ping to the local gateway, a ping to the far PC, and `tracert <destination>` on a PC model that supports it. In Simulation, compare the Echo Request and Echo Reply addresses. Use `show ip route` on the router to check each network.

## Common pitfall

Echo traffic can be handled differently from application traffic. A successful ping does not prove that a TCP port or application is reachable. A missing Echo Reply also does not prove that a host is down.

## Primary reference

- [RFC 792: Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792.html) and [RFC 1191: IPv4 Path MTU Discovery](https://www.rfc-editor.org/rfc/rfc1191.html)

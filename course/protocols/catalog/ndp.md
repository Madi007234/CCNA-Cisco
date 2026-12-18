# Neighbor Discovery Protocol (NDP)

**NDP** (Neighbor Discovery Protocol). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** IPv6 Layer 3 control traffic over ICMPv6. It has no TCP or UDP ports.

## How it works

IPv6 Neighbor Discovery helps hosts discover routers and resolve neighboring IPv6 addresses to link-layer addresses. It also checks whether neighbors remain reachable. It does not discover a remote host's MAC address across a routed boundary.

1. To discover a router, a host can send a Router Solicitation (RS). A router can answer with a Router Advertisement (RA) carrying a router lifetime and optional prefix information.
2. To resolve a local next hop, a host generally sends a Neighbor Solicitation (NS) to the target's solicited-node multicast group. The target answers with a Neighbor Advertisement (NA).
3. The host can use the resulting neighbor entry to build frames for the local next hop. The final IPv6 destination stays in the IPv6 header.
4. Duplicate Address Detection uses a different NS pattern. Its source is unspecified and its target is the tentative address, so it is not an ordinary request to learn a peer's MAC address.

## Verify in a lab

Use one isolated IPv6 LAN with a router and two PCs. In Simulation, filter ICMPv6 and identify available RS, RA, NS, and NA events. Compare the NS target with the frame destination. On IOS, run `show ipv6 neighbors` after a ping. Which entries belong to the interface you actually tested?

## Common pitfall

The router may already be in the neighbor cache or have supplied its link-layer address in an RA. A trace without a fresh NS and NA does not prove that IPv6 bypasses neighbor resolution.

## Primary reference

- [RFC 4861: Neighbor Discovery for IPv6](https://www.rfc-editor.org/rfc/rfc4861.html)

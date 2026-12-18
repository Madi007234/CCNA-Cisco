# Address Resolution Protocol (ARP)

**ARP** (Address Resolution Protocol). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Link-local resolution for IPv4. ARP is carried directly in Ethernet frames, not inside TCP or UDP.

## How it works

An IPv4 host needs a destination MAC before it can send an Ethernet frame on a local LAN. It first compares the destination IP with its own subnet and selects a next hop. That next hop is the destination itself if it is local, or the default gateway for an off-link route. ARP resolves the local next-hop IP address, not necessarily the final destination.

1. The sender checks its ARP cache for the next hop.
2. If the mapping is absent, it sends an Ethernet broadcast ARP Request asking which neighbor owns that IPv4 address.
3. The owner normally sends a unicast ARP Reply with its MAC, and the requester can cache the mapping.
4. The requester sends the IP packet inside an Ethernet frame addressed to that MAC.

## Verify in a lab

In a private Packet Tracer LAN, configure PC-A as 192.168.48.10/24 and a neighbor as 192.168.48.20/24. Watch the first ping with ARP and ICMP filters enabled and compare the ARP target IP to the destination MAC. If the PC supports it, use `arp -a` before and after. In a routed extension, ping a remote subnet and observe that the local ARP target is the gateway.

## Common pitfall

An existing cache entry can make a ping appear without any ARP exchange. Use a new neighbor for a fresh trace. An ARP cache differs from the switch MAC table, which maps addresses to ports rather than IP addresses.

## Primary reference

- [RFC 826: Ethernet Address Resolution Protocol](https://www.rfc-editor.org/rfc/rfc826.html)

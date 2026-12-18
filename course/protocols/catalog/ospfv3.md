# OSPFv3

**OSPFv3** (Open Shortest Path First version 3). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 3. IP protocol 89. This lab uses IPv6.

## How it works

1. Routers send Hellos on the local link, commonly using link-local addresses as the source.
2. Adjacencies synchronize the link-state view. Router IDs still identify routers separately from interface IPv6 addresses.
3. The router selects routes for the IPv6 topology and installs reachable IPv6 prefixes.

## Verify in an isolated lab

Use a two-router IPv6 lab. Confirm the adjacency with the platform's OSPFv3 neighbor command and check the IPv6 routing table. Remove competing static routes in this isolated scenario if they hide the test result. Check both forward and reverse reachability and record the IPv6 next hop.

[Protocol curriculum](../README.md) · [Primary reference](https://www.rfc-editor.org/rfc/rfc5340)

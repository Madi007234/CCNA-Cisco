# OSPFv2

**OSPFv2** (Open Shortest Path First version 2). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 3 for IPv4. IP protocol 89, no TCP or UDP port.

## How it works

1. Routers exchange Hellos. Compatible neighbors may form an adjacency, depending on network type and role.
2. They synchronize link-state information and calculate best paths from the resulting topology database.
3. An installed route reflects the selected destination, cost and next hop, not just a successful Hello exchange.

## Verify in an isolated lab

On a two-router lab segment, confirm show ip ospf neighbor and show ip route ospf. Find the remote LAN and predict the forwarding path. Ping the remote LAN from a host, then confirm a return route. On a broadcast multiaccess segment, not every pair of neighbors must reach FULL with each other.

[Protocol curriculum](../README.md) · [Primary reference](https://www.rfc-editor.org/rfc/rfc2328)

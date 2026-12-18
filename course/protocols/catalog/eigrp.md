# Enhanced Interior Gateway Routing Protocol (EIGRP)

**EIGRP** (Enhanced Interior Gateway Routing Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 3 interior routing. IP protocol 88.

## How it works

1. Routers exchange Hellos to discover adjacent peers.
2. Updates populate the topology table. The DUAL algorithm selects a successor and can retain a feasible successor if one meets its feasibility condition.
3. If no eligible backup is available after a loss, the protocol may query other routers before selecting a new route.

## Verify in an isolated lab

In a three-router practice topology, compare show ip eigrp neighbors, show ip eigrp topology and show ip route eigrp. Record the next hop for one prefix before and after a controlled link removal. Do not assume every second route is a feasible successor.

[Protocol curriculum](../README.md) · [Primary reference](https://www.rfc-editor.org/rfc/rfc7868)

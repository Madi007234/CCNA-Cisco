# Rapid Spanning Tree Protocol (RSTP)

**RSTP** (Rapid Spanning Tree Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 2. Control uses BPDUs, not transport ports.

## How it works

1. Switches elect a root and select root and designated ports, as in STP.
2. On a suitable point-to-point link, a proposal and agreement can move a port into forwarding faster than waiting for traditional timers.
3. An alternate port offers a backup root path. Edge ports are for end devices, not inter-switch links.

## Verify in an isolated lab

In one lab VLAN, identify the current root path with show spanning-tree vlan 10, then shut down that link from the lab console. Check that an alternate path takes over. Measure the interruption yourself. Features such as Rapid PVST+ and compatibility with older devices affect behavior.

[Protocol curriculum](../README.md) · [Primary reference](https://learningnetwork.cisco.com/s/ccna-exam-topics)

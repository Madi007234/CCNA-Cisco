# Spanning Tree Protocol (STP)

**STP** (Spanning Tree Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 2. BPDUs are link-layer control frames, not TCP or UDP.

## How it works

1. Each bridge advertises what it knows about the spanning tree.
2. The lowest bridge ID wins the root election. Each non-root bridge selects its lowest-cost path toward that root, with protocol tie-breaks when needed.
3. Forwarding roles leave one loop-free active topology. Other links can remain available as backups.

## Verify in an isolated lab

Build a triangle of switches in one VLAN. Use show spanning-tree to identify the root and root ports before applying a root priority on one switch. Verify that hosts still reach each other and that one redundant path is not forwarding. Record the root bridge ID and port role rather than assuming which interface blocks.

[Protocol curriculum](../README.md) · [Primary reference](https://learningnetwork.cisco.com/s/ccna-exam-topics)

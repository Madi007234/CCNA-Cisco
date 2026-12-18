# Cisco Discovery Protocol (CDP)

**CDP** (Cisco Discovery Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 2 Cisco discovery. No transport port.

## How it works

1. A Cisco device periodically advertises device and interface details on an enabled link.
2. A direct neighbor records the advertisement and ages it out when it stops receiving updates.
3. The resulting neighbor table describes adjacency, not routed reachability or authorization.

## Verify in an isolated lab

Connect two authorized Cisco lab devices. Run show cdp neighbors detail on each end and compare interface names with your cable diagram. If one expected neighbor is missing, check whether CDP is enabled and whether the media and peer support it. Do not infer a broken VLAN solely from an absent CDP entry.

[Protocol curriculum](../README.md) · [Primary reference](https://learningnetwork.cisco.com/s/ccna-exam-topics)

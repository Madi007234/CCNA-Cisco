# Link Layer Discovery Protocol (LLDP)

**LLDP** (Link Layer Discovery Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 2 discovery, EtherType 0x88cc. No TCP or UDP port.

## How it works

1. A sender advertises identifying information as type-length-value fields.
2. The receiver records items such as chassis ID, port ID and system name, then keeps them for the advertised lifetime.
3. LLDP describes direct links and does not discover remote routed hops.

## Verify in an isolated lab

Enable LLDP on two authorized lab devices where required. Run show lldp neighbors detail and compare local and remote ports to the design. A matching port pair supports your wiring map. An absent entry can instead reflect disabled transmit or receive, a timer, or lack of support.

[Protocol curriculum](../README.md) · [Primary reference](https://learningnetwork.cisco.com/s/ccna-exam-topics)

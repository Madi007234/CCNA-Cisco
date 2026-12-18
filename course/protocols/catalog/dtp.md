# Dynamic Trunking Protocol (DTP)

**DTP** (Dynamic Trunking Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Supplemental Cisco topic.** DTP is a Layer 2 protocol used by some Cisco switch interfaces to negotiate whether an Ethernet link becomes a trunk. It uses no TCP or UDP ports. DTP negotiates the link's mode, while IEEE 802.1Q identifies the VLAN of a data frame on a trunk.

## Normal operation

1. Each side advertises its local mode when DTP is enabled.
2. A port in dynamic desirable mode actively seeks a trunk. A port in dynamic auto mode responds to a compatible peer. Two auto ports do not form a trunk.
3. The switch selects an operational mode based on the local configuration and the peer.

## Verify in a lab

Use two isolated switches. Compare administrative and operational modes with `show interfaces switchport`. Confirm trunk status using `show interfaces trunk`. Repeat with explicit trunk settings and negotiation disabled on both ends.

[Primary reference: Cisco VLAN configuration guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960/software/release/15-0_2_se/configuration/guide/scg2960/swvlan.html) · [Protocol index](../README.md)

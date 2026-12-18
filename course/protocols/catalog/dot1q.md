# IEEE 802.1Q

**IEEE** (Institute of Electrical and Electronics Engineers). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 2 VLAN tagging and bridging. No TCP or UDP ports.

## How it works

An 802.1Q trunk carries traffic for multiple VLANs on one link. The tag has a protocol identifier and control information, including a 12-bit VLAN Identifier. On a basic Cisco lab, access ports place incoming endpoint traffic in the configured access VLAN and typically send frames to the endpoint without a tag.

1. A switch receives an untagged frame from a PC on an access port assigned to VLAN 10 and classifies the traffic as VLAN 10.
2. When it forwards the frame out a trunk, the switch normally inserts a tag identifying VLAN 10, provided that VLAN is allowed and forwarding on the trunk.
3. The receiving switch reads the tag and continues forwarding inside VLAN 10. If the outgoing port is an access port in VLAN 10, the endpoint receives an untagged frame.
4. Native VLAN traffic is commonly carried untagged on Cisco trunks unless the configuration explicitly tags it. Agree on the native VLAN at both ends.

## Verify in a lab

Connect two switches through a trunk. Put one PC on each switch in VLAN 10, and give them addresses in the same IPv4 subnet. Run `show interfaces trunk` and `show vlan brief` on both switches. Check the local port mode, native VLAN, and VLAN 10 membership in the allowed and forwarding lists. Ping the PCs and then repeat after changing an endpoint port to VLAN 20.

## Common pitfall

Allowing a VLAN on a trunk does not create that VLAN on every switch and does not provide routing to another VLAN. Check access port assignment, VLAN existence, and the Layer 3 boundary separately.

## Primary reference

- [IEEE 802.1 Working Group: Bridged Networks and 802.1Q](https://1.ieee802.org/maintenance/802-1q-2022-rev/)

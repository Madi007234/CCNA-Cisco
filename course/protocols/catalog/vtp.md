# VLAN Trunking Protocol (VTP)

**VTP** (VLAN Trunking Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Supplemental Cisco topic.** VTP distributes VLAN database information across participating switches. It operates at OSI Layer 2 over trunk links and uses no TCP or UDP port. It does not create trunks or assign user-facing ports to VLANs.

## Normal operation

1. Participating switches use a compatible VTP version and domain.
2. An authorized server makes a VLAN database change and advertises its new revision. VTP version 3 requires a primary server for updates.
3. Participating switches process advertisements according to their mode and update the VLAN database when appropriate.

## Verify in a lab

Use isolated switches. Compare `show vtp status` and `show vlan brief` before and after one intentional VLAN change. Inspect `show interfaces trunk` separately. In a small lab where distribution is unnecessary, configure VLANs manually rather than introducing synchronization.

[Primary reference: Cisco VTP guide](https://www.cisco.com/c/en/us/support/docs/lan-switching/vtp/10558-21.html) · [Protocol index](../README.md)

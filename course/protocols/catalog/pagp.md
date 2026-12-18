# PAgP (Port Aggregation Protocol)

**Layer and identifiers:** Layer 2, Cisco EtherChannel negotiation. There is no TCP or UDP port.

PAgP negotiates a group of compatible links on supported Cisco switches. `desirable` initiates negotiation, `auto` responds, and auto/auto does not form a bundle. LACP (Link Aggregation Control Protocol) is a different protocol and does not negotiate a link with PAgP.

## Follow a healthy bundle

1. Confirm which physical links and port-channel connect the two lab switches.
2. Confirm that both endpoints use PAgP and that the mode pair can negotiate.
3. Compare speed, duplex, interface mode, and VLAN settings. Access ports must agree on the access VLAN, trunks must agree on the bundle's trunk parameters.
4. Use `show etherchannel summary` to confirm the intended members joined. Where the platform supports it, inspect `show pagp neighbor` to confirm the peer.

A physical port can be up without joining the channel. Count the bundled members and verify forwarding separately.

[SRWE EtherChannel practice](../../../docs/srwe-bridge.md#06-etherchannel)

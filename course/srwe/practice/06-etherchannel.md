# SRWE 06. EtherChannel

**Scenario.** Combine two switch links so one cable can fail without disconnecting the two teaching PCs. A successful bundle is not a claim that one conversation uses both member links at once.

**Given.** Link SW1 Fa0/23 to SW2 Fa0/23 and Fa0/24 to its peer. Connect one VLAN 10 PC to Fa0/1 on each switch. Use 192.168.61.11/24 and 192.168.61.12/24. Carry VLANs 10 and 20 across the logical trunk, but run the availability check from VLAN 10.

**Build.** Use LACP with compatible active and passive roles, or active on both sides. Verify both members and the logical trunk before disconnecting either cable. Test with Fa0/24 disconnected, then restore it and verify both members rejoin. On paper, state a working PAgP pairing and why two passive modes or mixed LACP/PAgP cannot negotiate together. No PAgP emulation is required.

**Evidence and scoring.** Correct physical map and matching member configuration (3), logical trunk and both bundled links proven (3), single-link recovery and restore evidence (3), and negotiation comparison (1). Completion requires a successful ping after one bundled member is removed.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

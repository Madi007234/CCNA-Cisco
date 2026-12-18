# SRWE 08. SLAAC and DHCPv6 Concepts

**Scenario.** A dual-stack workstation should learn an IPv6 address without manual assignment. Compare what the router advertises with what a supplementary DHCPv6 service might provide.

**Given.** Router1 G0/0 attaches to an access switch and PC6 in one VLAN. Use 2001:db8:30::/64, with router address 2001:db8:30::1/64 and link-local fe80::1. The PC uses IPv6 automatic configuration. Use an isolated link only.

**Build.** Enable IPv6 routing and router advertisements for the client network. Verify the client's global prefix and default router separately. If the model supports stateless DHCPv6, add a lab DNS option and compare configuration before and after it. If it does not, provide a short diagram of SLAAC plus stateless DHCPv6 and identify which field remains unverified. Do not require an exact PC interface identifier.

**Evidence and scoring.** Correct prefix and router interface (2), observed global address and default gateway or RA evidence (3), successful local IPv6 ping (2), and accurate description of SLAAC, stateless DHCPv6, and the source of the default route (3). Completion requires observed SLAAC in the correct prefix.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

# SRWE 15. IP Static Routing

**Scenario.** Protect access to a remote server network with primary and floating backup routes in both IP families. The goal is a repeatable backup test, not a live WAN deployment.

**Given.** R1 primary uplink faces R2 on 10.1.12.0/30 and 2001:db8:12::/64. The backup faces R3 on 10.1.13.0/30 and 2001:db8:13::/64. R1 uses .1 and ::1 on both links, and each peer uses .2 and ::2. R2 and R3 reach R4 through separate links you must address. R4 serves 192.0.2.0/24 and 2001:db8:40::/64, with its server at 192.0.2.20 and 2001:db8:40::20. Pick one distinct client subnet per IP family behind R1.

**Build.** Configure R1 primary static routes through R2 and higher-distance routes through R3. Configure the onward and return paths, including the return backup where needed. Verify expected primary next hops before disconnecting only R1's primary lab link. Restore it after the backup check. Explain why an untracked static route may remain when a farther hop fails but the local next hop still appears usable.

**Evidence and scoring.** Complete dual-stack address and next-hop map (2), correct primary and floating routes plus return paths (4), before, during, and after route and reachability evidence (3), and limitation explanation (1). Completion requires both IP families to reach the server before and during the simulated local link failure.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

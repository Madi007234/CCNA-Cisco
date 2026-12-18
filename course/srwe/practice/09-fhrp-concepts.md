# SRWE 09. FHRP Concepts

**Scenario.** Keep the users' default gateway address stable while one of two gateway routers goes offline. Distinguish a gateway failover from an upstream path failover.

**Given.** R1 and R2 share a switch with PC-A. Use R1 10.10.10.2/24, R2 10.10.10.3/24, and PC-A 10.10.10.20/24. The virtual gateway is 10.10.10.1. Use group 10 and the same supported HSRP version on both routers. Preferred priorities are 110 for R1 and 100 for R2.

**Build.** Configure HSRP, set the PC gateway to the virtual address, and verify the initial active and standby roles. In the isolated lab, shut only the active router's client-facing interface. Check the standby transition and the unchanged PC gateway. Restore the link and explain how your preempt choice affects the final role. Do not claim upstream redundancy unless you configure and verify a remote destination with both return paths.

**Evidence and scoring.** Matching peer settings and virtual gateway (3), before and after HSRP states (3), working virtual gateway after failover (3), and a note about upstream limitations (1). Completion requires working gateway continuity or, on an unsupported simulator, a clearly marked paper demonstration with no runtime credit.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

# SRWE 04. Inter-VLAN Routing

**Scenario.** Compare two ways of connecting separate student and lab-server VLANs. The end addresses must be the same in both designs so the comparison isolates the gateway design.

**Given.** PC10 is 192.168.10.11/24, PC20 is 192.168.20.21/24, and each uses .1 in its own subnet as its gateway. In build A, attach both PCs to SW-A access ports and use SW-A Gi0/1 to R1 Gi0/0 as a trunk. In build B, attach the PCs to SW-B and connect SW-B Gi0/1 to MLS-B Gi0/1. MLS-B must support IP routing.

**Build.** In separate files, configure router-on-a-stick for build A and VLAN SVIs for build B. Do not duplicate the two gateway IPs on a single connected topology. Both data VLANs are tagged on each teaching trunk. Explain where the routing decision happens and why the destination IP does not become the gateway IP.

**Evidence and scoring.** Two labeled designs and correct addressing (2), working per-VLAN gateways and connected routes in both methods (4), local and opposite-VLAN ping evidence for both builds (3), and one packet path comparison (1). Completion requires inter-VLAN reachability in both builds.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

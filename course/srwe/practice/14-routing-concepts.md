# SRWE 14. Routing Concepts

**Scenario.** Act as the operator tracing traffic through a network. Decide which route applies before relying on a ping, then compare the decision with evidence.

**Given.** A route table contains these usable destinations: 192.0.2.0/24 via Router-B, 192.0.2.64/26 via Router-C, and 0.0.0.0/0 via Router-D. Test destinations are 192.0.2.65, 192.0.2.130, and 198.51.100.25. Use only these documentation ranges for the worksheet. The routes describe selection at one router, not a guaranteed end-to-end test.

**Build.** For every destination, write all matching prefixes and the longest match. Draw the original IP packet at the source and the Ethernet frame at the first hop. Indicate which addresses remain and which are rewritten at a routed boundary. If using a simulator, assign your three next hops and collect route output or a supported traceroute, but do not claim a reachable endpoint that is not present. Explain why administrative distance does not choose between installed prefixes of different lengths during forwarding.

**Evidence and scoring.** Correct matching cover for all destinations (4), correct next hops (2), accurate packet and frame description (2), and evidence or clearly labeled paper reasoning (2). Completion requires correct selection for all three destinations.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

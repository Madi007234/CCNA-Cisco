# SRWE 12. WLAN Concepts

**Scenario.** Plan wireless service for two groups without assuming that a different SSID name creates isolation. Compare an autonomous AP with a controller-managed deployment.

**Given.** Staff uses VLAN 10 at 10.10.10.0/24. Guest uses VLAN 20 at 10.10.20.0/24. Devices use management VLAN 99 at 10.10.99.0/24. Equipment options are two autonomous training APs or a compatible WLC and lightweight AP. No external internet service or third-party WLAN is used.

**Build.** Draw the wireless client, AP, VLAN, gateway, and test service paths. Make one diagram for autonomous forwarding and a second for centrally switched and locally switched controller-based alternatives. Label the CAPWAP control relationship in the controller design. Choose a supported security mode for the exercise and explain how authentication differs from VLAN and IP assignment. Show what changes if the client associates successfully but appears in the wrong subnet.

**Evidence and scoring.** Accurate device-role comparison (3), labeled wireless and wired paths (3), appropriate security and management separation rationale (2), and diagnostic plan (2). Completion requires explicitly distinguishing association from correct addressing and service access.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

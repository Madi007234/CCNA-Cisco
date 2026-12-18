# SRWE 01. Basic Device Configuration

**Scenario.** Prepare an isolated access switch for a classroom check-in station. The instructor should be able to reach the management address from a directly connected laptop and identify the switch and port from the saved configuration.

**Given.** Use one 2960 and one PC. Connect PC-M Fa0 to SW-M Fa0/1. Set PC-M to 192.168.99.10/24 and plan SW-M VLAN 99 management at 192.168.99.2/24. No router is present. Reserve 192.168.99.1 for a possible future gateway but do not invent a working gateway test.

**Build.** Assign the PC port to VLAN 99, label it with an interface description, configure the switch hostname and SVI, and save the working configuration. Disable one explicitly unused port of your choice. Keep the PC port active. Do not make any production credential or remote-access changes.

**Evidence and scoring.** Address and port plan (2), live hostname, SVI, and unused-port state (3), successful local ping and interface evidence (3), and proof startup configuration contains the intended settings (2). Completion requires a successful ping to the SVI and saved configuration evidence.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

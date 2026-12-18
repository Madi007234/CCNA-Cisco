# SRWE 03. VLANs

**Scenario.** Two small teams share switches, but their Layer 2 traffic must remain separate. Document their trunk and prove that a tagged VLAN crosses it without accidentally merging the teams.

**Given.** SW1 Gi0/1 connects to SW2 Gi0/1. Each switch uses Fa0/1 for VLAN 10 and Fa0/2 for VLAN 20. VLAN 10 PCs use 192.168.10.11/24 and .12/24. VLAN 20 PCs use 192.168.20.21/24 and .22/24. No router or gateway is used.

**Build.** Create VLANs locally and use explicit access and trunk modes. Set the same unused native VLAN 999 at both trunk ends, and carry only VLANs 10 and 20 as data VLANs. Use static modes even where the switch supports Dynamic Trunking Protocol (DTP). Compare the observed VTP mode on both switches with your design. Do not join an existing VTP domain.

**Evidence and scoring.** Correct port roles and matching native VLAN (3), active and forwarding VLANs shown on both trunks (3), successful same-VLAN pings and failed cross-VLAN ping (3), and one clear note distinguishing DTP from VTP (1). Completion requires both teams to pass their own same-VLAN test.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

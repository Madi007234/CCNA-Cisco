# SRWE 02. Switching Concepts

**Scenario.** A PC was moved during room maintenance. Show how the switch learns its MAC on the new port and why a switch learns from the source rather than the destination of a frame.

**Given.** Connect PC-A, PC-B, and PC-C to SW1 Fa0/1, Fa0/2, and Fa0/3 in the same access VLAN. All use 192.168.32.0/24 with addresses .11, .12, and .13. Fa0/4 is available for the move.

**Build.** Record the port and MAC table before the exchange. From PC-A, ping PC-B. Inspect ARP and ICMP in Simulation if available. Move PC-B to Fa0/4, wait for the port to forward, and generate traffic from PC-B. Do not clear a live switch's MAC table to create your baseline. A fresh simulator topology is enough.

**Evidence and scoring.** Correct diagram and addresses (2), two trustworthy MAC table excerpts showing the same PC-B MAC on different ports (4), identification of broadcast ARP and known-unicast data when visible (2), and source-learning explanation (2). Completion requires correctly locating PC-B after the move.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

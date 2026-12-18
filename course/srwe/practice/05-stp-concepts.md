# SRWE 05. STP Concepts

**Scenario.** A triangle of switches needs a backup Layer 2 path without a forwarding loop. Identify which path stays idle and how the topology recovers after a link failure.

**Given.** Link SW1 Gi0/1 to SW2 Gi0/1, SW1 Gi0/2 to SW3 Gi0/1, and SW2 Gi0/2 to SW3 Gi0/2. Carry VLAN 10 on the inter-switch links. Attach a PC to SW2 Fa0/1 at 192.168.51.11/24 and another to SW3 Fa0/1 at .12/24.

**Build.** Set and verify SW1 as the intended VLAN 10 root. Record the role of every inter-switch port as reported by its local switch. Choose one forwarding link whose removal leaves a viable network. Disconnect it, allow convergence, and repeat your ping. Restore the link. Keep PortFast on endpoint-facing interfaces only if you use it at all.

**Evidence and scoring.** Accurate root and port role map (3), initial ping and redundant non-forwarding role (2), revised role map and restored reachability after the single disconnection (3), and explanation of why all triangle links should not forward simultaneously (2). Completion requires evidence of an alternate path after a single failure.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

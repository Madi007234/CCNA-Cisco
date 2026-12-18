# ENSA 02 Single-Area OSPFv2 Configuration

**Scenario:** R1 and R2 share 10.50.0.0/30. R1 owns 10.50.10.0/24 and R2 owns 10.50.20.0/24. R2 also has a working connection to a third lab router that serves as the test exit.

**Task:** Configure area 0 with distinct router IDs and passive LAN interfaces. Verify the transit Hello and Dead timers. Originate the default on R2 only after testing the exit. Remove the R2 default and observe whether the external default withdraws at R1. In a copy, compare the displayed costs of two different link speeds before and after adopting a consistent reference bandwidth.

**Evidence and score:** FULL adjacency, timers and passive interface evidence (4), learned routes and default withdrawal (4), cost comparison with actual or calculated results clearly distinguished (2).

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

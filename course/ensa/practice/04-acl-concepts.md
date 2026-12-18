# ENSA 04 ACL Concepts

**Scenario:** A student VLAN must reach an intranet server over TCP 443. A staff VLAN can reach all approved services. Student access to the server over other protocols is denied. Other student destinations must not be changed.

**Task:** Write an ordered decision table with source, destination, protocol and action. For each of four prepared packets, show the first matching rule. Predict how removing the final explicit permit for unrelated traffic changes the outcome.

**Evidence and score:** Policy and rule order (4), four packet decisions (4), correct implicit deny explanation (2).

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

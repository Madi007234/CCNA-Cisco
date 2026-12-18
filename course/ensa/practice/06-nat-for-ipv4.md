# ENSA 06 NAT for IPv4

**Scenario:** Two lab clients in 10.80.10.0/24 must reach a test HTTP service on the other side of an edge router. The outside edge address is 203.0.113.2/30 and the server is 203.0.113.1/30.

**Task:** Configure PAT for the two clients through the outside interface. Observe overlapping application sessions and explain how the translation table distinguishes them. Remove the test configuration only after capturing evidence.

**Evidence and score:** Inside and outside assignments plus source selector (4), evidence of both clients translating and reaching the service (4), distinction between translation and security policy (2).

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

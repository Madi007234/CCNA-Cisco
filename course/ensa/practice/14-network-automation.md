# ENSA 14 Network Automation

**Scenario:** Intended port state is Gi1/0/7 up in VLAN 20. The observed JSON snapshot says it is up in VLAN 10. Gi1/0/8 was not captured.

**Task:** Write a small offline script or decision table that classifies expected records as match, mismatch or missing. Produce a second passing sample. Explain which REST methods would retrieve and update inventory and why a 202 response is not completed validation. Sketch an Ansible read-only collection plan without live deployment.

**Evidence and score:** Three test cases including missing data (4), sensible API semantics and read-back plan (4), reproducible command or transparent manual calculation (2).

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

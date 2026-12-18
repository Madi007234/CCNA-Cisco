# ENSA 13 Network Virtualization

**Scenario:** Two organizations share an IP-capable transit network but each uses 10.10.0.0/24 internally. They must stay logically separate.

**Task:** Design isolated forwarding contexts and draw an underlay that remains independent of tenant addressing. Explain the role of VRF segmentation and where an overlay can carry a tenant's traffic. Compare the isolation provided by a network VRF with that provided by a VM or container.

**Evidence and score:** Diagram with separate forwarding contexts (4), accurate underlay and overlay distinction (4), test that shows same-tenant reachability without unintended inter-tenant forwarding (2).

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

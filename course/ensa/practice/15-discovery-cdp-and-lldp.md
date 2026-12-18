# ENSA 15 Discovery: CDP and LLDP

**Scenario:** The cable map says S1 Gi0/1 connects to S2 Gi0/2. The lab has one Cisco-only path and one path with devices that support LLDP.

**Task:** On authorized links, compare CDP and LLDP results with the intended map. Check local and advertised remote ports in both directions where supported. Disable discovery on one marked access-facing test port, allow cached entries to age out and restore the approved configuration. Explain why missing advertisements alone cannot prove the cable is down.

**Evidence and score:** Neighbor and port comparison (4), before and after observations with restoration (4), correct scope and interpretation (2).

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

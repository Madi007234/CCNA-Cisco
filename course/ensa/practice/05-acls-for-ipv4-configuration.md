# ENSA 05 ACLs for IPv4 Configuration

**Scenario:** Client A is 10.50.10.10/24, client B is 10.50.10.11/24, and the lab web server is 10.50.20.20/24. Both clients can open the server before filtering.

**Task:** Write a named extended ACL on the incoming client-LAN interface. Allow A to TCP port 80 on the server, deny other traffic to that server and preserve unrelated traffic. Verify these three outcomes with the relevant application protocol.

**Evidence and score:** Baseline and applied interface or direction (3), three post-change checks (5), counters or a supported substitute and explanation of why ping is not an HTTP test (2).

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

# ENSA 10 Network Management

**Scenario:** R1 reports an interface down event with severity 3 while S1 reports a configuration event at severity 5. Device clocks differ by five minutes. The monitoring policy forwards warnings and more urgent messages.

**Task:** Determine which events should be collected at that threshold. Design NTP verification, syslog filtering and read-only SNMPv3 monitoring. Use a sample poll and notification to distinguish manager-initiated reads from device-initiated communication.

**Evidence and score:** Correct inclusion and severity explanation (3), timestamp verification plan (3), SNMPv3 authPriv and scope design by supported device (4).

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

# 10 Network Management

**Outcome:** assemble a basic monitoring plan and compare events from multiple devices on a common time basis.

### Management tools

NTP synchronizes clocks. Syslog records events. SNMP monitors objects and can send notifications. SNMPv3 supports authentication and, with authPriv, encryption. Periodic polling and notifications complement each other. CDP and LLDP report Layer 2 neighbors. Information depends on the device and interface settings. Disable discovery on untrusted links when it is not required and policy allows it.

### Worked example

A switch logs a link change at 10:03. A server reports losing connectivity at 10:07. Before comparing timestamps, verify each device's time zone and synchronization state. Even if the clocks are aligned, matching events suggest a hypothesis rather than proving cause.

On a separate lab with a prepared NTP source and log collector, the following commands provide a starting point. Use your assigned lab addresses.

```ios
configure terminal
service timestamps log datetime msec
logging host 192.0.2.50
ntp server 192.0.2.51
end
show clock detail
show ntp associations
show logging
show cdp neighbors
show lldp neighbors
```

### How it works

```mermaid
flowchart LR
    A["Synchronize device clocks"]
    B["Observe state or event"]
    C["Collect with SNMP or syslog"]
    D["Correlate records"]
    E["Investigate the hypothesis"]
    A --> B --> C --> D --> E
```

An unused lab switch port changes state at 10:03. The device timestamps the syslog event, and the collector stores it. Separately, a monitoring poll records the later operational state. Shared time makes the two records comparable. A matching timestamp narrows the investigation but does not prove which change caused an application incident.

**Verify the trace:** Use `show clock detail`, `show ntp associations`, and `show logging` to confirm time and the local event. Then compare the collector record and note any offset.

### Discovery: CDP and LLDP

CDP is Cisco-specific and LLDP is standards-based. Both describe directly attached peers, not routed reachability. Compare local and remote port names and device identity with the lab wiring plan using `show cdp neighbors detail` and `show lldp neighbors detail`. Missing advertisements can indicate a disabled feature rather than a disconnected cable.

In an authorized lab, enable supported discovery globally with `cdp run` or `lldp run`. On one selected interface, compare disabling CDP with `no cdp enable` and disabling LLDP directions with `no lldp transmit` and `no lldp receive`. Use `no cdp run` or `no lldp run` for a global disable only if the authorized lab exercise calls for it. Restore the approved setting with the positive form. Inspect `show cdp interface` and `show lldp interface`, and allow time for cached entries to age out.

### Syslog, SNMP and NTP

Syslog severity runs from 0 emergencies, 1 alerts, 2 critical, 3 errors, 4 warnings, 5 notifications, 6 informational to 7 debugging. Lower is more urgent. A warnings threshold normally includes levels 0 through 4. Check facility, device identity and timestamps when correlating messages.

SNMPv2c community strings do not provide transport confidentiality. SNMPv3 supports authentication and optional privacy. Prefer authPriv and read-only access for monitoring where supported. Polling and notifications commonly use UDP 161 and 162. NTP uses UDP 123 and aligns clocks. Validate synchronization and selected peers with `show ntp status` and `show ntp associations`. A client selects a configured time source. A synchronized server can answer downstream clients. A reference device is stratum 0, a server directly attached to it is stratum 1, and clients normally report one higher stratum than their selected upstream server. Stratum 16 means unsynchronized, not merely less accurate. Compare the actual offset and selected peer as well.

References: [Syslog](https://www.rfc-editor.org/rfc/rfc5424), [SNMP](https://www.rfc-editor.org/rfc/rfc3411), [NTPv4](https://www.rfc-editor.org/rfc/rfc5905).

### Practice

For three devices, record hostname, role, management address, monitoring system, owner, and NTP health. Generate an agreed event on an unused interface in the simulator. Compare the source timestamp with the collector record. Keep real addresses and user logs out of the public report.

**Self-check:** An SNMP response describes the measured object state and does not replace a historical event log. CDP and LLDP do not report an end-to-end routed path.

## Time, logs, polling, and discovery

- [**NTP** (Network Time Protocol)](../protocols/catalog/ntp.md) - Synchronize clocks before comparing incident timelines.
- [Syslog](../protocols/catalog/syslog.md) - Collect event messages and interpret severity.
- [**SNMP** (Simple Network Management Protocol)](../protocols/catalog/snmp.md) - Poll device state and distinguish notifications from queries.
- [**CDP** (Cisco Discovery Protocol)](../protocols/catalog/cdp.md) - Trace directly connected Cisco equipment.
- [**LLDP** (Link Layer Discovery Protocol)](../protocols/catalog/lldp.md) - Verify local port and neighbor information across vendors.

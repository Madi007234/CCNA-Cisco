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

### Practice

For three devices, record hostname, role, management address, monitoring system, owner, and NTP health. Generate an agreed event on an unused interface in the simulator. Compare the source timestamp with the collector record. Keep real addresses and user logs out of the public report.

**Self-check:** An SNMP response describes the measured object state and does not replace a historical event log. CDP and LLDP do not report an end-to-end routed path.

## Time, logs, polling, and discovery

- [**NTP** (Network Time Protocol)](../protocols/catalog/ntp.md) - Synchronize clocks before comparing incident timelines.
- [Syslog](../protocols/catalog/syslog.md) - Collect event messages and interpret severity.
- [**SNMP** (Simple Network Management Protocol)](../protocols/catalog/snmp.md) - Poll device state and distinguish notifications from queries.
- [**CDP** (Cisco Discovery Protocol)](../protocols/catalog/cdp.md) - Trace directly connected Cisco equipment.
- [**LLDP** (Link Layer Discovery Protocol)](../protocols/catalog/lldp.md) - Verify local port and neighbor information across vendors.

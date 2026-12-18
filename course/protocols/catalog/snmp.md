# SNMP

**SNMP** (Simple Network Management Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer, commonly UDP 161 for management requests and UDP 162 for notifications. The manager queries managed objects exposed by an agent. An object identifier (OID) identifies a managed object or its instance.

## How it works

1. The manager sends a Get request for a known OID, or walks supported entries with GetNext or GetBulk where applicable.
2. The agent checks the security context and access rules, then replies with values or an error. The request ID identifies the corresponding operation.
3. A trap notification is unconfirmed at the protocol level. An inform requests a response. Polling and notifications can complement each other.

## Verify in an isolated lab

On your lab device, use an approved SNMPv3 authPriv setup to read one interface counter. Compare before and after an ordinary test packet sequence. Keep real credentials out of the record.

**Pitfall:** Use the correct instance index and access view. An unreachable agent or missing permission does not prove the device is down.

Primary references: [RFC 3411](https://www.rfc-editor.org/rfc/rfc3411), [RFC 3414](https://www.rfc-editor.org/rfc/rfc3414), and [RFC 3416](https://www.rfc-editor.org/rfc/rfc3416).

[Back to Protocols](../README.md)

# Syslog

Application layer. UDP 514 is a common transport and TCP 6514 is the default for Syslog over TLS. The message format and its transport are separate. Syslog provides event records, not continuous state polling.

## How it works

1. An originator creates an event with priority, timestamp, and available sender or application identifiers. Priority combines facility with severity.
2. A sender can pass it directly to a collector or through a relay. The chosen transport determines whether it is protected in transit.
3. The collector parses, stores, or forwards the event under the organization’s logging policy.

## Verify in an isolated lab

On a lab switch, create a normal state change on an unused interface. Compare the local show logging record with the collector entry. Confirm that clock synchronization makes timestamps comparable.

**Pitfall:** UDP does not guarantee arrival or order. A missing log can indicate transport or filtering trouble rather than proof the event did not happen.

Primary references: [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424), [RFC 5425](https://www.rfc-editor.org/rfc/rfc5425), and [RFC 5426](https://www.rfc-editor.org/rfc/rfc5426).

[Back to Protocols](../README.md)

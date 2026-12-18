# NTP

**NTP** (Network Time Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer over UDP. The usual NTP server port is 123. NTP synchronizes time using observations of clock offset and network delay rather than copying a display string or changing a device's time zone.

## How it works

1. The client records when it sends a timing request.
2. The server reports timing information for receipt and its reply. The client records the reply arrival time.
3. The four timing points allow the client to estimate delay and offset. The client evaluates sources before selecting one and adjusting its clock.

## Verify in an isolated lab

In a closed lab, configure an approved NTP source. Compare IOS clock output and show ntp associations. Record the selected source and synchronization state, not just whether a peer responds.

**Pitfall:** A reachable peer may not be selected. Unequal one-way delays can affect offset estimates. Stratum describes distance in the synchronization hierarchy, not a guarantee of accuracy.

Primary references: [RFC 5905](https://www.rfc-editor.org/rfc/rfc5905).

[Back to Protocols](../README.md)

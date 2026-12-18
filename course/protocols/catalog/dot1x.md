# IEEE 802.1X Port-Based Network Access Control

**IEEE** (Institute of Electrical and Electronics Engineers). [Abbreviation glossary](../../GLOSSARY.md).

**Supplemental access-control topic.** IEEE 802.1X governs access to a switch port or wireless network. The supplicant and local authenticator exchange EAP over LAN (EAPOL) at Layer 2 without TCP or UDP ports. A separate connection from the authenticator to a backend can use RADIUS.

## Normal operation

1. The endpoint acts as the supplicant, and the switch or access point acts as the authenticator.
2. They exchange EAP messages. A backend authentication server commonly evaluates those messages using the selected EAP method.
3. When authentication and policy checks succeed, the authenticator authorizes traffic on the controlled port. Otherwise, it keeps the port restricted according to policy.

## Verify in a lab

Use an isolated switch with a supported supplicant and authorized backend. Compare session state and server logs for permitted and denied test identities. Some Packet Tracer models cannot simulate this exchange.

[Primary reference: RFC 3748 on EAP](https://www.rfc-editor.org/rfc/rfc3748) · [Protocol index](../README.md)

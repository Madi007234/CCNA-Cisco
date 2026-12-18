# Terminal Access Controller Access-Control System Plus (TACACS+)

**TACACS+** (Terminal Access Controller Access-Control System Plus). [Abbreviation glossary](../../GLOSSARY.md).

**Supplemental AAA topic.** TACACS+ is an application-layer protocol used mainly for centralized administration of network devices. It normally uses TCP port 49. Unlike systems that combine authentication and authorization into one exchange, TACACS+ can perform authentication, authorization, and accounting separately.

## Normal operation

1. A network device requests authentication for an administrator session.
2. After authentication, the device can request authorization for a service or an individual administrative command.
3. If accounting is enabled, the device records activity such as session start and stop, according to policy.

## Verify in a lab

Use an isolated device, an authorized backend, and preapproved accounts with different roles. Compare server records for an allowed command and a denied command. Confirm that the device enforces the policy and records the event without exposing account secrets.

[Primary reference: RFC 8907](https://www.rfc-editor.org/rfc/rfc8907) · [Protocol index](../README.md)

# Remote Authentication Dial-In User Service (RADIUS)

**RADIUS** (Remote Authentication Dial-In User Service). [Abbreviation glossary](../../GLOSSARY.md).

**Supplemental AAA topic.** RADIUS is an application-layer protocol, commonly used to centralize authentication and authorization for network access. Classic RADIUS uses UDP port 1812 for authentication and authorization. Its separate accounting protocol uses UDP port 1813. These are modern assigned ports, not the older deployment conventions.

## Normal operation

1. A network device acting as the RADIUS client sends an Access-Request to the server.
2. The server evaluates its policy. It can send an Access-Challenge when more information is required.
3. Access-Accept can return access attributes, while Access-Reject denies the request. The network device enforces that result.

## Verify in a lab

Use an isolated server and approved test identities. Check authentication logs for one permitted and one denied attempt. Compare returned authorization with the device's actual access policy, and keep sensitive values out of notes.

[Primary references: RFC 2865](https://www.rfc-editor.org/rfc/rfc2865) and [RFC 2866](https://www.rfc-editor.org/rfc/rfc2866) · [Protocol index](../README.md)

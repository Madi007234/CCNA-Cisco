# RESTCONF

**RESTCONF** (RESTCONF Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer over HTTP with TLS, commonly TCP 443 when using the default HTTPS port. The server exposes resources modeled in YANG. JSON and XML are representations, while YANG defines the data structure.

## How it works

1. The authorized client verifies the server certificate and authenticates. It identifies the target resource by the RESTCONF data path.
2. A read-only GET selects that resource. An Accept header can request a supported YANG data representation.
3. The server returns an HTTP status and, when successful, the requested data. A failed operation may include structured error details.

## Verify in an isolated lab

On a prepared lab platform, read a known interface with existing read-only credentials and keep TLS certificate verification enabled. Compare the returned values with a local show command.

**Pitfall:** Do not assume every device implements the same YANG modules. Authentication, authorization and resource existence are distinct checks. Avoid write methods in a read-only exercise.

Primary references: [RFC 8040](https://www.rfc-editor.org/rfc/rfc8040) and [RFC 7950](https://www.rfc-editor.org/rfc/rfc7950).

[Back to Protocols](../README.md)

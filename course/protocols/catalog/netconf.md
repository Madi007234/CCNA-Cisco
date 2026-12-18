# NETCONF

**NETCONF** (Network Configuration Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer, commonly transported as an SSH subsystem on TCP 830. Messages use XML. YANG models may define the structures used for device data, but NETCONF and YANG are not the same thing.

## How it works

1. After transport setup and authentication, the two peers exchange hello messages and advertise capabilities.
2. The client sends a read-only RPC with a message identifier. The get operation can return configuration and state, while get-config reads a specified configuration datastore.
3. The server replies with the corresponding message identifier and either data or an RPC error. Candidate datastores and other functions depend on advertised capabilities.

## Verify in an isolated lab

In a prepared lab, read a small known configuration subtree and compare it to a local show command. Record the data path, capabilities and matching RPC message identifiers without exposing credentials.

**Pitfall:** Do not assume candidate or confirmed-commit support. Reading device state does not require sending edit-config or commit operations.

Primary references: [RFC 6241](https://www.rfc-editor.org/rfc/rfc6241), [RFC 6242](https://www.rfc-editor.org/rfc/rfc6242), and [RFC 7950](https://www.rfc-editor.org/rfc/rfc7950).

[Back to Protocols](../README.md)

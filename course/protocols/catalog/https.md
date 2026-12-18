# HTTPS

**HTTPS** (Hypertext Transfer Protocol Secure). [Abbreviation glossary](../../GLOSSARY.md).

**Conventional port:** 443. **Job:** carry HTTP with confidentiality, integrity, and server authentication.

1. For HTTP/1.1 or HTTP/2 over HTTPS, the client establishes TCP and then negotiates TLS. In HTTP/3, QUIC over UDP incorporates the TLS handshake.
2. The client verifies the certificate chain and verifies that the service identity matches the requested hostname.
3. After protection is established, the HTTP request and response travel inside the protected connection.
4. A TCP connection that opens but fails TLS validation suggests a different problem from routing or DNS. Inspect the requested name, certificate, and clock without disabling validation.

```mermaid
flowchart LR
    Name["Resolve host name"] --> Conn["Establish TCP or QUIC"]
    Conn --> Security["Negotiate protection and verify identity"]
    Security --> Request["Send HTTP request"]
    Request --> Status["Read response status"]
```

See [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) and [HTTP/3](https://www.rfc-editor.org/rfc/rfc9114).


[Protocol index](../README.md) · [Seven OSI layers](../04-osi-model.md)

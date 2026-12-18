# Transport Layer Security (TLS)

**TLS** (Transport Layer Security). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Between an application and its transport in a typical stack. TLS has no fixed port of its own. HTTPS commonly uses TLS over TCP 443.

## How it works

TLS protects application data in transit and can authenticate the peer. For ordinary HTTPS, the client checks that the server certificate chains to a trusted authority, is currently valid, and matches the hostname. Encryption without that identity check does not give the client the same assurance that it reached the intended server.

1. In TLS 1.3, the client sends ClientHello with supported settings and usually a key share. The server selects settings and replies in ServerHello.
2. The peers derive handshake keys. In a typical full certificate-based connection, the server then supplies its certificate and proof that it holds the associated private key. Most messages after ServerHello are encrypted.
3. After verifying the handshake and establishing application traffic keys, the peers exchange protected application records. A typical HTTPS connection then carries HTTP requests and responses.
4. The TLS handshake and its version are separate questions from whether the underlying TCP connection succeeded.

## Verify in a lab

In isolated Packet Tracer, compare a sample web connection with the HTTP/HTTPS options your simulated server exposes. Use Simulation to check the observable TCP connection and selected service port. Many models do not decode TLS certificates or handshake messages. If your model does not expose them, use the four-step trace above or inspect your own authorized HTTPS server with a browser's Security or Connection panel.

## Common pitfall

A destination port of 443 does not prove that TLS succeeded or that a certificate is trusted. Verify both the negotiated protection and the peer identity in a real browser or endpoint log when those details matter.

## Primary reference

- [RFC 8446: The TLS Protocol Version 1.3](https://www.rfc-editor.org/rfc/rfc8446.html)

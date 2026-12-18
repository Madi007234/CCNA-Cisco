# QUIC

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 4 transport implemented over UDP. HTTP/3 commonly uses QUIC over UDP 443.

## How it works

QUIC uses UDP datagrams but adds its own connection establishment, congestion control, loss recovery, and ordered streams. The delivery properties come from QUIC, not from UDP. QUIC integrates TLS 1.3 into its handshake rather than wrapping a conventional TCP connection.

1. The client sends QUIC Initial packets in UDP datagrams. During setup, client and server exchange TLS handshake data and establish keys.
2. After setup, applications use QUIC streams. Bytes are ordered within a stream. Independent streams do not wait solely because bytes are missing on a different stream, though they still share the connection's available capacity and congestion control.
3. QUIC acknowledges packets and can send lost stream data in new packets. Unlike TCP, there is no SYN, SYN-ACK, ACK exchange on the wire.
4. Applications decide what runs on a QUIC connection. HTTP/3 is one example, not another name for QUIC itself.

## Verify in a lab

Use a private Packet Tracer network to compare visible UDP and TCP exchanges. Establish a baseline by opening a local HTTP page and locating the TCP handshake. Packet Tracer normally does not emulate enough of QUIC to show a QUIC or HTTP/3 handshake. To confirm HTTP/3 operationally, use your own HTTP/3-capable server and look for `h3` in the browser's Network protocol column. No public site is required for the exercise.

## Common pitfall

UDP destination port 443 alone does not identify a valid QUIC exchange. Use protocol-aware capture observations, server logs, or negotiated HTTP version before drawing that conclusion.

## Primary reference

- [RFC 9000: QUIC transport](https://www.rfc-editor.org/rfc/rfc9000.html), [RFC 9001: Using TLS to Secure QUIC](https://www.rfc-editor.org/rfc/rfc9001.html), and [RFC 9114: HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)

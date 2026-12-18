# Transmission Control Protocol (TCP)

**TCP** (Transmission Control Protocol). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 4 transport. Ports identify endpoints. Common examples include TCP 80 for plain HTTP and TCP 443 for HTTPS.

## How it works

TCP offers a reliable, ordered byte stream. It does not preserve application message boundaries. A client usually uses a temporary source port and a known server destination port. The endpoint IP addresses, ports, and transport protocol help identify the connection.

1. The client sends a SYN with its starting sequence number and may advertise options such as Maximum Segment Size (MSS).
2. The server responds with SYN-ACK, acknowledging the client's SYN and announcing its own initial sequence number.
3. The client sends an ACK. After setup, sequence and acknowledgment numbers track byte positions. Acknowledgments and retransmission help recover from loss.
4. The receiver's advertised window limits what it is prepared to accept. Congestion control separately influences how much the sender puts into the network.

## Verify in a lab

Connect a Packet Tracer PC and a server, enable HTTP on the server, and open the server's IPv4 address from the PC browser. In Simulation, show TCP and HTTP. Identify SYN, SYN-ACK, ACK, then compare the source and destination ports in the first request and response. Check that the server port remains the same while its role changes from destination to source.

## Common pitfall

A completed handshake proves that a TCP connection opened. It does not prove that the application accepted the request or returned a valid page. Compare the transport events with the application result.

## Primary reference

- [RFC 9293: Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293.html)

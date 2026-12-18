# User Datagram Protocol (UDP)

**UDP** (User Datagram Protocol). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Layer 4 transport. Ports identify endpoints. Examples include UDP 53 for many DNS queries and UDP 67/68 for DHCPv4.

## How it works

UDP carries individual datagrams with a small header and does not open a transport connection first. It does not, by itself, acknowledge delivery, recover loss, or restore order. Applications can choose to add those behaviors. The UDP Length field includes the eight-byte UDP header and its data.

1. The application creates one datagram for a destination service. UDP adds source and destination ports, length, and a checksum field.
2. IP carries the datagram toward the destination. Unlike TCP, UDP does not exchange SYN messages before sending application data.
3. If the receiver accepts it, the destination port identifies the local application endpoint.
4. If a response is needed, the application sends another datagram. A DNS client can use its own timer to retry a query if it does not receive a response, but that retry is not provided by UDP.

## Verify in a lab

In Packet Tracer, configure a local DNS server and a PC that uses it. Open a hostname mapped to a lab web server. In Simulation, inspect the DNS request and response before the HTTP exchange. Check the destination port and transport protocol if your model exposes them. Then distinguish those events from the TCP connection for HTTP.

## Common pitfall

UDP traffic can still be bidirectional and stateful at the application layer. Do not infer TCP merely because you see a reply. Likewise, no reply can mean the request was lost, the response was lost, or the application simply did not answer.

## Primary reference

- [RFC 768: User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768.html)

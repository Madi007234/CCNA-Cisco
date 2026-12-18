# 14. Transport Layer

**Goal:** Match TCP and UDP to application needs and identify both ports in a trace.

## Transport endpoints

IP delivers packets between addresses. The Transport Layer distinguishes traffic between processes. For example, two clients can use the same server at 192.0.2.40:443. Client applications usually have different ephemeral source ports.

| Property | TCP | UDP |
| --- | --- | --- |
| Data model | Byte stream between two endpoints | Separate datagrams |
| Setup | Usually SYN, SYN-ACK, ACK | No transport handshake |
| Delivery and order | Sequence numbers, ACKs, retransmission | No built-in guarantee of delivery or order |
| Control | Flow control and congestion control | The application or protocol above UDP supplies what it needs |
| Example | File transfer, HTTPS over TCP | Many DNS queries and real-time streams |

UDP is not always faster. A protocol can add reliability above UDP, as QUIC does. TCP is a stream and does not preserve application message boundaries.

## Follow a TCP connection

Client 192.0.2.10:51000 connects to server 192.0.2.40:443.

1. The client sends SYN with initial sequence number 100.
2. The server sends SYN-ACK with acknowledgment number 101, because SYN consumes one sequence number.
3. The client acknowledges the server's SYN. Application traffic can now flow.
4. An ACK normally specifies the next byte expected. If the receiver starts at byte 101 and gets 100 consecutive bytes, it next expects byte 201.

The receiver window helps avoid overwhelming the receiver. Congestion control helps manage the load on the network. These solve different problems.

## How it works

```mermaid
flowchart LR
    A["Client sends SYN"] --> B["Server returns SYN-ACK"]
    B --> C["Client sends ACK"]
    C --> D["Application bytes flow"]
```

1. The initiating SYN's port pair is 51000 to 443 and its sequence number is 100.
2. The server reverses the port pair and acknowledges sequence position 101. Suppose it chooses its own initial sequence number 700.
3. The client acknowledges 701. When it sends 100 application bytes starting at sequence 101, the server can acknowledge 201 after receiving all of them in order.

**Verify the trace:** Pause on the first three TCP PDUs in Simulation Mode. Check the flags and the directions of the source and destination ports. If the tool shows relative sequence numbers, inspect the increment between SYN and the next expected byte, not the exact sample numbers.

## Packet Tracer practice

1. Enable HTTP on a lab server. Open its page from a PC using the IPv4 address so DNS does not affect the test.
2. In Simulation Mode, show TCP and HTTP. Find the first SYN. Record its source and destination IPs, its ephemeral source port, and destination port 80.
3. Find the reply and verify that the roles of the addresses and ports reverse.
4. If a lab DNS server is available, examine its queries separately. A small query may use UDP, but DNS can use TCP too.

## Troubleshooting

- **SYNs repeat without a reply:** Check the IP, port, routes, and filtering. Repetition alone does not identify the cause.
- **A reset arrives:** The endpoint may be reachable, but the destination port is closed or the connection was rejected.
- **The handshake completes but the page fails:** Check the application protocol and the server response.

## Self-check

- How does the sender specify the destination process? **By selecting the transport protocol and destination port.**
- How does TCP handle missing acknowledgment of data? **It uses its retransmission mechanisms.**
- Does TCP preserve the boundaries of application writes? **No.** The application frames messages in the byte stream.

Sources: [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293), [RFC 768](https://www.rfc-editor.org/rfc/rfc768).

## Transport choices

- [**TCP** (Transmission Control Protocol)](../protocols/catalog/tcp.md) - Trace reliable ordered delivery and retransmission.
- [**UDP** (User Datagram Protocol)](../protocols/catalog/udp.md) - Compare independent datagrams without a transport handshake.
- [QUIC](../protocols/catalog/quic.md) - See how a secure multiplexed transport uses UDP datagrams.

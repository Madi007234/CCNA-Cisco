# The seven OSI layers

The OSI model is a reasoning tool. It separates what the application asks for from how a local link carries bytes. Real implementations do not always have seven separate pieces of software. Use the model to identify which evidence to collect before changing a network. See the [ITU-T X.200 reference model](https://www.itu.int/rec/T-REC-X.200-199407-I/en).

| Layer | Name | Main job | Observable example |
| ---: | --- | --- | --- |
| 7 | Application | Defines what a network service does and how it interprets requests | An HTTP status, a DNS response, an SMTP transaction |
| 6 | Presentation | Describes representation, encoding, and transformations | Character encoding, serialization, or encryption as a function |
| 5 | Session | Organizes a conversation and keeps track of its state | Starting, resuming, or closing an application session |
| 4 | Transport | Delivers data between processes using ports | TCP sequence and acknowledgment numbers, or a UDP datagram |
| 3 | Network | Addresses and forwards packets between networks | IPv4 or IPv6 addresses, next hop, TTL or Hop Limit |
| 2 | Data link | Delivers frames on one link and through a switched LAN | Source and destination MAC, VLAN tag, frame check |
| 1 | Physical | Moves signals across copper, fiber, or radio | Link state, signal, and negotiated speed |

Presentation and session describe **functions**. TLS, HTTP, and applications can implement some of those functions together. Do not force TLS, a login session, or QUIC into a one-to-one OSI mapping. TCP ports name software endpoints, while switch ports are physical or logical interfaces.

## Encapsulation and decapsulation

```mermaid
flowchart LR
    A["7 Application request"] --> B["6 Representation"]
    B --> C["5 Conversation state"]
    C --> D["4 TCP segment or UDP datagram"]
    D --> E["3 IP packet"]
    E --> F["2 Ethernet frame"]
    F --> G["1 Signals"]
```

The sender adds the required headers as data moves down the stack. The receiver interprets and removes those headers from the bottom up. A router normally removes the incoming link-layer frame, forwards the IP packet, reduces TTL or Hop Limit, and builds a new frame for the next link. A switch normally keeps forwarding the frame within its VLAN without routing the IP packet. NAT or a proxy can change details, so these are normal forwarding rules, not universal invariants.

## Follow one HTTPS request

Assume a workstation at `192.0.2.10/24` uses gateway `192.0.2.1` and a test web server on another subnet at `198.51.100.20`. Use these documentation addresses in an isolated lab.

1. **Application:** If the hostname is not cached, DNS resolves it to an address. The browser asks for a path such as `/index.html` only once it has the right connection.
2. **Transport and security:** For HTTPS over HTTP/1.1 or HTTP/2, TCP establishes a connection, then TLS negotiates protection and the client checks the certificate for the requested name. HTTP/3 instead uses QUIC over UDP with integrated TLS.
3. **Network:** The host checks its route and sees that the destination is not local. The IP destination stays the server address for ordinary routing.
4. **Data link:** The host learns the IPv4 gateway's MAC with ARP when needed. The frame's destination MAC belongs to the gateway, not the remote web server.
5. **Physical:** Bits travel along the active medium. The same exchange is framed again for each routed link. At the destination, the server passes the received data back up the stack.

## Lab - predict what will change at a router

Build two subnets with one router and one test host on each side. Send a single ping in Packet Tracer Simulation mode and inspect the outgoing packets on both router interfaces.

| Question | Expected observation |
| --- | --- |
| Which MAC does the sender resolve? | The local gateway's MAC, if the destination is remote |
| What changes at the router? | The frame MAC addresses and the packet's TTL or Hop Limit |
| What stays the same in ordinary routing? | The source and destination IP addresses when NAT is not used |
| Does a successful ping prove HTTPS works? | No. Application availability and certificate validation require their own checks |

Start troubleshooting where the evidence fails. No link is a different problem from an incorrect VLAN. A valid IP route is a different result from a working TCP service. A browser certificate error is different from an unreachable server.

## Runnable example - decide what ARP will resolve

```python
from ipaddress import ip_address, ip_interface

client = ip_interface("192.0.2.10/24")
gateway = ip_address("192.0.2.1")
destination = ip_address("198.51.100.20")

arp_target = destination if destination in client.network else gateway
print("Ethernet next-hop resolution:", arp_target)
print("IP destination:", destination)
```

The prefix turns the client address into a directly connected network. The membership check chooses the address to resolve on that network. The IP destination is independent of the ARP target. This code opens no network connections. Change the destination to `192.0.2.25` and predict the output before running it.

Continue with the [protocol index](README.md), [link and addressing](01-link-and-addressing.md), or [application and management protocols](05-application-and-management.md).

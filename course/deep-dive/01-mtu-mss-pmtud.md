# Deep Dive 01. MTU, TCP MSS, and Path MTU Discovery

A connection can complete its handshake and still stall when it sends a large response. Before blaming the application, check whether the path can carry the packets it is trying to send.

## Keep three sizes separate

| Quantity | What it measures | Example |
| --- | --- | --- |
| IP MTU on a link | Largest IP packet the link can carry in one piece | 1,500 bytes on a common Ethernet link |
| Path MTU (PMTU) | Smallest IP MTU on the current path in one direction | 1,400 bytes if one outgoing interface has that limit |
| TCP Maximum Segment Size (MSS) | Largest TCP data payload a peer advertises it is prepared to receive in a segment | 1,460 bytes over IPv4 on a 1,500-byte link with fixed headers |

IP MTU counts the IP header and payload, not the Ethernet header or FCS. TCP MSS counts only TCP data. With a 20-byte IPv4 header and a 20-byte TCP header, the baseline MSS associated with a 1,500-byte limit is `1500 - 20 - 20 = 1460`. With IPv6 and no extension headers, the corresponding calculation is `1500 - 40 - 20 = 1440`. Advertised MSS is not a path measurement. Each endpoint advertises a receive limit in its own SYN. A sender also respects its own path constraints. TCP and IP options can consume extra space, so the actual data carried in a packet can be smaller than the baseline calculation. [RFC 6691: TCP MSS and header options](https://www.rfc-editor.org/rfc/rfc6691.html)

```mermaid
flowchart LR
    A["Sender with MTU 1500"] --> B["Router with egress MTU 1400"]
    B --> C["Receiver"]
    B --> D["ICMP size feedback"]
    D --> A
```

## Worked trace: 1,500-byte access links and a 1,400-byte bottleneck

Assume a route from PC-A to PC-B passes through one router. The sender can initially emit 1,500-byte IP packets, the router's outgoing IP MTU is 1,400 bytes, and the receiver's local interface has a 1,500-byte MTU. The following IPv4 lengths assume no IP options.

| Event | Evidence | What it means |
| --- | --- | --- |
| TCP SYN and SYN-ACK | Both hosts advertise MSS 1,460 in this example | Each is advertising a receive limit, not proving a 1,500-byte path |
| First full-size data packet | IPv4 total length 1,500, DF set | The router cannot send it out a 1,400-byte interface as one packet |
| Feedback from router | ICMP Destination Unreachable, type 3 code 4, next-hop MTU 1,400 when supplied | The packet was discarded because it needed fragmentation but DF prohibited it |
| Sender adapts | Future IPv4 packets in that direction fit within 1,400 bytes | With fixed 20-byte IP and TCP headers, at most 1,360 bytes of TCP data fit per packet |

With IPv4 and DF clear, a router may fragment rather than return this particular error, so a successful fragmented ping does not measure the unfragmented PMTU. With IPv6, a router never fragments packets in transit. It drops an oversized packet and returns ICMPv6 Packet Too Big, type 2. The sender can then reduce the size of future packets. The baseline TCP data size for an IPv6 PMTU of 1,400 is `1400 - 40 - 20 = 1340` bytes, before accounting for TCP options or IPv6 extension headers. [RFC 1191: IPv4 Path MTU Discovery](https://www.rfc-editor.org/rfc/rfc1191.html), [RFC 8201: IPv6 Path MTU Discovery](https://www.rfc-editor.org/rfc/rfc8201.html)

## Isolated lab: Find the IPv4 limit with real pings

Use only a network you own or an isolated course lab. Connect PC-A and PC-B to separate router ports, directly if your interfaces support it or through separate switches. Do not attach this topology to production or public networks.

| Device and interface | IPv4 address | Default gateway |
| --- | --- | --- |
| PC-A | 192.168.61.10/24 | 192.168.61.1 |
| R1 GigabitEthernet0/0 | 192.168.61.1/24 | Not applicable |
| R1 GigabitEthernet0/1 | 192.168.62.1/24 | Not applicable |
| PC-B | 192.168.62.10/24 | 192.168.62.1 |

First verify a small ping in both directions. On a model or lab image that supports it, lower the IPv4 MTU of the port toward PC-B. Adapt interface names to your device, record the old setting, and restore it when finished.

```text
configure terminal
interface gigabitEthernet 0/1
 ip mtu 1400
end
show ip interface gigabitEthernet 0/1
show ip route
```

From a Windows test host, send two Echo Requests with DF set. Permit ICMP Echo for the two test endpoints under your lab's existing policy. Do not disable a host firewall globally.

```powershell
ping /4 /f /l 1372 /n 2 192.168.62.10
ping /4 /f /l 1373 /n 2 192.168.62.10
```

The first sends a 1,400-byte IPv4 packet: `1372 + 8 ICMP + 20 IPv4`. The second sends 1,401 bytes. With the stated routes, no extra headers, and normal ICMP handling, 1,400 fits while 1,401 does not. An early transmission error can also come from cached PMTU information on the source, so use a capture to distinguish a local refusal from an ICMP message sent by R1. If a capture is available on your test host, compare the original packet's total length and DF bit with the ICMP feedback. [Microsoft Learn: ping options](https://learn.microsoft.com/en-gb/windows-server/administration/windows-commands/ping), [Cisco IOS IP Application Services Command Reference](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipapp/command/iap-cr-book.pdf#page=71)

## Diagnostic reasoning

If small traffic works but larger DF probes fail, do not conclude that TCP is broken. Check the outgoing IP MTU, the returned ICMP message, and whether the problem is directional. If the router reports an error but the sender never sees it, inspect authorized existing rules and captures to find where the feedback stops. Correct the path or policy only through your lab's normal configuration process. Not every timeout is an MTU problem. For example, if even the small probe fails, verify addresses, routes, link state, and whether the peer answers Echo Requests first.

Packet Tracer may omit the `ip mtu` command, DF probes, TCP MSS details, or exact ICMP error behavior depending on the simulated device. If it cannot show the boundary, use the table as a manual trace or run the exercise on isolated hardware. Do not compare a desktop Wireshark capture against wire sizes without considering capture location and interface offloads.

**Try it:** Repeat the byte calculation for a 1,450-byte bottleneck. The largest IPv4 Echo payload with fixed headers is 1,422 bytes, and the baseline TCP data limit is 1,410 bytes. For IPv6 with no extension headers, the baseline TCP data limit is 1,390 bytes.

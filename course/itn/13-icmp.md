# 13. ICMP

**Goal:** Use ping and traceroute to check an IP path without treating them as application tests.

## What ICMP tells you

ICMP reports delivery conditions and network-layer errors. A ping sends an Echo Request and waits for an Echo Reply. A successful ping confirms that ICMP traffic made the round trip at that moment. It does not prove that HTTPS or DNS is working.

| Message | What it tells you |
| --- | --- |
| Echo Reply | The destination answered the echo request |
| Destination Unreachable | A host or router could not deliver the packet and reports a reason |
| Time Exceeded | TTL or Hop Limit expired, a common reply from an intermediate router in traceroute |
| Packet Too Big | ICMPv6 reports that the packet exceeds the path's permitted MTU at that hop |

IPv6 also depends on ICMPv6 for Neighbor Discovery. Blocking all ICMPv6 can break normal IPv6 traffic.

## Why traceroute shows hops

The tool sends probes with TTL or Hop Limit values of 1, 2, 3, and so on. A router decreases that value. If it expires in transit, the router discards the probe and may return Time Exceeded. The tool can then show the replying hop. Windows `tracert` normally uses ICMP Echo. Other versions can use UDP, ICMP, or TCP. An asterisk means no reply to that probe, not necessarily a break in the forwarding path.

## How it works

```mermaid
flowchart LR
    A["PC sends a probe with TTL 1"] --> B["R1 returns Time Exceeded"]
    B --> C["PC sends a probe with TTL 2"]
    C --> D["R2 returns Time Exceeded"]
    D --> E["Later probe reaches the destination"]
```

1. The first router reduces TTL 1 to zero. The original probe stops there, and R1 may send Time Exceeded back to the source.
2. With TTL 2, the probe passes R1 and expires at R2. The second Time Exceeded can reveal the next hop.
3. A probe with enough TTL reaches the destination. An ICMP Echo probe expects Echo Reply there. A UDP traceroute may instead end with an unreachable-port response.

**Verify the trace:** Run `tracert 192.168.20.10` from PC-A in the two-router lab and compare the reported hops with the diagram. Then test plain ping. If a hop does not reply but later hops do, report that as a missing response from one hop, not a broken path.

## Practice with a two-router lab

In PC-A - R1 - R2 - PC-B, confirm interface state and addressing first.

1. From PC-A, run `ping 192.168.10.1` if .1 is its gateway.
2. Run `ping 192.168.20.10` for PC-B. Use Windows `tracert 192.168.20.10` or Cisco IOS `traceroute 192.168.20.10`.
3. If the address works, try a hostname. If the address works but the name does not, check DNS separately.
4. In a copy of the lab, temporarily remove the return route on R2 and note the effect. The request can arrive while the reply cannot return. Restore the route afterward.

## Troubleshooting

- **Gateway ping fails:** Check the cable, interface, mask, VLAN, and local ICMP policy.
- **Gateway replies, remote host does not:** Verify the routes in both directions.
- **Ping succeeds but the site does not open:** Check DNS, the TCP port, TLS, or the service itself.
- **A hop shows '*' but later hops reply:** That router may forward packets without answering the probe.

## Self-check

1. At which layer does ICMP operate? **The Network Layer.**
2. What reply can show the next intermediate hop? **Time Exceeded when the probe's TTL or Hop Limit expires.**
3. Does no Echo Reply mean the host is off? **No.** Traffic may be filtered, lost, or unable to return.

Sources: [RFC 792](https://www.rfc-editor.org/rfc/rfc792), [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443).

## Network diagnostics

- [**ICMPv4** (Internet Control Message Protocol for IPv4)](../protocols/catalog/icmpv4.md) - Interpret Echo, Destination Unreachable, and Time Exceeded.
- [**ICMPv6** (Internet Control Message Protocol for IPv6)](../protocols/catalog/icmpv6.md) - Compare IPv6 diagnostics, including Packet Too Big.

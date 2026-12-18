# Routing Information Protocol (RIP)

**RIP** (Routing Information Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Historical routing topic.** RIPv2 is an IPv4 distance-vector routing protocol. It exchanges Layer 3 reachability information using UDP destination port 520 at Layer 4. Its metric is hop count. A metric of 16 means unreachable, so usable paths are limited to 15 hops.

## Normal operation

1. A router advertises known IPv4 prefixes and their metrics to neighbors. RIPv2 normally uses multicast address 224.0.0.9 on a shared segment.
2. A receiving router adjusts the advertised metric for its incoming link and compares the result with its current route information.
3. Periodic updates refresh routes. Expired routes become unreachable unless valid updates arrive.

## Verify in a lab

Connect isolated routers and give each a different LAN. Compare `show ip protocols` and `show ip route rip`. Remove one lab link and observe convergence without assuming the old route disappears instantly.

[Primary reference: RFC 2453](https://www.rfc-editor.org/rfc/rfc2453) · [Protocol index](../README.md)

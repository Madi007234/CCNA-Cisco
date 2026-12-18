# 11. IPv4 Addressing

**Goal:** Read IPv4 prefixes, find subnet boundaries, and create a VLSM address plan.

## Read the prefix

IPv4 has 32 bits. A /26 leaves six host bits, so each subnet holds 64 addresses. On an ordinary /26 LAN, reserve the network and directed broadcast addresses.

For 192.168.44.77/26, the mask is 255.255.255.192. The block size is 256 - 192 = 64. The final octet 77 falls in the 64-127 block. The network address is 192.168.44.64, broadcast is 192.168.44.127, and hosts can use .65-.126.

| Prefix | Mask | Total addresses | Usable addresses on an ordinary LAN |
| --- | --- | ---: | ---: |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |

Point-to-point /31 links are a separate case, and a /32 identifies one address. The ordinary LAN rule of subtracting two does not apply to those prefixes.

## VLSM worked example

Divide 192.168.50.0/24 for 50, 24, and 10 interfaces, already including gateways. Allocate the largest block first.

| LAN | Required | Network | Example gateway | Last usable | Broadcast |
| --- | ---: | --- | --- | --- | --- |
| A | 50 | 192.168.50.0/26 | .1 | .62 | .63 |
| B | 24 | 192.168.50.64/27 | .65 | .94 | .95 |
| C | 10 | 192.168.50.96/28 | .97 | .110 | .111 |

Use an aligned network boundary, not just the next address you notice is free. For example, .70 is not a /27 network boundary.

## Unicast, broadcast, and multicast

Unicast targets one destination. IPv4 broadcast targets the relevant broadcast domain, subject to forwarding policy. Multicast targets members of a group. The RFC 1918 private ranges are 10.0.0.0/8, 172.16.0.0/12, and 192.168.0.0/16. Private addresses are not globally routed as public addresses. The 127.0.0.0/8 range is reserved for loopback.

## How it works

```mermaid
flowchart TD
    A["Read destination and subnet mask"] --> B["Compare network prefixes"]
    B --> C{"On the same subnet?"}
    C -->|Yes| D["Resolve the destination MAC"]
    C -->|No| E["Resolve the gateway MAC"]
    D --> F["Send the IP packet in a frame"]
    E --> F
```

1. PC1 at 192.168.50.66/27 finds its own network by applying the mask: .66 belongs to the .64-.95 block.
2. The PC applies the same mask to .70. It gets .64 again and resolves .70 directly with ARP.
3. The destination .100 instead falls in the .96-.127 block under PC1's mask. PC1 sends the frame to its local gateway .65, keeping .100 as the destination IP.

**Verify the trace:** Ping .70 and .100 from PC1 in Simulation Mode. The ARP target should be .70 for the local test and .65 for the routed test if those entries are not already cached. A /24 misconfiguration makes PC1 try to resolve .100 directly.

## Practice and troubleshooting

1. On one LAN, assign PC1 .66/27 and PC2 .70/27, both from 192.168.50.0/24. They are in .64/27 and can exchange traffic without a gateway.
2. Add router interface .65/27 and a second LAN with PC3 .100/28 and gateway .97/28.
3. Check `ipconfig` on PC1 and `show ip interface brief` on R1. Test within each segment, then between them.
4. Temporarily change PC1 to /24. It treats .100 as on-link and tries ARP locally instead of forwarding the IP packet to its gateway. In this lab with no Proxy ARP, the request gets no reply. Restore /27.

When addresses look similar, apply each machine's mask before concluding they share a subnet. A successful local ping does not prove that the gateway is correct.

## Self-check

- Network and broadcast for 192.168.50.106/28? **.96 and .111.**
- Is /28 enough for 15 interfaces on an ordinary LAN? **No.** It provides 14 usable addresses.
- How does a host address its first frame to an off-link destination? **It uses the gateway's MAC but keeps the remote destination IP in the packet.**

Source: [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918).

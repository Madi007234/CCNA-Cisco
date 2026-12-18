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

## IPv4 subnetting step by step

Use the prefix to answer three questions: where does the subnet start, how large is it, and which addresses can you assign?

1. **Count host bits.** IPv4 has 32 bits, so `/27` leaves `32 - 27 = 5` host bits. The block contains `2^5 = 32` addresses.
2. **Find the block boundary.** For `/27`, the mask is `255.255.255.224` and the last-octet step is `256 - 224 = 32`. The boundaries are 0, 32, 64, 96, and so on. Start at the greatest boundary that does not exceed the address's final octet.
3. **Find the range.** The next boundary minus one is the broadcast address for an ordinary LAN. The assignable host range is between the network and broadcast addresses. Use `2^host_bits - 2` for ordinary IPv4 LANs. A /31 on a point-to-point link uses both addresses, and a /32 identifies one address rather than a LAN.

### Example: locate an existing host

For `198.51.100.77/27`, 77 falls in the 64–95 block:

| Field | Value |
| --- | --- |
| Network | `198.51.100.64/27` |
| Usable hosts | `198.51.100.65` through `198.51.100.94` |
| Broadcast | `198.51.100.95` |
| Host capacity | 30 |

### Example: allocate different-sized subnets with VLSM

Variable Length Subnet Masking (VLSM) lets each segment use a prefix sized for its own needs. Start with the largest host requirement. Count the gateway as a host if it is not already included. For each segment, pick the smallest aligned block that fits. For `192.0.2.0/24`:

| Need | Network | Assignable range | Broadcast |
| --- | --- | --- | --- |
| 60 hosts | `192.0.2.0/26` | `.1`–`.62` | `.63` |
| 28 hosts | `192.0.2.64/27` | `.65`–`.94` | `.95` |
| 12 hosts | `192.0.2.96/28` | `.97`–`.110` | `.111` |
| Two lab link endpoints using /30 | `192.0.2.112/30` | `.113`–`.114` | `.115` |

Leave the rest unassigned until you know why you need it. An available address is not necessarily a valid subnet boundary.

### Verify the arithmetic with Python

```python
from ipaddress import ip_interface, ip_network

network = ip_interface("198.51.100.77/27").network
assert str(network.network_address) == "198.51.100.64"
assert str(network.broadcast_address) == "198.51.100.95"
assert network.num_addresses - 2 == 30

parent = ip_network("192.0.2.0/24")
plan = [ip_network(p) for p in ("192.0.2.0/26", "192.0.2.64/27", "192.0.2.96/28", "192.0.2.112/30")]
assert all(p.subnet_of(parent) for p in plan)
assert all(not a.overlaps(b) for i, a in enumerate(plan) for b in plan[i + 1:])
```

### IPv4 practice tasks

1. Find the network, broadcast, usable range, and capacity for `203.0.113.130/26`.
2. Split `192.0.2.0/24` into four equal subnets. Give their network addresses and usable capacity.
3. Design a non-overlapping plan inside `198.51.100.0/24` for 100, 45, and 18 hosts. Show the prefix chosen for each segment and the total number of unused addresses outside your allocated blocks.

<details>
<summary>Check your answers</summary>

1. `203.0.113.128/26`, broadcast `.191`, hosts `.129` to `.190`, capacity 62.
2. `192.0.2.0/26`, `192.0.2.64/26`, `192.0.2.128/26`, and `192.0.2.192/26`. Each has 62 usable addresses.
3. One valid plan: `198.51.100.0/25`, `198.51.100.128/26`, and `198.51.100.192/27`. The blocks consume 128 + 64 + 32 = 224 addresses. The remaining 32 begin at `198.51.100.224/27`.

</details>

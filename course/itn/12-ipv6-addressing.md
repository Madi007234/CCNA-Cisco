# 12. IPv6 Addressing

**Goal:** Shorten IPv6 notation, distinguish global unicast and link-local addresses, and configure two /64s with a SLAAC check.

## Notation and scope

IPv6 has 128 bits in eight 16-bit groups. Convert `2001:0db8:000a:0001:0000:0000:0000:0010` to `2001:db8:a:1::10`. Drop leading zeros in each group. Use `::` to replace a run of zero groups only once per address.

| Type | Example | Scope |
| --- | --- | --- |
| Global unicast format | 2001:db8:10:1::10 | Unicast format used in the lab. 2001:db8::/32 is for documentation, not public traffic |
| Link-local | fe80::1 | Local link only, not forwarded from one link to another |
| Multicast | ff02::1 | All IPv6 nodes on the link |
| Loopback | ::1 | The host itself |

IPv6 has no broadcast. Neighbor Discovery relies on ICMPv6 and uses multicast for several functions. IPv6 does not use IPv4's ARP.

## Configure R1

Use a separate /64 per LAN. The `ipv6 unicast-routing` command enables IPv6 forwarding. Check the interface names on your IOS model.

```text
configure terminal
ipv6 unicast-routing
interface gigabitEthernet 0/0
 ipv6 address 2001:db8:10:1::1/64
 ipv6 address fe80::1 link-local
 no shutdown
 exit
interface gigabitEthernet 0/1
 ipv6 address 2001:db8:10:2::1/64
 ipv6 address fe80::1 link-local
 no shutdown
end
show ipv6 interface brief
show ipv6 route
```

The same link-local can be used on two separate links, provided it is unique on each link. For a static host address in the first LAN, use `2001:db8:10:1::10/64` with gateway `fe80::1`. A router using a link-local next hop in a static route must identify the outgoing interface.

For SLAAC, enable Auto Config on a host. A Router Advertisement (RA) carries router information and may advertise the prefix. If the prefix is advertised for autonomous configuration, the host can form an address. DHCPv6 can provide other settings, but the host learns its default router from RA, not DHCPv6.

## How it works

```mermaid
flowchart LR
    A["Host gains a link-local address"] --> B["Router Advertisement"]
    B --> C["Host forms an address with SLAAC"]
    C --> D["Neighbor Discovery finds the next-hop MAC"]
    D --> E["IPv6 traffic follows the selected route"]
```

1. A host can communicate on its own link using a link-local address before it has an address from the lab's global unicast prefix.
2. An eligible Router Advertisement supplies prefix information and can identify R1 as a default router. In LAN 2, the host uses the /64 prefix `2001:db8:10:2::/64` to form its SLAAC address.
3. When PC2 sends a packet outside that /64, the destination IP remains the remote host's address. ICMPv6 Neighbor Solicitation and Neighbor Advertisement can resolve the router's link-layer address for the first hop.

**Verify the trace:** Leave Auto Config on PC2 and check its acquired address and default gateway in IP Configuration. Ping a remote IPv6 host, then inspect `show ipv6 neighbors` on R1. Compare the neighbor entries with the MAC addresses of directly attached devices.

## Practice and troubleshooting

1. Use a static IPv6 address for PC1 and Auto Config on PC2 in the second LAN. PC2 should get an address starting with `2001:db8:10:2:`. The host chooses the rest of the address.
2. From PC1, ping `2001:db8:10:1::1`, then PC2's IPv6 address.
3. After sending traffic, use `show ipv6 neighbors` on R1 to check IPv6-to-link-layer mappings.
4. If PC2 has only a `fe80::` address, check IPv6 on R1, interface state, Router Advertisements, and Auto Config. Link-local alone does not imply routed connectivity.

## Self-check

- How many /64s fit in a /60? **16**, because four bits are available for the subnet ID.
- Does R1 forward traffic to `fe80::20` onto another link? **No**, link-local scope does not cross a router.
- Why is `2001:db8::a::20` invalid? **Two uses of `::` make the missing groups ambiguous.**

Sources: [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291), [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861), [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862).

## IPv6 address assignment

- [**NDP** (Neighbor Discovery Protocol)](../protocols/catalog/ndp.md) - Follow Router Advertisements and neighbor resolution.
- [**SLAAC** (Stateless Address Autoconfiguration)](../protocols/catalog/slaac.md) - Build an address from an advertised prefix.
- [**DHCPv6** (Dynamic Host Configuration Protocol for IPv6)](../protocols/catalog/dhcpv6.md) - Compare stateful allocation and stateless options. IPv6 hosts learn their default router from Router Advertisements.

## Global, local, and multicast addresses

- **Global unicast:** Current ordinary global unicast allocation is within 2000::/3. A global-looking address does not guarantee reachability. For example, 2001:db8::/32 is reserved for documentation.
- **Unique local:** FC00::/7 is the ULA block. For local generation, set the L bit to 1, giving FD00::/8. FC00::/8 has the L bit clear and the method for assigning it is not defined by RFC 4193. In a real design, generate a pseudo-random 40-bit Global ID rather than adopting a copied example.
- **Solicited-node multicast:** Join the group made from FF02::1:FF00:0/104 and the final 24 bits of the assigned unicast or anycast address. Neighbor Discovery can use it for a solicitation. The group is link-local in scope and multiple addresses can map to the same group.

## Worked modified EUI-64 example

1. Start with the invented MAC address `00:1a:2b:3c:4d:5e`.
2. Insert `ff:fe` between the first and last three octets. Result: `00:1a:2b:ff:fe:3c:4d:5e`.
3. Flip the universal or local bit in the first octet. `00 XOR 02 = 02`. The interface identifier is `021a:2bff:fe3c:4d5e`.
4. Combine that identifier with lab prefix `2001:db8:10:1::/64`. The full address is `2001:db8:10:1:21a:2bff:fe3c:4d5e`.
5. The last three octets are `3c:4d:5e`, so the solicited-node group is `ff02::1:ff3c:4d5e`.

Modified EUI-64 illustrates the calculation but is not how every modern host creates an interface identifier. Check the actual address and multicast groups with `show ipv6 interface` on a supported IOS device.

References: [IANA IPv6 address space](https://www.iana.org/assignments/ipv6-address-space/ipv6-address-space.xhtml), [IPv6 addressing architecture, RFC 4291](https://www.rfc-editor.org/rfc/rfc4291), [Unique Local IPv6 Unicast Addresses, RFC 4193](https://www.rfc-editor.org/rfc/rfc4193).

## IPv6 subnetting step by step

Plan the prefixes first. Choosing a subnet ID is separate from choosing an interface address. In these LAN exercises, each subnet is /64.

1. **Write the parent prefix in full enough to see its boundary.** Each hexadecimal digit carries four bits. A /48 fixes the first three hextets. A /56 also fixes the first two hex digits of the fourth hextet.
2. **Choose the child prefix size.** Moving from /56 to /64 gives you `64 - 56 = 8` subnet bits. That gives `2^8 = 256` different /64 LANs, indexed 0–255.
3. **Convert the subnet index to hex.** Place it only in the available subnet bits. Do not overwrite bits already fixed by the parent prefix. Confirm every child is inside the parent and every VLAN has a different prefix.

### Example: divide a /56 into /64 LANs

Start with `2001:db8:acad:1200::/56`. The `12` in the fourth hextet is fixed, the last two hex digits are free.

| Subnet index | Hex field | Prefix |
| --- | --- | --- |
| 0 | `00` | `2001:db8:acad:1200::/64` |
| 20 decimal | `14` | `2001:db8:acad:1214::/64` |
| 130 decimal | `82` | `2001:db8:acad:1282::/64` |
| 255 decimal | `ff` | `2001:db8:acad:12ff::/64` |

For subnet index 20, a lab router might use `2001:db8:acad:1214::1/64` and a host might use `2001:db8:acad:1214::10/64`. IPv6 has no broadcast address. Do not apply IPv4's subtract-two rule to IPv6, or assume every prefix size is used for SLAAC. /64 remains the conventional choice for ordinary SLAAC LANs.

### Example: divide a /60 into /64 LANs

In `2001:db8:208:3a0::/60`, expand the fourth hextet to `03a0`. The first three hex digits in that hextet are fixed, so only the last digit can vary. There are 16 /64s, from `2001:db8:208:3a0::/64` through `2001:db8:208:3af::/64`.

### Verify the prefix boundaries with Python

```python
from ipaddress import ip_network

parent = ip_network("2001:db8:acad:1200::/56")
lan_prefixes = list(parent.subnets(new_prefix=64))
assert len(lan_prefixes) == 256
assert str(lan_prefixes[20]) == "2001:db8:acad:1214::/64"
assert str(lan_prefixes[130]) == "2001:db8:acad:1282::/64"
assert str(lan_prefixes[-1]) == "2001:db8:acad:12ff::/64"
assert all(lan.subnet_of(parent) for lan in lan_prefixes)
```

### IPv6 practice tasks

1. How many /64 LANs fit in `2001:db8:8100::/48`? Give the first and last.
2. Use `2001:db8:7:2b0::/60`. Allocate /64s for decimal indices 3, 10, and 15. Is index 16 valid?
3. Use `2001:db8:9:3300::/56` and allocate /64s for decimal indices 10, 20, and 99. Configure two LANs in your simulator. Record the prefix, interface address, and route for each. Explain why a host in one LAN needs a router to reach the other.

<details>
<summary>Check your answers</summary>

1. 65,536 /64s. First: `2001:db8:8100::/64`. Last: `2001:db8:8100:ffff::/64`.
2. `2001:db8:7:2b3::/64`, `2001:db8:7:2ba::/64`, and `2001:db8:7:2bf::/64`. Index 16 is outside the block.
3. `2001:db8:9:330a::/64`, `2001:db8:9:3314::/64`, and `2001:db8:9:3363::/64`. The hosts in different /64s are off-link to one another, so the sender must use a router for the destination.

</details>

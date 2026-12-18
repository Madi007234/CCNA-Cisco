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

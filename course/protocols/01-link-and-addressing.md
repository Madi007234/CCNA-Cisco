# Link and Addressing Protocols

Use an isolated simulator and documentation addresses. Record the ingress interface, sender, destination, and the field that identifies each next step.

## Ethernet, MAC learning, and IEEE 802.1Q

An Ethernet II frame carries a destination MAC, source MAC, EtherType, payload, and frame check sequence. The preamble and start delimiter precede the frame on the wire. A capture may not display the preamble or FCS. EtherType identifies upper-layer data such as IPv4 (0x0800), ARP (0x0806), or IPv6 (0x86DD).

A switch learns the **source** MAC and ingress port within the frame's VLAN. It looks up the destination MAC in that same VLAN. Known unicast uses the recorded port if it is a different eligible port. Unknown unicast and broadcast are normally flooded to eligible forwarding ports in that VLAN, except ingress. An 802.1Q link inserts a tag with priority, drop eligibility and VLAN ID information. Access frames are typically untagged. Trunk native VLAN behavior depends on configuration, so verify both ends.

```mermaid
flowchart LR
    A["Frame enters a VLAN"] --> B["Learn source MAC"] --> C["Look up destination MAC"]
    C --> D["Forward on known eligible port"]
    C --> E["Flood within VLAN if needed"]
```

**Verify:** Send one normal test packet between two lab hosts and compare `show mac address-table dynamic` before and after. On IOS, `show vlan brief` checks access membership and `show interfaces trunk` checks whether the VLAN is carried over the trunk. A router removes the ingress link header and builds a new one for the next link.

## ARP for IPv4

For a local IPv4 destination, resolve the destination IPv4 address. For a remote destination, resolve the next hop, usually the default gateway. ARP requests normally broadcast on the LAN. The request carries sender hardware and protocol addresses and the target protocol address. The target generally returns a unicast reply with its hardware address. A cache can eliminate the next exchange.

```mermaid
flowchart LR
    A["Select local next hop"] --> B["Broadcast ARP request"] --> C["Receive ARP reply"] --> D["Send IPv4 in Ethernet"]
```

**Verify:** From 192.0.2.20/24, ping an approved lab host in another subnet. In the first Ethernet frame carrying the ICMP packet, expect the remote IP as the IP destination and the local gateway MAC as the frame destination. Use `arp -a` on a workstation or `show ip arp` on IOS. See [RFC 826](https://www.rfc-editor.org/rfc/rfc826).

## ICMPv4 and ICMPv6

ICMP feedback is carried inside IP rather than TCP or UDP. Messages contain a type, code, and checksum. Echo messages also include an identifier and sequence number. A normal ping pairs an Echo Request with an Echo Reply, IPv4 types 8 and 0 or IPv6 types 128 and 129. A packet discarded at TTL or Hop Limit expiry can yield Time Exceeded. ICMPv6 Packet Too Big returns the allowed MTU when an IPv6 router cannot forward an oversized packet. A missing echo response does not prove an application is down.

**Verify:** Compare an ordinary ping and traceroute on an approved lab path. Confirm that a hop response reports diagnostic feedback, not whether the destination application is healthy. See [RFC 792](https://www.rfc-editor.org/rfc/rfc792) and [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443).

## IPv6 Neighbor Discovery and SLAAC

Neighbor Discovery uses ICMPv6 and link-local scope. A Router Solicitation (RS, type 133) requests router information, normally via all-routers multicast. A Router Advertisement (RA, type 134) announces router lifetime and can carry prefix information. A nonzero router lifetime can allow the router to serve as a default router. An autonomous prefix flag can allow SLAAC for a suitable prefix, typically /64 on Ethernet.

A Neighbor Solicitation (NS, type 135) normally targets the solicited-node multicast address for initial address resolution. A Neighbor Advertisement (NA, type 136) can supply the target's link-layer address. During Duplicate Address Detection (DAD), the tentative address is the NS target and the IPv6 source is unspecified. If another node indicates that the address is already in use, the host must not assign that tentative address. DAD is different from ordinary next-hop resolution.

```mermaid
flowchart LR
    A["RS from host"] --> B["RA from router"] --> C["Form tentative SLAAC address"]
    C --> D["Run DAD"] --> E["Use verified address"]
    E --> F["Use NS and NA to resolve next-hop MAC"]
```

**Verify:** Inspect `show ipv6 interface`, `show ipv6 neighbors`, and the host IPv6 default route. In a lab trace separate RA, DAD NS, and the later next-hop NS by their purpose and source addresses. See [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861) and [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862).

## DHCPv4 and DHCPv6

- **DHCPv4** uses UDP server 67 and client 68. A new client commonly goes through Discover, Offer, Request, and ACK. The transaction ID helps match messages. The server identifier shows the selected server, and options can carry subnet mask, router, DNS and lease information. A relay can forward requests from a different LAN.
- **DHCPv6** uses UDP server or relay 547 and client 546. A stateful exchange commonly uses Solicit, Advertise, Request, and Reply. Transaction ID, client DUID, and identity associations help identify the exchange and address assignments. Stateless DHCPv6 can instead return settings such as DNS via Information-request and Reply, without allocating the address. Learn the IPv6 default router from RA, not DHCPv6. SLAAC and DHCPv6 can coexist.

```mermaid
flowchart LR
    A["Discover or Solicit"] --> B["Offer or Advertise"] --> C["Request selected configuration"] --> D["ACK or Reply"]
```

**Verify:** Inspect the assigned address, prefix, default route, DNS, and lease on a fresh lab client. Use `show ip dhcp binding` or `show ipv6 dhcp binding` on the IOS device providing the corresponding stateful service. A stateless DHCPv6 exchange need not create an address binding. See [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131) and [RFC 8415](https://www.rfc-editor.org/rfc/rfc8415).

## Local Python example: identify the IPv4 next hop

Save as `next_hop.py` and run `python next_hop.py` or `py next_hop.py` on Windows.

```python
from ipaddress import ip_address, ip_interface

# The prefix length gives the directly connected network.
host = ip_interface("192.0.2.20/24")
destination = ip_address("198.51.100.9")
gateway = ip_address("192.0.2.1")

# Membership selects the IP address to resolve with ARP.
next_hop = destination if destination in host.network else gateway
print(f"Resolve {next_hop} with ARP. IP destination stays {destination}.")
```

It prints `Resolve 192.0.2.1 with ARP. IP destination stays 198.51.100.9.` The program does not send packets. Replace the destination with `192.0.2.40` to see how the decision changes for an on-link host.

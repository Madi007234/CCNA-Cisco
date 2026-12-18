# 09. Address Resolution

## Learning objectives

- Distinguish a host's ARP cache from a switch's MAC address table.
- Identify which address a host resolves for local and remote IPv4 destinations.
- Compare the purposes of IPv4 ARP and IPv6 Neighbor Discovery (ND).

## Worked example

PC-A has address 192.168.48.10/24 and default gateway 192.168.48.1. If it needs to reach 192.168.48.20, PC-A checks its ARP cache for that host's MAC address. With no cache entry, it sends an ARP Request in an Ethernet broadcast frame. The reply normally returns by unicast to the requester, which can then use the result for the IP packet.

If the final IPv4 destination is 192.168.49.10, PC-A instead resolves the MAC address of its local gateway, 192.168.48.1. It does not ARP for the remote PC. A router does not forward this link-local ARP broadcast as ordinary routed traffic. The router may separately use ARP for its own next hop on the outgoing interface.

| Table | Contents | Used by |
| --- | --- | --- |
| ARP cache | IPv4 address → MAC address | Host or router on a local link |
| MAC address table | VLAN and MAC address → switch port | Switch forwarding a frame |
| IPv6 Neighbor Cache | IPv6 address → neighbor information | IPv6 node |

IPv6 does not use ARP. Neighbor Discovery uses ICMPv6 Neighbor Solicitation and Neighbor Advertisement to learn a neighbor's data-link address. A Neighbor Solicitation for address resolution is normally sent to a solicited-node multicast address, not an Ethernet broadcast. ND also serves other purposes, so it is not accurate to reduce the entire mechanism to an IPv6 equivalent of ARP.

## How it works

```mermaid
flowchart LR
    A["Host selects local next hop"] --> C["Check ARP cache"]
    C -->|hit| F["Send to known MAC"]
    C -->|miss| Q["Broadcast ARP request"]
    Q --> R["Receive usual unicast reply"]
    R --> F
```

1. For local 192.168.48.20, the target in the ARP Request from PC-A is 192.168.48.20. For remote 192.168.49.10, it is 192.168.48.1, the local gateway. In both tests the subsequent IP packet still names the final host.
2. Compare the ARP reply with the first IP frame after it. The MAC advertised by the reply becomes the destination MAC of the unicast frame on this link. It is not necessarily the MAC of the final server.
3. Follow the same frame into the switch and check the MAC table separately. The switch can learn PC-A's MAC while forwarding the ARP Request. Its table never needs to map that MAC to 192.168.48.10.

## Hands-on practice

1. Start with the Module 08 diagram. Add PC-C on the same switch and network as PC-A, using 192.168.48.20/24.
2. Run `arp -a` on PC-A if the chosen Packet Tracer PC supports it. In Simulation, show ARP and ICMP events.
3. Run `ping 192.168.48.20`. Record the target IP of the ARP request and the destination MAC of its first frame.
4. Run `ping 192.168.49.10`. Compare the destination IP of the ICMP packet with the IP for which PC-A learns a MAC.
5. On the router, run `show ip arp` or `show arp`. Explain why the router may know PC-B's MAC even though PC-A sends its frames to the gateway.

## Verify and troubleshoot

If an ARP Request does not appear on a diagram you already used, the host may have a cached mapping. Try a new neighbor or observe a fresh initialization in the lab. If a local ping fails, compare IP addresses and masks, then see whether PC-A receives the ARP Reply. If local traffic works but remote traffic does not, check the gateway's ARP entry and the router's routes. An ARP entry on PC-A does not guarantee that the other network has a return route.

## Self-check

1. Whose MAC does PC-A resolve for a remote IPv4 network? That of the next hop on the local link, usually the default gateway.
2. Do IPv6 Neighbor Solicitation and Advertisement replace routing? No. They help with communication between nodes on the same link.
3. Can a switch learn a source MAC from a frame addressed to broadcast? Yes. Learning depends on the source address.

## Find the next hop on the local link

- [**ARP** (Address Resolution Protocol)](../protocols/catalog/arp.md) - Resolve an IPv4 next hop to a link-layer address.
- [**NDP** (Neighbor Discovery Protocol)](../protocols/catalog/ndp.md) - See how IPv6 finds neighbors and routers without ARP.

# 08. Network Layer

## Learning objectives

- Decide whether a destination is local to a host's subnet.
- Explain the default gateway and longest prefix match.
- Configure and verify communication across two directly connected Cisco router networks.

## Worked example

PC-A has address 192.168.48.10/24 and gateway 192.168.48.1. PC-B has address 192.168.49.10/24 and gateway 192.168.49.1. From PC-A's perspective, PC-B is outside 192.168.48.0/24. PC-A puts PC-B's final IP address in the packet, but the local gateway's MAC address in the Ethernet frame. The router checks its routing table, reduces the IPv4 TTL, and forwards the packet onto the next link.

To select a route, the router looks for the longest matching prefix. If 192.168.0.0/16, 192.168.49.0/24, and 0.0.0.0/0 are available, 192.168.49.10 matches the /24 most specifically. A configured, usable default route is selected if no more specific match exists. The chosen next hop and outgoing interface determine where to send the frame.

## How it works

```mermaid
flowchart LR
    P["PC-A"] --> G["Gateway on local link"]
    G --> L["Route lookup"]
    L --> O["Outgoing interface"]
    O --> B["PC-B"]
```

1. On PC-A, compare 192.168.49.10 with its own 192.168.48.0/24. The destination is off-link, so PC-A needs its configured gateway before the request can leave the LAN.
2. On the router, trace 192.168.49.10 to the connected route for 192.168.49.0/24. The output interface is on PC-B's LAN. The router resolves the next-hop MAC on that link if it is not already known.
3. Trace the reply as a separate conversation in the opposite direction. PC-B treats 192.168.48.10 as off-link and needs its own gateway. A successful forward path can coexist with a missing return path. In Simulation, inspect both the Echo Request and the Echo Reply before deciding which direction failed.

## Hands-on practice

1. Add two switches, two PCs, and a router with two Ethernet interfaces. Connect each PC to a different switch. Connect each switch to a separate router interface.
2. Configure the PC addresses and gateways from the example. Use the router CLI to assign the interface addresses. Adapt interface names to the model.

```text
enable
configure terminal
interface gigabitEthernet 0/0
 ip address 192.168.48.1 255.255.255.0
 no shutdown
exit
interface gigabitEthernet 0/1
 ip address 192.168.49.1 255.255.255.0
 no shutdown
end
show ip interface brief
show ip route
```

3. From PC-A, run `ping 192.168.48.1` before `ping 192.168.49.10`.
4. Remove the default gateway from PC-B only and repeat the ping from PC-A. Explain why PC-B might receive the request but be unable to return the reply.
5. Restore the default gateway and verify that the exchange works again.

## Verify and troubleshoot

In `show ip route`, expect routes marked `C` for both connected networks. IOS can also display `L` routes for the router's own interface addresses. If a connected route is missing, inspect that interface's state and mask. If the router can ping both sides but the PCs cannot reach each other, check the default gateways and the return path. A successful ping from the router does not by itself verify the PC's gateway.

## Self-check

1. Does PC-A set the destination IP to the gateway's IP? No. It sends the frame to the gateway's MAC while preserving PC-B's IP as the packet destination.
2. Which route is selected for 192.168.49.10, a matching /16 or /24? The /24.
3. Do these two directly connected networks need static routes? No. IOS adds connected routes when the corresponding interfaces are operational.

## Internetwork delivery

- [**IPv4** (Internet Protocol version 4)](../protocols/catalog/ipv4.md) - Follow packet headers and forwarding at each hop.
- [**IPv6** (Internet Protocol version 6)](../protocols/catalog/ipv6.md) - Compare the IPv6 base header and Hop Limit.

## Longest prefix match is not administrative distance

A route source may propose the same destination prefix as another source. The device can use administrative distance (AD) to prefer one source over another for that exact prefix. If different prefix lengths are installed and both match a packet, the forwarding lookup selects the longest prefix. It does not select the one with the lowest AD across different prefix lengths.

| Route source | Common Cisco IOS default AD |
|---|---:|
| Connected | 0 |
| Static | 1 |
| External BGP | 20 |
| Internal EIGRP | 90 |
| OSPF | 110 |
| IS-IS | 115 |
| RIP | 120 |
| External EIGRP | 170 |
| Internal BGP | 200 |

Defaults can be changed. An unresolved next hop, policy, or a missing route can prevent an entry from being installed. Metrics compare paths according to the routing protocol's own rules and are not interchangeable between protocols.

**Worked check:** Suppose a static route to 203.0.113.0/24 and an OSPF route to 203.0.113.128/25 are both installed. A packet for 203.0.113.150 follows the /25 even though OSPF's default AD is higher. A packet for 203.0.113.30 follows the /24. If both sources propose the very same /25 and both candidates are otherwise usable, the default static AD of 1 wins over OSPF's 110.

Use `show ip route 203.0.113.150` to see the selected prefix and next hop. In IOS route details, square brackets in brief route display use the order AD/metric.

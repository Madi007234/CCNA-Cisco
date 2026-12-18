# Deep Dive 02. IPv6 Router Advertisements and Neighbor Discovery

An IPv6 host can have a global address but no useful default route. It can also have a default route but fail to resolve the router's MAC. Pull those observations apart. Address configuration, router discovery, and neighbor resolution solve different problems.

## What each message tells the receiver

| ICMPv6 message | Type | Main role in this lesson |
| --- | ---: | --- |
| Router Solicitation (RS) | 133 | Asks routers on the local link for an advertisement |
| Router Advertisement (RA) | 134 | Shares router lifetime and optional prefix information |
| Neighbor Solicitation (NS) | 135 | Resolves a neighbor's link-layer address, probes reachability, or checks for a duplicate address |
| Neighbor Advertisement (NA) | 136 | Reports information about a neighbor and can answer a solicitation |

In an RA, the Router Lifetime controls whether the source can be used as a default router. A zero value says not to use that source as a default router. Prefix Information options have separate lifetimes and flags: **L** can indicate a prefix is on-link, and **A** can permit use of a suitable prefix for Stateless Address Autoconfiguration (SLAAC). These flags are separate. In particular, an unset L flag does not by itself declare destinations off-link. A host can learn from the same RA that a prefix is suitable for creating an address and that the advertising router is not a default router. The RA's source address is normally the router's link-local address, not the global prefix. [RFC 4861: Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861.html), [RFC 4862: Stateless Address Autoconfiguration](https://www.rfc-editor.org/rfc/rfc4862.html)

```mermaid
flowchart LR
    H["Host joins the LAN"] --> S["Router Solicitation"]
    S --> R["Router Advertisement"]
    R --> A["Prefix and default route"]
    A --> D["Duplicate Address Detection"]
    D --> N["Resolve selected neighbor"]
    N --> T["Send unicast traffic"]
```

This is one common trace, not a strict sequence. A router can send an unsolicited RA without an RS, and a host can perform Duplicate Address Detection (DAD) while other discovery is in progress.

## Worked trace: From a new host to a routed ping

Assume PC-A connects to a LAN where R1 advertises prefix `2001:db8:71:10::/64` with L=1, A=1, and a nonzero Router Lifetime. R1 uses `fe80::1` on this LAN. PC-B is on a different LAN. In the following trace, the example global address `2001:db8:71:10::10` represents an address PC-A might choose. Real hosts may use a stable opaque or temporary identifier, so the suffix is not a lab requirement.

1. **Discover the router.** PC-A can send RS to `ff02::2`, the all-routers multicast group on the local link. If it does not yet have a usable source address, the source can be unspecified `::`. R1 responds with an RA from `fe80::1`. An RA can be sent to the all-nodes group `ff02::1`, or to an eligible requester directly. An RA lists network parameters. It is not an assignment of one particular address to PC-A.
2. **Check the address.** PC-A forms a tentative address from the advertised prefix. In a conventional DAD probe for `2001:db8:71:10::10`, the source is `::`, the NS target is the tentative address, and the destination is the solicited-node multicast group `ff02::1:ff00:10`. This NS does not include a Source Link-Layer Address option. If the host determines that the address is already in use, it does not assign it. No conflicting response normally allows DAD to complete. It is not evidence that an application is reachable.
3. **Choose the first hop.** The on-link information covers the local `2001:db8:71:10::/64` LAN. For an off-link destination such as `2001:db8:71:20::20`, PC-A selects `fe80::1` as the next hop, while the outgoing IPv6 packet still names PC-B as its destination.
4. **Resolve the neighbor if needed.** If the router's MAC is unknown, PC-A sends NS for target `fe80::1` to `ff02::1:ff00:1`. R1 answers with NA. A prior RA may include the router's link-layer address, in which case PC-A may already have enough information to send without observing this NS/NA exchange.
5. **Check the return path.** R1 handles the other LAN as a separate link and can resolve PC-B independently. PC-B replies using its own first hop. Seeing the request on PC-B is not proof that the reply returned to PC-A.

| Packet or state | What to check |
| --- | --- |
| RS and RA | Scope, RA source link-local address, valid IPv6 Hop Limit of 255, Router Lifetime |
| Prefix Information | The actual prefix, A/L flags, and preferred and valid lifetimes |
| DAD NS | Source `::`, tentative target, solicited-node multicast destination |
| Neighbor resolution | Target address matches the selected local next hop, and the neighbor entry has a usable MAC |
| Forwarded Echo Request and Echo Reply | Final IPv6 destinations for both directions and appropriate default routes |

## Isolated Packet Tracer lab

Use a new, private simulation with R1, two switches, and two PCs. Connect one PC to each switch, with each switch on a different router interface. Do not send router advertisements on a shared or production network.

```text
enable
configure terminal
ipv6 unicast-routing
interface gigabitEthernet 0/0
 ipv6 address fe80::1 link-local
 ipv6 address 2001:db8:71:10::1/64
 no shutdown
exit
interface gigabitEthernet 0/1
 ipv6 address fe80::1 link-local
 ipv6 address 2001:db8:71:20::1/64
 no shutdown
end
show ipv6 interface gigabitEthernet 0/0
show ipv6 interface gigabitEthernet 0/1
show ipv6 route
```

Using the same link-local address is acceptable here because the router ports connect to separate links. Use different addresses if you accidentally attach the interfaces to the same LAN, then fix the topology. Use the port names supported by your model. [Cisco IOS XE: IPv6 addressing and basic connectivity](https://www.cisco.com/c/en/us/td/docs/ios/ipv6/configuration/guide/xe-17/ipv6-xe-17-book-cat8000/m_ip6-addrg-bsc-con.html)

1. On each PC, choose IPv6 Auto Config or the equivalent SLAAC setting. Record each resulting global address and default gateway. Expect one address from the correct /64 on each LAN and the local router as first hop.
2. In Simulation, filter ICMPv6. If the model exposes the control packets, find an RA and read its prefix information. Label any NS used for DAD separately from an NS used to resolve a neighbor.
3. From PC-A, ping R1's global address on the local LAN, then the actual IPv6 address of PC-B. Check `show ipv6 neighbors` after traffic and record which router port owns each learned neighbor entry.
4. On a real Linux host in a comparable isolated lab, `ip -6 address show`, `ip -6 route show`, and `ip -6 neigh show` help distinguish address, route, and neighbor state. Packet Tracer does not implement these Linux commands.

## Diagnostic reasoning

If PC-A has only a link-local address, first confirm that the correct router port is up and sends RA, and that PC-A is on the intended VLAN. Then inspect the prefix and A flag, and check DAD state. If PC-A has a global address but no default route, inspect Router Lifetime and the PC's RA handling instead of changing its mask. If both address and route exist but the next hop never resolves, investigate the local link and ND exchange. If the gateway resolves and answers, check R1's connected IPv6 routes and the far host's return path.

Packet Tracer can simplify SLAAC timers, hide DAD or advertisement options, and immediately reuse a cached neighbor. A missing event in the simulation is not proof that the protocol was skipped on a real device. Use the written trace for any field your model does not expose.

**Try it:** A capture shows Router Lifetime 0, A=1, and a nonzero valid prefix lifetime. Predict the host state if this is the only RA source and there is no static route. It may configure an address from the prefix, but it will not use that router as a learned default gateway. Verify the address and route table independently.

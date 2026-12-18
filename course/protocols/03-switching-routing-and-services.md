# Switching, routing, and network services

A control protocol decides what the network should do. The data plane forwards the actual user packet. Keep the two separate: an OSPF adjacency, an LACP bundle, or an IPsec security association can exist while an application still fails.

## STP and RSTP: one logical path through redundant Ethernet

1. Switches exchange BPDUs. For a given spanning-tree instance, the lowest bridge ID wins as root. Priority is compared before the MAC portion of the bridge ID.
2. A non-root switch selects the port with the best path to the root. On each segment, one designated port advertises the best path.
3. Redundant ports stay out of data forwarding when their participation would form a loop. In RSTP, check the role and the state separately: an alternate port is typically discarding.
4. After a link loss, switches recalculate the tree. How fast they converge depends on topology, the link type, and the spanning-tree mode.

```mermaid
flowchart LR
    BPDU["Exchange BPDUs"] --> Root["Elect bridge with lowest ID"]
    Root --> Roles["Choose root and designated ports"]
    Roles --> State["Forward on selected paths"]
    State --> Verify["Verify roles after a link change"]
```

On a lab switch use `show spanning-tree vlan 10`. Verify the root bridge ID on all switches before changing costs. Access-edge features such as PortFast are meant for an edge toward a host, not a link joining switches. See the [switching practice](../extended/01-switching.md).

## LACP: group compatible Ethernet links

LACP lets compatible links participate in the same port channel. An active port initiates negotiation, a passive port responds. At least one side must initiate. Each member needs compatible parameters such as interface type, speed, and VLAN configuration. Once bundled, traffic is distributed by a flow hash and a single flow ordinarily does not get the combined capacity of every link.

Walkthrough: configure the same allowed VLAN list on the logical trunks at both ends, add compatible physical interfaces, and verify `show etherchannel summary`. Record which members are bundled and which ports are standalone or suspended. Then remove one physical link in your own simulation and verify that the logical channel remains available.

## LLDP and CDP: learn what is directly attached

LLDP and CDP advertise local device and port information on the link. They do not populate a routing table. LLDP is standards-based, while CDP is Cisco-specific. On an authorized device, compare `show lldp neighbors detail` or `show cdp neighbors detail` with the physical patching plan. Missing entries can mean discovery is disabled, not that IP communication is broken.

## OSPFv2 and OSPFv3: build, agree, compute

1. Routers send Hello packets on the relevant links. Check that area, timers, and applicable link parameters match. OSPFv2 carries IPv4 routes. OSPFv3 was designed for IPv6 and also has implementations that support multiple address families.
2. Neighbors discover each other. On a broadcast network, not every pair must reach FULL with every other router. The DR/BDR roles affect adjacency formation.
3. Fully adjacent routers summarize and exchange link-state information. The link-state database is the input to shortest-path calculation, not the forwarding table itself.
4. Each router runs SPF from its own perspective. OSPF selects the lower total cost path rather than the path with the fewest routers. The winning route still has to be eligible for the local routing table.
5. Verify local routing, remote routing, and application traffic independently. Check return paths even when the neighbor is FULL.

Example: R1 to R2 costs 10, R2 to R3 costs 10, and R1 to R3 directly costs 30. The indirect path costs 20 and wins. If the R2-to-R3 link changes to cost 30, the indirect path costs 40 and the direct path wins.

In Packet Tracer, use `show ip ospf neighbor`, `show ip route ospf`, and an end-to-end test. For the area-count restriction in a given exercise, follow that exercise. Read [OSPF concepts](../ensa/01-single-area-ospfv2-concepts.md), [OSPF configuration](../ensa/02-single-area-ospfv2-configuration.md), and [the OSPF v2 specification](https://www.rfc-editor.org/rfc/rfc2328).

## EIGRP and BGP: compare their jobs

EIGRP discovers neighbors, exchanges routing updates, and uses DUAL for loop-free path selection. Its default metric uses bandwidth and delay. A backup route is not automatically a feasible successor. Check the topology table before calling an alternate path immediately usable.

BGP exchanges reachability information between autonomous systems using a TCP session. BGP applies routing policy to advertised prefixes and attributes. It is not an interior shortest-path substitute. An established session does not mean every expected prefix passed import and export policy. Inspect what was accepted and what was installed.

These are supplemental concepts. Use the current Cisco exam blueprint to decide how deeply to study them. Run any configuration exercise only in an isolated lab with test prefixes.

## HSRP: keep a stable first hop

Hosts use an agreed virtual IP address as the default gateway. The active router forwards for that gateway, and the standby router monitors the group. After a qualifying failure, a backup can take over the virtual gateway. HSRP does not create routes to remote networks or guarantee that the backup has a usable upstream.

Verify the active and standby roles, then test the same flow before and after a permitted failover. Record connection loss and recovery separately. For a healthy green interface that cannot reach upstream, the lab may need tracking as well as group state.

## NAT and PAT: translate headers at a defined edge

The router decides whether traffic crosses the configured inside and outside boundary and whether it matches a translation rule. Static NAT maps addresses deliberately. Dynamic NAT allocates from a defined pool. PAT multiplexes flows, often with source ports, so many inside hosts can use one outside address.

Follow a connection from an inside client to a lab server: note the inside local address, the address visible on the outside, and the reverse translation. An ACL used to select NAT traffic is not necessarily an interface filter. Verify routing and translations separately with `show ip route` and `show ip nat translations`. Try [the edge NAT lab](../../labs/guided/nat-at-the-edge.md).

## GRE and IPsec: encapsulation and protection solve different problems

GRE adds an outer transport header to carry a packet across a different path. GRE by itself does not provide confidentiality or authenticated integrity. IPsec can authenticate peers and protect selected traffic. IKE negotiates the parameters, and the IPsec data plane processes packets under the resulting security associations.

For a lab connection, verify peer reachability first. Then confirm that negotiation finished and send only an authorized test flow through the intended policy. A security association without changing packet counters may indicate that no traffic matched. Remember that encapsulation adds overhead, so the outer path MTU can matter. See [VPN and IPsec Concepts](../ensa/08-vpn-and-ipsec-concepts.md).

## Worked code: find the lowest-cost path offline

This Python program uses a synthetic graph. It does not send any packets or model OSPF neighbors, areas, external route types, or timer behavior.

```python
from heapq import heappop, heappush

links = {
    "R1": [("R2", 10), ("R3", 30)],
    "R2": [("R1", 10), ("R3", 10)],
    "R3": [("R1", 30), ("R2", 10)],
}


def lowest_cost(graph, source):
    costs = {source: 0}
    queue = [(0, source)]
    while queue:
        cost, router = heappop(queue)
        if cost != costs[router]:
            continue
        for neighbor, link_cost in graph[router]:
            candidate = cost + link_cost
            if candidate < costs.get(neighbor, float("inf")):
                costs[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
    return costs


assert lowest_cost(links, "R1")["R3"] == 20
print(lowest_cost(links, "R1"))
```

- `links` stores advertised neighbors and nonnegative link costs. Each direction is written explicitly.
- The priority queue visits the best known candidate first. The `if cost != costs[router]` check discards stale candidates left in the queue after a better path was found.
- `candidate` adds the current path cost to the next link cost. Update the result only when the candidate improves the best cost.
- Change the R2-to-R3 cost to 30, run the code again, and confirm the R1-to-R3 result changes to 30. Compare your result with the Packet Tracer route table only after establishing the corresponding OSPF lab.

## Operational checklist

| Symptom | First evidence to collect |
| --- | --- |
| VLAN reachability disappeared after adding a trunk | Check allowed VLANs, native VLAN agreement, and spanning-tree state |
| LACP group is up but one link carries little traffic | Verify bundle membership and compare multiple flows, not one flow |
| OSPF peer is visible but traffic fails | Check destination prefix, next hop, interface state, and reverse route |
| HSRP failover worked but traffic is blackholed | Verify the new active router's upstream reachability |
| NAT entry is missing | Verify the flow direction, selected inside network, and route to the destination |
| VPN shows negotiation but counters stay idle | Check selectors and use a controlled test flow in the authorized lab |

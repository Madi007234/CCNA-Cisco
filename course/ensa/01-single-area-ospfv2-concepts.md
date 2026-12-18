# 01 Single-Area OSPFv2 Concepts

**Outcome:** explain how OSPFv2 selects a route and distinguish a neighbor relationship from a routing table entry.

### How OSPF works

OSPFv2 is a link-state routing protocol for IPv4. Routers exchange Hello messages, establish the required adjacencies, and advertise link-state information in LSAs. Each router builds a graph from its link-state database (LSDB) and uses SPF to calculate shortest paths. Routers in one area synchronize the area's LSDB, but each computes the tree from its own perspective. On a shared Ethernet segment, a designated router (DR) and backup designated router (BDR) limit how many full adjacencies are needed. Two DROTHER routers can correctly remain in 2-WAY. Point-to-point links do not elect a DR or BDR.

### Worked example

R1 can reach R3 directly at cost 30 or via R2 over two links costing 10 each. The path through R2 wins at cost 20 if the remaining cost to the destination prefix is the same. OSPF does not select routes by hop count. If routes have equal total cost, the device can install multiple paths when its configuration permits.

| Command | What to look for |
|---|---|
| `show ip ospf neighbor` | Router ID, state, and interface |
| `show ip ospf interface` | Area, network type, cost, Hello interval, and Dead interval |
| `show ip ospf database` | Expected LSAs in the LSDB |
| `show ip route ospf` | Installed routes and next hops |

### How it works

```mermaid
flowchart LR
    A["Receive Hello"]
    B["Form adjacency"]
    C["Sync link-state database"]
    D["Run SPF"]
    E["Install best route"]
    A --> B --> C --> D --> E
```

R1 first identifies R2 as a neighbor on the transit link. Over that adjacency it learns that R2 can reach R3. If the direct R1-R3 cost is 30 and the two links via R2 cost 10 each, SPF selects the 20-cost path and records R2 as the next hop. Ordinary user packets then follow the installed route. They do not trigger an SPF calculation.

**Verify the trace:** Compare the neighbor table, the LSDB, and the selected next hop in `show ip route ospf`. A router can have a healthy adjacency without a route to the specific destination.

### Practice

Draw a triangle connecting R1, R2, and R3. Assign link costs of 30, 10, and 10. Calculate the preferred path from R1, then repeat after increasing the second link in the indirect path to 30. On a device, check the cost of the specific interface in the direction of travel.

**Self-check:** The indirect path now costs 40, so the direct path at cost 30 wins. FULL means synchronization with that neighbor, not that every remote route is installed.

## Link-state routing

- [**OSPFv2** (Open Shortest Path First version 2)](../protocols/catalog/ospfv2.md) - Follow hello packets, adjacencies, database synchronization, and shortest-path calculation.

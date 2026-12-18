# 02 Single-Area OSPFv2 Configuration

**Outcome:** establish an area 0 adjacency and exchange IPv4 routes between two routers.

### Topology

| Device | G0/0, LAN | G0/1, transit |
|---|---|---|
| R1 | 10.10.1.1/24 | 10.0.12.1/30 |
| R2 | 10.10.2.1/24 | 10.0.12.2/30 |

Connect G0/1 to G0/1. Put one PC on each G0/0 LAN, using `10.10.1.10/24` with gateway `10.10.1.1`, and `10.10.2.10/24` with gateway `10.10.2.1`. Start with a ping to the local gateway on each side. If that fails, do not troubleshoot OSPF yet.

Configure the IPv4 addresses on both routers before starting OSPF. On R1:

```ios
configure terminal
interface gigabitEthernet0/0
 ip address 10.10.1.1 255.255.255.0
 no shutdown
interface gigabitEthernet0/1
 ip address 10.0.12.1 255.255.255.252
 no shutdown
end
```

R2 uses `10.10.2.1 255.255.255.0` and `10.0.12.2 255.255.255.252`. Interface names vary by model. The router ID identifies a router in OSPF and must be unique. The process ID identifies a local IOS process and does not have to match on R1 and R2.

### Configure R1

```ios
configure terminal
router ospf 10
 router-id 1.1.1.1
 passive-interface default
 no passive-interface gigabitEthernet0/1
 network 10.0.12.0 0.0.0.3 area 0
 network 10.10.1.0 0.0.0.255 area 0
end
```

On R2, make the same process choices with its own router ID and LAN:

```ios
configure terminal
router ospf 10
 router-id 2.2.2.2
 passive-interface default
 no passive-interface gigabitEthernet0/1
 network 10.0.12.0 0.0.0.3 area 0
 network 10.10.2.0 0.0.0.255 area 0
end
```

The wildcard mask in each `network` statement matches **local interface addresses**, it does not create static routes or tell the router the IP of its neighbor. For `10.0.12.0/30`, the mask is `255.255.255.252`, so the last wildcard octet is `255 - 252 = 3`. Both `.1` and `.2` match. For a /24 interface the last octet can vary from 0 to 255, so the wildcard is `0.0.0.255`.

The passive LAN still contributes its connected prefix but does not send Hellos or form an adjacency there. The `no passive-interface` line permits Hellos only on the router-to-router link. As an alternative, IOS supports `ip ospf 10 area 0` under each interface. Use one method consistently.

### Verify

1. `show ip interface brief` reports up/up for active interfaces.
2. `show ip ospf neighbor` reports one FULL adjacency on the transit link.
3. On R1, `show ip route 10.10.2.0` identifies OSPF and next hop 10.0.12.2.
4. On R1, try `ping 10.10.2.1 source 10.10.1.1`. If your image does not accept this form, use extended ping and enter the source address when prompted.

### How it works

```mermaid
flowchart LR
    A["Enable area 0 on transit"]
    B["Exchange Hello"]
    C["Reach FULL"]
    D["Learn remote LAN"]
    E["Send test traffic"]
    A --> B --> C --> D --> E
```

With G0/1 active and in area 0 on both routers, the two transit interfaces can exchange Hello messages. The LAN interfaces remain passive while their connected prefixes are advertised. R1 learns 10.10.2.0/24 through 10.0.12.2. A test sourced from 10.10.1.1 also exercises R2's return route rather than only its directly connected transit subnet.

**Verify the trace:** In that order, verify `show ip ospf interface`, `show ip ospf neighbor`, `show ip route 10.10.2.0`, and the sourced ping. Record the return route too.

### Read the neighbor and routing tables

These are example lines from the two commands on R1. Timers, spacing, and DR/BDR (Designated Router/Backup Designated Router) roles can differ.

```text
Neighbor ID     Pri   State     Address      Interface
2.2.2.2           1   FULL/DR   10.0.12.2    GigabitEthernet0/1

O    10.10.2.0/24 [110/2] via 10.0.12.2, GigabitEthernet0/1
```

- **Neighbor ID** is R2's router ID. **Address** is the address on the shared link. The route uses the shared-link address as its next hop.
- **FULL** means the routers have synchronized their link-state information on this adjacency. That alone does not tell you that R2 advertised its LAN.
- **O** is an intra-area OSPF route. In this example, **110** is the administrative distance and **2** is the OSPF path cost. Neither number is a hop count.
- The sourced ping checks both directions. If the unsourced ping works but the LAN-sourced test does not, inspect the return path to `10.10.1.0/24` on R2.

### Troubleshoot in that order

| Evidence | What to check next |
| --- | --- |
| Link is not up/up | Cable, correct ports, and `no shutdown`. OSPF cannot repair the link. |
| Direct transit ping works, but no neighbor appears | On both routers, check the area, Hello and Dead timers, and passive status for G0/1. Use `show ip ospf interface gigabitEthernet0/1`. |
| Neighbor stays in EXSTART or EXCHANGE | Compare the interface maximum transmission units (MTUs) before changing a timer or restarting the process. |
| Neighbor is FULL, but the remote LAN route is missing | Check the LAN interface status and whether it participates in area 0 on the router that owns the LAN. Look for the advertised prefix and any better route on the receiving router. |
| Remote route exists, but the remote PC is unreachable | Check both hosts' masks and gateways, the reverse route, and any lab access list. Test the router's LAN address before testing the host. |

### Practice

In your simulator only, temporarily make R2's transit interface passive. Compare the state before the change and after the Dead interval expires. Restore the configuration, then describe what changed in the neighbor table and routing table.

**Self-check:** The adjacency stops refreshing or disappears. Connected routes remain. The LAN route learned from that adjacency is removed after recalculation if no alternate path exists.

[Cisco IOS OSPF command reference](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_ospf/command/iro-cr-book/m_ospf-i1.html)

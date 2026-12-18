# 02 Single-Area OSPFv2 Configuration

**Outcome:** establish an area 0 adjacency and exchange IPv4 routes between two routers.

### Topology

| Device | G0/0, LAN | G0/1, transit |
|---|---|---|
| R1 | 10.10.1.1/24 | 10.0.12.1/30 |
| R2 | 10.10.2.1/24 | 10.0.12.2/30 |

Assign the addresses and enter `no shutdown` on both interfaces of each router. Interface names vary by model. Router IDs must be unique in this lab. The process ID is local and does not need to match between routers.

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

On R2, use Router ID `2.2.2.2`, the same transit prefix, and LAN `10.10.2.0 0.0.0.255`. The passive LAN is still advertised but does not form an adjacency. As an alternative, IOS supports `ip ospf 10 area 0` under the interface. Use one method consistently.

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

### Practice

In your simulator only, temporarily make R2's transit interface passive. Compare the state before the change and after the Dead interval expires. Restore the configuration, then describe what changed in the neighbor table and routing table.

**Self-check:** The adjacency stops refreshing or disappears. Connected routes remain. The LAN route learned from that adjacency is removed after recalculation if no alternate path exists.

[Cisco IOS OSPF command reference](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_ospf/command/iro-cr-book/m_ospf-i1.html)

# 07. Ethernet Switching

## Learning objectives

- Distinguish MAC address learning, forwarding, filtering, and flooding.
- Predict what a switch does with known and unknown unicast traffic.
- Read a Cisco IOS MAC address table and identify the port where a device was learned.

## Worked example

PC-A connects to Fa0/1, PC-B to Fa0/2, and PC-C to Fa0/3. All three ports belong to one VLAN. The switch learns from the **source MAC address** of an incoming frame. If the table already points to PC-B on Fa0/2, a frame from PC-A to PC-B leaves only through Fa0/2. If PC-B is unknown, the switch floods that unknown unicast through the other eligible ports in the VLAN.

Flooding does not turn an unknown unicast address into a broadcast address. PC-C can receive a copy but normally ignores a frame not addressed to it. An ARP Request, in contrast, normally has a broadcast destination MAC and is also flooded within the VLAN. When PC-B replies, the switch can learn that PC-B's MAC address belongs on Fa0/2.

| Frame destination | Typical switch action within the VLAN |
| --- | --- |
| Known unicast | Forward through the matching output port |
| Unknown unicast | Flood to eligible ports other than the arrival port |
| Broadcast | Flood to eligible ports other than the arrival port |
| Known unicast on the arrival port | Filter the frame instead of sending it back |

Dynamic MAC table entries age out. When a switch receives a frame with the same source MAC on a new port, it can update that entry. MAC table lookups also use the VLAN context. A match for the same address in another VLAN does not determine forwarding in the VLAN where this frame arrived.

## How it works

```mermaid
flowchart LR
    A["Frame arrives"] --> L["Learn source MAC and VLAN"]
    L --> T["Look up destination"]
    T -->|known| F["Forward to matching port"]
    T -->|unknown| B["Flood within VLAN"]
    T -->|same port| D["Filter frame"]
```

1. Write down the ingress VLAN and port before checking any address. For a frame from PC-A on Fa0/1, record its source MAC as reachable through Fa0/1 in that VLAN.
2. Look up the destination separately. If it is known on Fa0/2, only Fa0/2 needs the frame. If it is not in the table, eligible ports in the VLAN can receive copies. Do not treat the destination MAC of a flooded frame as a learned mapping.
3. After moving PC-B, use traffic sent by PC-B to trigger fresh learning. Then compare the address and VLAN columns before and after. The address and VLAN should match while the port changes.

## Hands-on practice

1. In Packet Tracer, connect three PCs to Fa0/1-Fa0/3. Assign 192.168.47.10/24, 192.168.47.20/24, and 192.168.47.30/24.
2. Run `show mac address-table dynamic` before sending a ping. If entries are already present, save the initial output for comparison.
3. Ping PC-B from PC-A. Run `show mac address-table dynamic` again.
4. Move PC-B's cable from Fa0/2 to Fa0/4. Wait for the port to forward, ping PC-A from PC-B, and compare the entry for PC-B.
5. In Simulation, distinguish an ARP broadcast from a known unicast ICMP frame. Explain why one might be seen on PC-C's port while the other is not.

## Verify and troubleshoot

- Use `show interfaces status` to see whether each physical link is up.
- Use `show vlan brief` to compare the access VLANs of the PCs' ports.
- Use `show mac address-table dynamic` to see where the switch learned source addresses.
- An empty table before any traffic is not a fault. A brief pause after moving a cable is not evidence that MAC learning has failed.

## Self-check

1. Which MAC address does the switch use for learning? The source MAC of an incoming frame.
2. What happens to an unknown unicast? The switch floods copies to eligible ports in its VLAN, except through the arrival port.
3. Why does sending from PC-B help after moving it? The switch sees PC-B's source MAC on the new port.

## Local Ethernet forwarding

- [Ethernet](../protocols/catalog/ethernet.md) - Relate frame addressing and integrity to switch forwarding.

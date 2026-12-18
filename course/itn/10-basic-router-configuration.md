# 10. Basic Router Configuration

**Goal:** Configure two Cisco IOS interfaces, verify connected routes, and know what survives a reload.

## From a diagram to a configuration

R1 connects two different LANs. A switch forwards frames within each LAN. Each router interface is a boundary between networks and has an address in its own prefix.

| Device | Interface | IPv4 address | Mask | Default gateway |
| --- | --- | --- | --- | --- |
| R1 | G0/0 | 192.168.10.1 | 255.255.255.0 | Not needed in this lab |
| R1 | G0/1 | 192.168.20.1 | 255.255.255.0 | Not needed in this lab |
| PC-A | NIC | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 |
| PC-B | NIC | 192.168.20.10 | 255.255.255.0 | 192.168.20.1 |

Interface names depend on the model. If the router has G0/0/0 and G0/0/1, substitute those names.

## IOS configuration

Use `enable` for privileged EXEC mode and `configure terminal` for global configuration mode. An interface's address and administrative state are separate settings.

```text
enable
configure terminal
hostname R1
interface gigabitEthernet 0/0
 description LAN-A
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
interface gigabitEthernet 0/1
 description LAN-B
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 end
show ip interface brief
show ip route connected
copy running-config startup-config
```

The running configuration is active now. IOS reads the startup configuration at boot. A change can start working before you save it. The description helps people identify the interface, but it does not affect forwarding.

## Packet Tracer practice

1. Build PC-A - S1 - R1 - S2 - PC-B. The R1 interfaces must face different LANs.
2. Configure addresses and gateways. From PC-A, ping `192.168.10.1`, then `192.168.20.10`. If the first probe times out while ARP resolves the next hop, repeat the test.
3. On R1, confirm both addresses and `up/up` state. In the full route table, find two `C` entries for the LANs and `L` entries for the router's own addresses.
4. Remove PC-B's default gateway temporarily. PC-B should still reach R1 on its own LAN, but it cannot return traffic to PC-A on the other LAN. Restore the gateway.
5. Save the configuration and compare `show running-config` with `show startup-config`.

## Troubleshooting

- **Administratively down:** Check whether the interface is shut down.
- **Down/down without "administratively":** Check the cable, selected port, and peer interface.
- **Gateway replies but the remote host does not:** Check masks and the return path. R1 needs no static routes for its two directly connected LANs.

## Self-check

1. Can PC-A use 192.168.20.1 as its gateway? **No.** Its first hop must be on 192.168.10.0/24.
2. What happens if you skip saving? **Traffic may work now, but the changes can be lost after a reload.**
3. How do `C` and `L` differ? **`C` describes a connected prefix. `L` describes an address on the router itself.**

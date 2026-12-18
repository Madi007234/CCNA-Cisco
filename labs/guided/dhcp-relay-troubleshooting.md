# Lab: trace a DHCPv4 relay

Use two routers joined over a routed transit link, one PC on a client LAN, and an isolated Packet Tracer workspace. R2 provides DHCP. R1 relays requests from the client LAN to R2.

| Interface | Address |
| --- | --- |
| R1 client LAN, G0/0 | 10.44.10.1/24 |
| R1 transit, G0/1 | 192.0.2.1/30 |
| R2 transit, G0/0 | 192.0.2.2/30 |
| Client | DHCP |

On R2:

```text
ip route 10.44.10.0 255.255.255.0 192.0.2.1
ip dhcp excluded-address 10.44.10.1 10.44.10.19
ip dhcp pool STUDENT-LAN
 network 10.44.10.0 255.255.255.0
 default-router 10.44.10.1
```

On the R1 interface facing the clients, use `ip helper-address 192.0.2.2`. Address and enable every routed interface.

## Trace the message

```mermaid
flowchart LR
    PC["Client broadcast"] --> Relay["R1 relays request"]
    Relay --> Pool["R2 selects the client pool"]
    Pool --> Reply["R1 returns the offer"]
    Reply --> Client["Client obtains the lease"]
```

Record the Discover, Offer, Request, and Acknowledge sequence. Check that the PC receives an address outside the excluded range and uses 10.44.10.1 as its gateway. Use `show ip dhcp binding` on R2. In a backup of your own lab, remove just the helper, renew the lease, and restore the helper. Record both results and explain why the relay is configured on the client-facing interface.

Marking: address plan 20, relay and return route 35, correct lease 25, fault isolation evidence 20. Grade in Packet Tracer rather than the offline text checker.

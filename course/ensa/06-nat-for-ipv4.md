# 06 NAT for IPv4

**Outcome:** distinguish static NAT, dynamic NAT, and PAT, and configure PAT on a lab WAN.

### Scenario

R1 has G0/0 `10.10.10.1/24` and G0/1 `198.51.100.2/30`. The simulated ISP has `198.51.100.1/30` and a route to test server `203.0.113.10`. Client `10.10.10.20/24` uses gateway 10.10.10.1. Configure and enable the interfaces first. Keep these documentation-range external addresses inside the isolated lab.

```ios
configure terminal
access-list 7 permit 10.10.10.0 0.0.0.255
interface gigabitEthernet0/0
 ip nat inside
exit
interface gigabitEthernet0/1
 ip nat outside
exit
ip nat inside source list 7 interface gigabitEthernet0/1 overload
ip route 0.0.0.0 0.0.0.0 198.51.100.1
end
```

Static NAT creates a fixed mapping. Dynamic NAT allocates an address from a pool. PAT lets multiple flows share an outside-facing IPv4 address and distinguishes translations using port numbers or protocol identifiers. ACL 7 selects addresses to translate here. It is not attached as a packet filter.

### Verify

Make a normal request from the client to the test server. Check `show ip nat translations` and `show ip nat statistics`. The inside local address should be the client's address and the inside global address should be 198.51.100.2. If no entry appears, check interface roles, the matching ACL, and routing. A ping sourced from R1 is not equivalent to a client packet passing through R1.

### How it works

```mermaid
flowchart LR
    A["Receive inside flow"]
    B["Match NAT selector"]
    C["Allocate PAT mapping"]
    D["Forward to outside"]
    E["Translate the reply"]
    A --> B --> C --> D --> E
```

A request from 10.10.10.20 enters G0/0 and matches ACL 7. Routing selects the outside interface, and PAT records a translation to 198.51.100.2 with a value that distinguishes the flow. The server replies to that visible mapping. R1 uses the table to restore the client destination before forwarding the reply inside.

**Verify the trace:** Start the request from the client, not R1. Check the inside local and global columns with `show ip nat translations`, then repeat from a second client to see separate entries.

### Practice

Add a second client and start two normal TCP sessions to the test server. Compare the inside local addresses and the way the translations are distinguished.

**Self-check:** With overload, both clients can share one inside global address. NAT does not encrypt traffic or replace access controls.

## IPv4 translation techniques

- [**NAT** (Network Address Translation)](../protocols/catalog/nat.md) - Compare static and dynamic address mappings.
- [**PAT** (Port Address Translation)](../protocols/catalog/pat.md) - See how addresses and ports allow multiple sessions to share one public IPv4 address.

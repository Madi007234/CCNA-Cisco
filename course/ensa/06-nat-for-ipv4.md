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

### Practice

Add a second client and start two normal TCP sessions to the test server. Compare the inside local addresses and the way the translations are distinguished.

**Self-check:** With overload, both clients can share one inside global address. NAT does not encrypt traffic or replace access controls.

# 05 ACLs for IPv4 Configuration

**Outcome:** configure a named extended IPv4 ACL and verify it with a TCP application test rather than only ping.

### Scenario

Clients in 10.20.30.0/24 enter the router through G0/0. Lab server 192.0.2.10 is reachable through another interface. This client subnet may use HTTPS to the server, but not other protocols. Reachability to other destinations is unchanged. This is a policy for one lab interface, not a general edge configuration.

```ios
configure terminal
ip access-list extended CLIENT-HTTPS
 10 permit tcp 10.20.30.0 0.0.0.255 host 192.0.2.10 eq 443
 20 deny ip 10.20.30.0 0.0.0.255 host 192.0.2.10
 30 permit ip any any
exit
interface gigabitEthernet0/0
 ip access-group CLIENT-HTTPS in
end
```

### Verify and revert

- `show ip interface gigabitEthernet0/0` lists CLIENT-HTTPS in the inbound direction.
- `show ip access-lists CLIENT-HTTPS` shows the rule order and any counters available on the platform.
- From a client, make a normal HTTPS request to the lab server, then try HTTP. Verify that both services worked before applying the ACL. Otherwise HTTP failure does not demonstrate filtering.
- To undo the change, enter `no ip access-group CLIENT-HTTPS in` under G0/0. You do not need to delete the ACL itself.

Do not publish real management addresses, passwords, or keys. The server address in this exercise is from a documentation range.

### How it works

```mermaid
flowchart LR
    A["Client sends request"]
    B["Packet enters G0/0"]
    C["Evaluate inbound ACL"]
    D["Forward or drop"]
    E["Confirm rule counters"]
    A --> B --> C --> D --> E
```

The first TCP packet from a client on G0/0 reaches CLIENT-HTTPS in the inbound direction. A port 443 request to 192.0.2.10 matches entry 10. The same source and destination on port 80 match entry 20. Permitted packets proceed to normal routing. Denied packets never reach the lab server.

**Verify the trace:** Confirm that both services worked before the policy. After the change, try both requests again and inspect `show ip access-lists CLIENT-HTTPS` alongside application results.

### Practice

Allow the same access from a second client prefix without changing the first prefix's rule order. Write down how to revert the change and compare the relevant counters before and after your test.

**Self-check:** An ACL cannot create an application listener. Ping to this server from the client subnet fails because ICMP matches entry 20.

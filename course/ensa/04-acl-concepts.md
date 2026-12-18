# 04 ACL Concepts

**Outcome:** predict what an ACL does to a specific packet and explain the direction in which the ACL applies.

### Core rules

An ACL is an ordered list of matching rules. Processing stops at the first match. If no rule matches, the implicit deny applies. A standard IPv4 ACL matches the source address. An extended ACL can also match the protocol, destination, and, for TCP or UDP, ports. A router ACL alone is not a stateful firewall.

A wildcard of `0.0.0.255` means the first three octets must match and the final octet is ignored. For example, `10.20.30.0 0.0.0.255` matches 10.20.30.0/24. `host 10.20.30.15` matches exactly one IP address.

### Worked example

Consider three entries in order: permit TCP from 10.20.30.0/24 to 192.0.2.10 on port 443, deny any IP from that network to 192.0.2.0/24, then permit other IP traffic. HTTPS to 192.0.2.10 matches entry 1. HTTPS to 192.0.2.11 matches entry 2. Traffic to an unrelated prefix matches entry 3.

An inbound ACL checks a packet as it enters the selected interface. An outbound ACL checks it as it leaves. Describing a packet as "going to the server" does not identify its direction unless you also name the interface.

### How it works

```mermaid
flowchart LR
    A["Packet arrives"]
    B["Read next rule"]
    C["First match decides"]
    D["Apply permit or deny"]
    A --> B --> C --> D
```

An IPv4 packet from 10.20.30.25 reaches the input ACL with TCP destination 192.0.2.10 port 443. It matches the HTTPS permit and processing stops. Change only its destination to 192.0.2.11 and the first entry no longer matches. The next deny covers that server subnet and stops the packet. Without a matching entry, the implicit deny would apply.

**Verify the trace:** Write the two packet headers and matching rule numbers before testing. Compare your prediction with observed ACL counters on the lab router.

### Practice

Create a five-row test matrix with source, destination, protocol, port, and expected matching entry. Include DNS and TCP port 80. Identify the interface and direction for the ACL.

**Self-check:** TCP port 80 to 192.0.2.10 is blocked by entry 2. If you move the address-range deny above the HTTPS permit, it matches the HTTPS packet first.

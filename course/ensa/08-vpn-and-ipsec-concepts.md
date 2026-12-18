# 08 VPN and IPsec Concepts

**Outcome:** distinguish the transport, tunnel, and encryption policy, then identify the checks that help isolate a failure.

### VPN building blocks

A VPN connects devices through a logical channel. Site-to-site VPNs typically connect two networks through gateways. Remote-access VPNs connect individual users to resources. IPsec protects IP traffic. ESP can provide encryption and integrity with the negotiated algorithms. AH does not encrypt the contents. IKE negotiates parameters and establishes security associations (SAs). Tunnel mode encapsulates an entire original IP packet inside a new packet. In transport mode, the original IP header remains visible.

An established IKE SA does not prove the application flow is encrypted. Negotiation and application traffic are verified separately.

### Worked example

Two branches use different private networks. The transport between their gateways already works. List the flows the VPN should carry, such as 10.10.1.0/24 to 10.10.2.0/24. Separately document authentication, time, and key management requirements. Never include private keys in screenshots or a public repository.

| IOS XE command | What to examine |
|---|---|
| `show crypto ikev2 sa` | IKEv2 state and the expected peers |
| `show crypto ipsec sa` | Expected associations and encapsulation and decapsulation counters |
| `show ip route` | Reachability of transport and protected networks |

The exact commands depend on image and feature support. Packet Tracer may not support the required IPsec profile. Do not configure a production tunnel for this exercise.

### How it works

```mermaid
flowchart LR
    A["Match protected subnet"]
    B["Negotiate IKE and IPsec"]
    C["Encapsulate with ESP"]
    D["Cross the WAN"]
    E["Decapsulate and forward"]
    A --> B --> C --> D --> E
```

A packet from 10.10.1.20 to 10.10.2.30 matches the agreed protected networks. Once the necessary IKE and IPsec associations exist, the sending gateway can wrap the original packet in ESP tunnel mode. The public transport forwards the outer packet. The receiving gateway validates and decapsulates it before forwarding the original packet to the remote LAN.

**Verify the trace:** With a prepared lab tunnel, compare `show crypto ikev2 sa` and the relevant IPsec packet counters before and after an approved request. The IKE state alone does not confirm the flow.

### Practice

On a prepared lab, request sanitized counters before and after a normal, approved application request. Compare both directions. If IKE is up but the application does not increase IPsec counters, start with the route and whether the configured protected networks match the flow.

**Self-check:** Encryption does not resolve overlapping address space or create a route by itself.

## Tunneling, key exchange, and protection

- [**GRE** (Generic Routing Encapsulation)](../protocols/catalog/gre.md) - Encapsulates traffic without providing confidentiality by itself.
- [**IKEv2** (Internet Key Exchange version 2)](../protocols/catalog/ikev2.md) - Authenticates peers and negotiates security associations.
- [**IPsec** (Internet Protocol Security)](../protocols/catalog/ipsec.md) - Protects selected IP traffic according to the negotiated policy.

## Supplemental: GRE and DMVPN

Generic Routing Encapsulation (GRE) provides tunneling, not encryption on its own. Dynamic Multipoint VPN (DMVPN) combines multipoint GRE and the Next Hop Resolution Protocol (NHRP) to discover tunnel peers in a hub-and-spoke design. IPsec can protect tunnel traffic. When comparing WAN designs, identify which component handles encapsulation, peer discovery, and encryption. Draw the control and traffic paths separately before discussing a production deployment.

Read the [extended WAN lesson](../extended/03-wan.md) for a comparison with other WAN and VPN designs.

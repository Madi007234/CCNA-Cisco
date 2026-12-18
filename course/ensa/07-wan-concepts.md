# 07 WAN Concepts

**Outcome:** choose a WAN design for branch requirements and explain its trade-offs.

### Decision criteria

A WAN connects geographically separate networks. Compare throughput, delay, jitter, packet loss, recovery time, and provider support. Check the contract and how service levels are measured rather than relying only on advertised speed. Private transport limits who can access it but does not automatically encrypt data. The internet can act as the transport for a separate encrypted tunnel.

| Option | What it provides | What to verify |
|---|---|---|
| Leased line | Predictable connectivity between two sites | Cost and backup path |
| Provider MPLS VPN | Connectivity between multiple sites | SLA, responsibilities, encryption if required |
| Internet with IPsec | Quick deployment over available internet access | Backup independence and peak-hour quality |
| Mobile backup | Rapid recovery if the main link fails | Coverage, data allowance, and power |

### Worked example

A branch hosts video meetings and sends backups overnight. Stable delay and low loss matter more for calls than a high peak speed-test result. Two circuits in the same trench or dependent on the same power supply do not provide independent recovery.

### Verify

In your lab, compare `show interfaces`, `show ip route`, ping to an approved destination, and traceroute. A small sample of ICMP responses does not replace measurements over a suitable period. A different traceroute path does not necessarily indicate service failure.

### How it works

```mermaid
flowchart LR
    A["Branch sends traffic"]
    B["Choose available WAN path"]
    C["Provider carries traffic"]
    D["Remote site receives"]
    E["Compare service metrics"]
    A --> B --> C --> D --> E
```

With the main link available, branch video and scheduled backups cross the primary WAN according to the configured routing. In an approved lab failover, the route can move to a backup link. The application can recover even when its delay, loss, or upstream speed differs on the backup.

**Verify the trace:** Record the preferred route, latency, and loss before and during the lab failover. Confirm that the remote application works on both paths instead of relying only on ping.

### Cloud service and deployment models

Infrastructure as a Service (IaaS) supplies infrastructure while the customer manages the guest OS and applications. Platform as a Service (PaaS) provides a managed application platform so customers focus on code and data. Software as a Service (SaaS) delivers an application, while customers still manage how users and data are handled. Check the service agreement before assigning responsibilities.

Public cloud is offered for open use. Private cloud is for one organization. Community cloud serves organizations with common concerns. Hybrid cloud connects distinct cloud infrastructures for coordinated use or portability. A private IP does not establish a private cloud deployment. For a branch workload, check DNS, identity, routing and the return path before suggesting migration.

Historical comparison: Frame Relay uses virtual circuits on a shared provider network. Compare it conceptually with current Ethernet-based WAN services in the [extended WAN lesson](../extended/03-wan.md), not as a new deployment recommendation.

Reference: [NIST cloud computing definition](https://doi.org/10.6028/NIST.SP.800-145).

### Practice

For three branches, document the main link, backup, switchover criterion, and verification method. Explain what would happen if both paths depended on the same provider equipment.

**Self-check:** Connectivity between every site does not guarantee good video quality or data confidentiality. Measure both requirements independently.

## Point-to-point WAN links

- [**HDLC** (High-Level Data Link Control)](../protocols/catalog/hdlc.md) - Compare basic serial framing and the Cisco variant.
- [**PPP** (Point-to-Point Protocol)](../protocols/catalog/ppp.md) - Follow link negotiation and network-layer setup.

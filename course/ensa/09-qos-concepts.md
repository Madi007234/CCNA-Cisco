# 09 QoS Concepts

**Outcome:** explain classification, marking, and queuing, and decide which traffic needs priority under congestion.

### Mechanisms

Classify traffic first. Mark it where required and apply the policy at the relevant boundary. DSCP is a field in the IP header that identifies intended handling. Marking alone does not reserve resources at a bottleneck. Avoid trusting markings from every incoming port by default.

Queues determine how traffic is served under congestion. Shaping smooths transmission by delaying packets while queue capacity remains. Policing typically drops or remarks traffic that exceeds a configured rate. A low-latency queue can help voice traffic, but priority should be bounded so other classes still receive service.

### Worked example

A 20 Mb/s uplink carries voice, a business application, and backups. If voice needs 1 Mb/s, that does not mean giving it unlimited priority. Set delay and loss targets, measure traffic, and size the priority class accordingly. The provider's handling must be agreed on separately.

### Verify

```ios
show interfaces
show policy-map interface
```

Check the interface and direction of the policy, where packets are counted, and whether drops increase. Zero drops without competing traffic do not prove the policy works during congestion. Check counters in the lab, not by placing load on someone else's service.

### Practice

Define three classes for voice, a business application, and backups. For each class, write down a match rule, its behavior under congestion, and a counter that would confirm the policy. Explain what happens when the policy is installed inbound even though packets queue on the outbound link.

**Self-check:** QoS does not increase link capacity. It changes packet treatment where traffic is competing for that capacity.

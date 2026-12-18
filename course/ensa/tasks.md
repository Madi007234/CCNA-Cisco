# Enterprise Networking, Security, and Automation (ENSA) assignments

Build and test only on an isolated training topology. Each module is worth 10 points. Record the topology, platform version, commands or observations, and result. Label any unsupported simulation check NOT VERIFIED and supply the missing check as a plan, not a success claim. Use original evidence with credentials removed.

## 01 Single-Area OSPFv2 Concepts

**Scenario:** Three routers share one Ethernet segment. R1, R2 and R3 have router IDs 1.1.1.1, 2.2.2.2 and 3.3.3.3, and interface priorities 100, 50 and 0. Assume they start together before the election concludes.

**Task:** Predict DR, BDR and the ineligible router. Compare neighbor relationships with a separate two-router point-to-point segment. Explain why a FULL adjacency alone is not proof that a destination is reachable.

**Evidence and score:** Election prediction and rationale (4), neighbor output with roles and correct interpretation (4), forwarding check or a specific proposed test (2).

## 02 Single-Area OSPFv2 Configuration

**Scenario:** R1 and R2 share 10.50.0.0/30. R1 owns 10.50.10.0/24 and R2 owns 10.50.20.0/24. R2 also has a working connection to a third lab router that serves as the test exit.

**Task:** Configure area 0 with distinct router IDs and passive LAN interfaces. Verify the transit Hello and Dead timers. Originate the default on R2 only after testing the exit. Remove the R2 default and observe whether the external default withdraws at R1. In a copy, compare the displayed costs of two different link speeds before and after adopting a consistent reference bandwidth.

**Evidence and score:** FULL adjacency, timers and passive interface evidence (4), learned routes and default withdrawal (4), cost comparison with actual or calculated results clearly distinguished (2).

## 03 Network Security Concepts

**Scenario:** A fictional operations log shows an interface with recent drops, an unexpected successful login, and access to a restricted subnet from a known host.

**Task:** List one benign and one security-related explanation for each event. Prioritize what to verify first and identify two independent records to consult. Design AAA for device administration and WLAN access. Compare TACACS+ and RADIUS, least privilege and recovery access. Do not reproduce any attack.

**Evidence and score:** Evidence-based triage (4), workable AAA design with fallback and accounting (4), clear distinction between suspicion and confirmation (2).

## 04 ACL Concepts

**Scenario:** A student VLAN must reach an intranet server over TCP 443. A staff VLAN can reach all approved services. Student access to the server over other protocols is denied. Other student destinations must not be changed.

**Task:** Write an ordered decision table with source, destination, protocol and action. For each of four prepared packets, show the first matching rule. Predict how removing the final explicit permit for unrelated traffic changes the outcome.

**Evidence and score:** Policy and rule order (4), four packet decisions (4), correct implicit deny explanation (2).

## 05 ACLs for IPv4 Configuration

**Scenario:** Client A is 10.50.10.10/24, client B is 10.50.10.11/24, and the lab web server is 10.50.20.20/24. Both clients can open the server before filtering.

**Task:** Write a named extended ACL on the incoming client-LAN interface. Allow A to TCP port 80 on the server, deny other traffic to that server and preserve unrelated traffic. Verify these three outcomes with the relevant application protocol.

**Evidence and score:** Baseline and applied interface or direction (3), three post-change checks (5), counters or a supported substitute and explanation of why ping is not an HTTP test (2).

## 06 NAT for IPv4

**Scenario:** Two lab clients in 10.80.10.0/24 must reach a test HTTP service on the other side of an edge router. The outside edge address is 203.0.113.2/30 and the server is 203.0.113.1/30.

**Task:** Configure PAT for the two clients through the outside interface. Observe overlapping application sessions and explain how the translation table distinguishes them. Remove the test configuration only after capturing evidence.

**Evidence and score:** Inside and outside assignments plus source selector (4), evidence of both clients translating and reaching the service (4), distinction between translation and security policy (2).

## 07 WAN Concepts

**Scenario:** A campus and two branches share a document service. The branches have Internet access, need encrypted transport and should remain usable during a local provider outage where feasible.

**Task:** Compare Metro Ethernet, MPLS L3VPN and Internet with site-to-site IPsec. Design a primary option and one realistic fallback, with responsibilities, termination points, return paths, addressing and failure scope. Distinguish an IaaS placement from SaaS in a separate service decision.

**Evidence and score:** Tradeoff table grounded in the requirements (4), labeled design and fault case (4), clear service model distinction (2).

## 08 VPN and IPsec Concepts

**Scenario:** Two fictional sites have LANs 10.70.10.0/24 and 10.70.20.0/24. The learner must explain how only intended test traffic would be protected.

**Task:** Draw the underlay and overlay. Identify the traffic selectors, peers, and separate roles of IKE and IPsec. Given synthetic counters with outbound encryption increasing on one peer but no inbound decryption on the other, propose three defensive checks before changing configuration.

**Evidence and score:** Correct diagram and selector intent (4), accurate protocol roles (3), three checks grounded in the counters and expected application path (3). No production tunnel is required.

## 09 QoS Concepts

**Scenario:** A branch link carries interactive voice, file copies and routine web requests. The instructor gives a synthetic interval with 92% utilization and increased queue drops.

**Task:** Create a classification and marking plan and decide where queueing, shaping and policing could be used. In a supported disposable simulator, mark one controlled diagnostic flow and verify the class counter. Otherwise, trace the synthetic packets and explain the expected treatment.

**Evidence and score:** Plausible class plan and priorities (4), counter or offline trace (4), explanation of why marking does not guarantee latency (2).

## 10 Network Management

**Scenario:** R1 reports an interface down event with severity 3 while S1 reports a configuration event at severity 5. Device clocks differ by five minutes. The monitoring policy forwards warnings and more urgent messages.

**Task:** Determine which events should be collected at that threshold. Design NTP verification, syslog filtering and read-only SNMPv3 monitoring. Use a sample poll and notification to distinguish manager-initiated reads from device-initiated communication.

**Evidence and score:** Correct inclusion and severity explanation (3), timestamp verification plan (3), SNMPv3 authPriv and scope design by supported device (4).

## 11 Network Design

**Scenario:** Three training buildings have 60, 28 and 12 endpoints. A separate management network needs 12 host addresses. Use 10.90.0.0/24 and allow for the default gateways in each subnet.

**Task:** Allocate non-overlapping subnets. Design access and distribution layers, VLAN-to-subnet mappings, uplink redundancy and gateway locations. Mark which single link or device failure each redundancy choice addresses. Keep future growth explicit rather than hiding it in a diagram.

**Evidence and score:** Viable address and VLAN plan (4), labeled physical and logical design (4), one represented failure and its expected effect (2).

## 12 Network Troubleshooting

**Scenario:** An isolated lab client can ping its gateway but not a server on another LAN. Provided observations show an active uplink, an installed forward route, and no matching return route on the remote gateway.

**Task:** Write a fault hypothesis and list discriminating checks from the client, both gateways and the server. In a lab copy, add only the missing return route, then verify connectivity and rule out a regression on an existing test path. Keep a rollback plan.

**Evidence and score:** Evidence-driven hypothesis (3), baseline and single reversible change (4), working forward and reverse checks plus rollback (3).

## 13 Network Virtualization

**Scenario:** Two organizations share an IP-capable transit network but each uses 10.10.0.0/24 internally. They must stay logically separate.

**Task:** Design isolated forwarding contexts and draw an underlay that remains independent of tenant addressing. Explain the role of VRF segmentation and where an overlay can carry a tenant's traffic. Compare the isolation provided by a network VRF with that provided by a VM or container.

**Evidence and score:** Diagram with separate forwarding contexts (4), accurate underlay and overlay distinction (4), test that shows same-tenant reachability without unintended inter-tenant forwarding (2).

## 14 Network Automation

**Scenario:** Intended port state is Gi1/0/7 up in VLAN 20. The observed JSON snapshot says it is up in VLAN 10. Gi1/0/8 was not captured.

**Task:** Write a small offline script or decision table that classifies expected records as match, mismatch or missing. Produce a second passing sample. Explain which REST methods would retrieve and update inventory and why a 202 response is not completed validation. Sketch an Ansible read-only collection plan without live deployment.

**Evidence and score:** Three test cases including missing data (4), sensible API semantics and read-back plan (4), reproducible command or transparent manual calculation (2).

## 15 Discovery: CDP and LLDP

**Scenario:** The cable map says S1 Gi0/1 connects to S2 Gi0/2. The lab has one Cisco-only path and one path with devices that support LLDP.

**Task:** On authorized links, compare CDP and LLDP results with the intended map. Check local and advertised remote ports in both directions where supported. Disable discovery on one marked access-facing test port, allow cached entries to age out and restore the approved configuration. Explain why missing advertisements alone cannot prove the cable is down.

**Evidence and score:** Neighbor and port comparison (4), before and after observations with restoration (4), correct scope and interpretation (2).

## 16 Controller-Based Networking and SD-Access

**Scenario:** A branch underlay can reach all fabric nodes, but a synthetic snapshot shows a client associated with the wrong virtual network. The controller inventory request succeeds.

**Task:** Draw management, control and data plane responsibilities. Label one northbound controller API and one southbound interaction. Trace the intended client path through underlay, VXLAN overlay, LISP control plane and policy. Identify the first observation that would distinguish wrong segmentation from an underlay failure.

**Evidence and score:** Correct plane and API labels (4), technically accurate fabric path (4), independent verification beyond the successful inventory request (2). Use provided or invented training data if the simulator does not model the fabric.

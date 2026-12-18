# Extended CCNA labs

Build each network from scratch, check it with show commands, and explain what the results mean. These are original training exercises, not real exam questions.

| Lesson | Practice | Evidence to collect |
| --- | --- | --- |
| [Switching](01-switching.md) | VLANs, trunks, Rapid PVST+, LACP, DHCP snooping | VLAN and trunk output, connectivity with one LACP member down, a DHCP lease |
| [Routing](02-routing.md) | OSPFv2, HSRP, IPv4 ACLs, QoS classification | OSPF neighbor and route, HSRP role change, one allowed and one blocked request |
| [WAN](03-wan.md) | HDLC and PPP, Metro Ethernet, MPLS and VPN tradeoffs | Interface status, encapsulation, and a written design decision |
| [IPv6](04-ipv6.md) | Neighbor Discovery, SLAAC, static routes, OSPFv3 | Addresses, neighbors, a remote route and a successful LAN-to-LAN check |
| [Automation](05-automation.md) | Compare JSON inventories, read device state with Ansible, explain SDN | A report comparing intended and observed state |
| [Practice questions](../assessments/extended.json) | Answer first, then read each explanation | You can explain why your chosen answer is correct |

## Which exam version applies?

As of December 2026, CCNA 200-301 v1.1 is current. Cisco says v1.1 is available through February 2, 2027, and v2.0 starts on February 3, 2027. Before booking, check the objectives for your exam date.

| Topic | v1.1 | v2.0 |
| --- | --- | --- |
| VLANs, 802.1Q, LACP | Configure and verify | Configure, including SVIs, and troubleshoot connectivity |
| Rapid PVST+ | Interpret roles, states and protective features | Configure basic operations |
| IPv4 and IPv6 static routing | Configure and verify | Troubleshoot |
| Single-area OSPF | Configure OSPFv2 | Configure OSPFv2 and OSPFv3 for IPv6 |
| HSRP and VRRP | Explain first-hop redundancy | Interpret HSRP and VRRP operational status |
| DHCP, AAA, IPv4 ACLs | DHCP client and relay, AAA concepts, ACL and Layer 2 security configuration | Troubleshoot DHCPv4 client, server and relay, configure management AAA clients, IPv4 ACLs and Layer 2 security |
| QoS | Explain per-hop treatment | Not a standalone objective in the published outline |
| IPsec and automation | IPsec, SDN and REST concepts, recognize management tools | IPsec and management approaches, use Ansible to execute commands |
| VTP, port-based 802.1X, EIGRP, eBGP, serial WAN, Frame Relay, GRE and DMVPN | Supplementary, not standalone objectives in the published outline | Supplementary, not standalone objectives in the published outline |

Cisco may update the objectives. See the [CCNA certification page](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html), [transition dates](https://blogs.cisco.com/learning/stay-on-track-get-certified-before-the-ccna-refresh), [v1.1 objectives](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf) and [v2.0 objectives](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).

## How to run each lab

1. Create a separate Packet Tracer file for each lab. Do not connect training equipment to a production network.
2. Use show ip interface brief or show interfaces status to check actual interface names. The examples use common names, not universal ones.
3. Save an initial copy. After configuration, run the verification steps and record the simulator version, device model and actual output.
4. If a command is unavailable, check the configuration mode and IOS context help. If the model lacks the feature, record the limitation. An authorized CML image or training device can cover features your model does not support.
5. Mark each check PASS, FAIL or NOT VERIFIED. An expected result in this guide is not proof that you observed it.

Cisco explains that Packet Tracer implements a subset of device features and uses simplified models in the [official FAQ](https://prelogin-authoring.netacad.com/sites/default/files/cisco-packet-tracer-faq.pdf#page=5).

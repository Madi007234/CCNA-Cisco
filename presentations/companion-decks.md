# INF 313 practice presentations

These are newly authored English companions to the eleven topics in the [INF 313 lecture guide](../docs/inf313-lecture-guide.md). They are not the original instructor slides and do not contain their artwork, exam material, credentials, or student information. Each file has five slides: objectives, a process diagram, a worked example, a lab check, and a self-check question. Diagrams and text remain editable in PowerPoint.

| Lecture | Download |
| --- | --- |
| 1. Introduction to Computer Networks | [PPTX](01-introduction-to-computer-networks.pptx) |
| 2. Basic IOS Configuration and CLI | [PPTX](02-basic-ios-configurations-and-cli.pptx) |
| 3. Application Layer Protocols | [PPTX](03-application-layer-protocols.pptx) |
| 4. Transport Layer | [PPTX](04-transport-layer.pptx) |
| 5. Network Layer and IPv4 Subnetting | [PPTX](05-network-layer-and-ipv4-subnetting.pptx) |
| 6. IPv6 Subnetting and ICMP | [PPTX](06-ipv6-subnetting-and-icmp.pptx) |
| 7. Routing Concepts and Static Routing | [PPTX](07-routing-concepts-and-static-routing.pptx) |
| 8. OSPF Dynamic Routing | [PPTX](08-ospf-dynamic-routing.pptx) |
| 9. Ethernet, MAC Addressing and ARP | [PPTX](09-ethernet-mac-addressing-and-arp.pptx) |
| 10. VLAN and Inter-VLAN Routing | [PPTX](10-vlan-and-inter-vlan-routing.pptx) |
| 11. STP and EtherChannel | [PPTX](11-stp-and-etherchannel.pptx) |

Select a file on GitHub and use **Download raw file** if the file page opens instead of downloading. Open the saved file in PowerPoint or another editor that supports PPTX. Perform the exercises only in Packet Tracer or a lab you are authorized to use.

## Source and checks

[content.json](content.json) contains the slide text. [generate.py](generate.py) creates the PowerPoint files and [SHA256SUMS.txt](SHA256SUMS.txt). The generator requires Python 3.10+ and `python-pptx==1.0.2`.

```bash
python -m pip install python-pptx==1.0.2
python presentations/generate.py
python presentations/validate.py
```

On macOS or Linux, substitute `python3` if the command is not named `python`. The validator checks the ZIP integrity, slide count, file digests, editable arrow shapes and shape bounds.

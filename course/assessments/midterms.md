# Practice midterms

These three self-assessments cover the first part of each study track. They are open practice, not the university's or Cisco's official exams.

| Exam | Coverage | Command | Suggested time |
| --- | --- | --- | --- |
| [ITN midterm](#itn-midterm) | Modules 1-10 | `python3 -m ccna quiz itn-midterm` | 20 minutes |
| [ENSA midterm](#ensa-midterm) | Modules 1-8 | `python3 -m ccna quiz ensa-midterm` | 20 minutes |
| [INF 313 midterm](#inf-313-midterm) | Practice lectures 1-8 | `python3 -m ccna quiz inf313-midterm` | 20 minutes |

Each has 10 questions, worth one point each. The command shows feedback after each answer. For a closed-note attempt, record your answers first and review the explanations after. Use `py -3` in Windows PowerShell. The optional simulator task is graded separately.

## ITN midterm

**Study first:** [network models](../itn/03-protocols-and-models.md), [Ethernet](../itn/07-ethernet-switching.md), [address resolution](../itn/09-address-resolution.md), and [router configuration](../itn/10-basic-router-configuration.md).

**Practical follow-up:** Build the [dual-stack router lab](../../labs/router-dual-stack/README.md). Draw the first IPv4 frame from PC-A toward PC-B, label the destination MAC and IP, and verify reachability in both directions.

## ENSA midterm

**Study first:** [OSPFv2 configuration](../ensa/02-single-area-ospfv2-configuration.md), [IPv4 access controls](../ensa/05-acls-for-ipv4-configuration.md), [NAT](../ensa/06-nat-for-ipv4.md), and [VPN and IPsec](../ensa/08-vpn-and-ipsec-concepts.md).

**Practical follow-up:** Complete the [OSPF lab](../../labs/ospf-static-default/README.md). Record the neighbor state, a learned route, and a successful remote-LAN test. Explain why a FULL adjacency alone cannot prove the test will pass.

## INF 313 midterm

**Study first:** [original lecture PDFs](../../presentations/README.md), especially IPv4 and IPv6 addressing, static routing, and the OSPF lecture.

**Practical follow-up:** Complete the [static routing starter](../../labs/packet-tracer/lab12-static-routing.pka). Annotate the destination prefix, chosen next hop, expected return path, and evidence from the simulation.

## Practical scoring

| Evidence | Points |
| --- | ---: |
| Accurate topology and address plan | 2 |
| Relevant show command output and correct interpretation | 2 |
| End-to-end evidence and a justified troubleshooting decision | 2 |
| **Total** | **6** |

Use only Packet Tracer or equipment you are authorized to configure. Keep the theory and practical scores separate.

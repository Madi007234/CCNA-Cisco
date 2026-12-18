# CCNA Cisco

Learn networking by building it. Start with a single switch, work through IPv4 and IPv6, then connect a small campus with VLANs, routing, and access controls. Practice a subset of Cisco IOS commands locally before testing the network in Packet Tracer.

[Curriculum](course/README.md) · [Topic map](course/TOPICS.md) · [Glossary](course/GLOSSARY.md) · [PowerPoint slides](presentations/README.md) · [Protocols and OSI](course/protocols/README.md) · [Books and task branches](docs/branches.md) · [Download Packet Tracer](https://www.netacad.com/resources/lab-downloads) · [Packet Tracer starter labs](labs/packet-tracer/README.md) · [Practice resources](docs/packet-tracer-resources.md) · [IOS command reference](docs/ios-command-reference.md) · [Hardware gallery](docs/hardware-gallery.md) · [Play the quizzes](https://madi007234.github.io/CCNA-Cisco/)

## Find materials and choose a branch

1. Start with the [curriculum index](course/README.md) for the lesson order. Pick a section in the [branch index](docs/branches.md). The `book/` branches organize the course, and the `task/` branches open an individual assignment.
2. Open a branch and read its README first. On GitHub, use the branch picker beside the file list, or use the branch links in the index. To work offline, choose **Code → Download ZIP** from that branch, or clone it:
   
   ```sh
   git clone --single-branch --branch task/router-dual-stack https://github.com/Madi007234/ccna-cisco.git
   ```
3. In a graded lab, open `labs/<id>/README.md` for wiring, addresses, deliverables, and expected results. Start from `starter/`. Use `examples/` after attempting the task.
4. Build the topology in Packet Tracer when the task needs live packet checks. Save IOS configuration text to `submissions/` for the local checker or to `submissions/student/` for [GitHub grading](docs/classroom.md).

| Folder | What you will find |
| --- | --- |
| `course/itn/`, `course/ensa/`, `course/extended/` | Lessons, worked examples, and module exercises |
| `course/assessments/` | Original self-check question banks |
| `labs/` | Topologies, starter configs, checklists, and reference configs |
| `docs/` | Packet Tracer setup, INF 313 lecture guide, worked solutions, and classroom instructions |
| `quiz/` | Browser quiz with explanations and scoring |
| `presentations/` | Eleven editable PowerPoint decks matching the existing INF 313 practice topics |
| `ccna/`, `tests/` | Offline console, grader, and its tests |

## Quick start

Install Python 3.10 or later, download the repository through **Code → Download ZIP**, and open a terminal in the extracted directory. No pip packages are required.

- **Windows:** `py -3 -m ccna list`
- **Linux and macOS:** `python3 -m ccna list`

Try the practice console. Text before the prompt is not part of the command.

```text
python3 -m ccna console router-dual-stack R1
lab> enable
lab# configure terminal
lab(config)# ipv6 unicast-routing
lab(config)# interface GigabitEthernet0/0
lab(config-if)# ip address 192.168.10.1 255.255.255.0
lab(config-if)# no shutdown
lab(config-if)# :grade
lab(config-if)# :save
lab(config-if)# :quit
```

Use `py -3` instead of `python3` in Windows PowerShell. This example is only part of the lab. The score tells you what is missing, and the full address plan is in the [dual-stack lab](labs/router-dual-stack/README.md).

## Labs

Download the [Packet Tracer starter activities](labs/packet-tracer/README.md) to practice directly in the simulator. The configuration labs below use the separate Python checker.

| Lab | What it covers |
| --- | --- |
| [Switch management](labs/switch-access-management/README.md) | Management VLAN, SVI, and SSH access |
| [Dual-stack router](labs/router-dual-stack/README.md) | IPv4, IPv6, and interface configuration |
| [VLAN and EtherChannel](labs/vlan-etherchannel/README.md) | Access ports, trunks, and LACP |
| [OSPF and default route](labs/ospf-static-default/README.md) | Adjacency and default route propagation |
| [IPv4 ACL](labs/ipv4-acl/README.md) | Traffic filtering and rule order |
| [Campus network](labs/campus-capstone/README.md) | VLANs, DHCP, and inter-VLAN routing |

Each lab includes a connection or addressing plan, starter files, a rubric, and reference configurations. For longer hands-on builds, try the [two Packet Tracer assessments](docs/packet-tracer-finals.md). For targeted practice, see [Edge NAT](labs/guided/nat-at-the-edge.md), [DHCP relay troubleshooting](labs/guided/dhcp-relay-troubleshooting.md), or [SLAAC and stateless DHCPv6](labs/guided/ipv6-slaac-dhcpv6.md).

Save `show running-config` as a UTF-8 text file named for the device, such as `submissions/R1.cfg`, or use `:save` in the console. Then run:

```sh
python3 -m ccna grade router-dual-stack submissions --json result.json
python3 -m ccna quiz itn-addressing
```

The checker reads configuration text and scores it by mode. It does not run Cisco IOS or read `.pkt` or `.pka` files. Use [Packet Tracer](docs/packet-tracer.md) to verify ping, neighbor formation, and traffic filtering.

## INF 313 practice and solutions

Use the [real equipment guide](docs/real-equipment.md) before touching a switch or router. The [INF 313 lecture guide](docs/inf313-lecture-guide.md) follows the eleven practice lectures. Use the [four-segment campus workshop](labs/guided/four-segment-campus.md) for a fresh integrated task and the [worked solutions](docs/worked-solutions.md) after attempting the labs. The [browser quiz](https://madi007234.github.io/CCNA-Cisco/) draws a mixed round from verified questions in the instructor's INF 313 question bank.

## Course material and CI

Start with [Introduction to Networks](course/README.md#introduction-to-networks), then move on to [ENSA](course/README.md#enterprise-networking-security-and-automation) and the [supplemental practice](course/README.md#supplemental-practice). The questions and assessments are original practice material, not Cisco exam items or an official Cisco course.

For local tests, run `python3 -m unittest discover -s tests`. [GitHub Actions](https://github.com/Madi007234/ccna-cisco/actions) covers Windows, Linux, and macOS. See [classroom setup](docs/classroom.md) for automated student submissions. The device photos retain the separate licenses listed in the [hardware gallery](docs/hardware-gallery.md).

---

built with ❤️ by mjk

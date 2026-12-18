# CCNA Cisco

A hands-on networking course. Start with one switch, route between networks, and build toward a small campus. Each lab asks you to make a prediction, configure the devices, and collect evidence that the network behaves as expected.

[Start as a student](docs/student-workflow.md) | [Curriculum](course/README.md) | [Study map](course/TOPICS.md) | [Practice quiz](https://madi007234.github.io/CCNA-Cisco/)

## The lab network

```mermaid
flowchart LR
    PCA["PC-A<br/>IPv4 + IPv6"] --- SWA["SW-A<br/>Access switch"]
    SWA --- R1["R1<br/>IPv4 + IPv6 routing"]
    R1 --- SWB["SW-B<br/>Access switch"]
    SWB --- PCB["PC-B<br/>IPv4 + IPv6"]
    classDef host fill:#10293a,stroke:#77d4ed,color:#eff9ff
    classDef edge fill:#182a32,stroke:#92e6a7,color:#effff5
    classDef route fill:#362b14,stroke:#f6d46a,color:#fff7db
    class PCA,PCB host
    class SWA,SWB edge
    class R1 route
```

In the [first routing lab](labs/router-dual-stack/README.md), put the two PCs on separate LANs, configure their gateways, and verify both IPv4 and IPv6 connectivity. The Python checker reads exported IOS configurations. Packet Tracer shows what the packets actually do.

## Choose a track

| Track | What you will do |
| --- | --- |
| [Network fundamentals](course/README.md#introduction-to-networks) | Read frames and packets, plan IP addresses, and configure the first router and switch. |
| [Switching and routing practice](docs/srwe-bridge.md) | Build VLANs and trunks, verify STP and EtherChannel, and compare static and dynamic routes. |
| [Enterprise networking](course/README.md#enterprise-networking-security-and-automation) | Configure OSPF and ACLs, then study NAT, WAN design, operations, and automation. |
| [INF 313 lectures](presentations/README.md) | Read the original PDFs alongside the matching notes and labs. |

## Work on a lab

1. [Fork the repository](docs/student-workflow.md#1-make-a-copy). Keep your practice branches and commits in your fork.
2. Choose a [configuration lab](docs/branches.md#graded-configuration-labs) or download a [Packet Tracer starter activity](labs/packet-tracer/README.md). Use the [official simulator installer](https://www.netacad.com/resources/lab-downloads).
3. Save your own configuration, [run the checker](docs/student-workflow.md#2-complete-your-first-lab), and verify traffic inside the simulator. The GitHub Actions workflow can run the same configuration check in your fork.

| From the repository root | Command |
| --- | --- |
| Windows PowerShell | `py -3 -m ccna list` |
| Linux or macOS | `python3 -m ccna list` |
| JavaScript forwarding lab | `node examples/forwarding/forwarding.mjs examples/forwarding/routes.json 192.0.2.200` |

## Install the offline checker

Download the Python wheel from [Releases](https://github.com/Madi007234/CCNA-Cisco/releases), then run these commands from the download directory. On Windows, use `py -3` instead of `python3`.

```sh
python3 -m pip install ccna_cisco_study-1.0.0-py3-none-any.whl
python3 -m ccna list
```

The [container package](https://github.com/Madi007234/CCNA-Cisco/pkgs/container/ccna-cisco) is an alternative. It uses Linux containers, including in Docker Desktop on Windows and macOS.

```sh
docker run --rm --network none ghcr.io/madi007234/ccna-cisco:1.0.0 list
```

The packages contain the offline console, grading rubrics, and practice quizzes. Use a fork for the full course and Packet Tracer activities.

## Reference desk

| Resource | Use it when you need to |
| --- | --- |
| [Protocol guide](course/protocols/README.md) and [glossary](course/GLOSSARY.md) | Follow a packet or look up a protocol, layer, or abbreviation. |
| [IOS commands](docs/ios-command-reference.md) and [real equipment](docs/real-equipment.md) | Find a verification command or prepare work on an authorized device. |
| [Programming labs](examples/README.md) | Run focused exercises in Python, JavaScript, Go, C, Java, and Perl. |
| [All task branches](docs/branches.md) and [worked solutions](docs/worked-solutions.md) | Find a separate task or review a solution after trying it. |
| [Classroom setup](docs/classroom.md) and [course checks](https://github.com/Madi007234/CCNA-Cisco/actions) | Run the grader in a classroom or see the Windows, Linux, and macOS test results. |

Use only Packet Tracer or lab equipment you are authorized to configure. This project is independent of Cisco Networking Academy.

                                                                                **built with ❤️ by mjk
**

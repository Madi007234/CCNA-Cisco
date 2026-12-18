# CCNA Cisco

Learn networking by building it. Follow a frame through a switch, route between VLANs, and use your own command output to explain why the network works.

## Start here

| I want to… | Go to |
| --- | --- |
| **Study in order** | [Curriculum](course/README.md) - lessons, original INF 313 slides, and checkpoint exams. |
| **Build a network** | [Student lab guide](docs/student-workflow.md) - pick a lab and grade your own configuration. |
| **Look up a protocol** | [Protocol reference](course/protocols/README.md) - the OSI layers, individual protocols, and packet walkthroughs. |
| **Check what I remember** | [Mixed practice quiz](https://madi007234.github.io/CCNA-Cisco/) - answer a short round, review misses, and try them again. |
| **Find a Cisco IOS command** | [Cisco IOS Command Guide](docs/ios-command-reference.md) - command tables by topic and commented configurations. |
| **Practice subnetting** | [Subnetting trainer](https://madi007234.github.io/CCNA-Cisco/subnetting/) - IPv4 and IPv6 cases with instant grading. |

## How to use this course

Read lessons, use the browser practice tools, and download Packet Tracer starters without an account. Fork the repository when you want your own copy for lab work. If the course helps you, share the original repository link with others studying for the CCNA.

1. **Choose a module.** In the curriculum, read the topic and open **Lecture** if slides are available. Keep the protocol reference nearby when a packet or command is unfamiliar.
2. **Work in your own fork.** Fork the repository on GitHub, clone your fork, and create a work branch for the lab. The student lab guide walks through these steps and explains how to turn on Actions in your fork.
3. **Build and verify.** Start with `router-dual-stack`. Configure both LANs, predict the gateway and next hop, and test IPv4 and IPv6 reachability. Export each device's IOS configuration into `submissions/` using the device names listed in the lab.
4. **Grade and review.** From the checkout root, run the checker. Fix failed checks and rerun it. The checker validates the exported configuration, not live traffic. Confirm forwarding in Packet Tracer or on authorized lab equipment. Use a mixed quiz round to revisit weak topics.

```sh
# macOS or Linux
python3 -m ccna grade router-dual-stack submissions
```

```powershell
# Windows PowerShell
py -3 -m ccna grade router-dual-stack submissions
```

If you only need the local checker, follow the [installation guide](docs/install.md). The [programming labs](examples/README.md) use Python, JavaScript, Go, C, Java, and Perl.

<sub>Independent study resource, not affiliated with Cisco Networking Academy.</sub>

<p align="center"><strong>built with ❤️ by mjk</strong></p>

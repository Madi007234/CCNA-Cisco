# Introduction to Networks: Practical Tasks

Build your own Packet Tracer topology where a simulator is appropriate. These assignments do not depend on an existing topology file. Use the suggested documentation addresses only inside your lab, record the model and simulator version, and sanitize screenshots and configurations.

Each task is worth 10 points: 2 for the plan, 4 for the procedure, and 4 for verifiable evidence and explanation. To pass, submit the evidence listed for that task and account for a result you could not reproduce instead of claiming success.

## 01. Networking Today

**Setup:** Open a small campus help desk with two wired workstations and one local switch.

1. Two PCs, one switch and two usable access ports. Assign 192.0.2.11/24 and 192.0.2.12/24.
2. Draw the physical topology and label endpoint, intermediate device, port and link.
3. Prove same-LAN connectivity in Packet Tracer, then disconnect one workstation link and identify which user loses connectivity.

**Submit to pass:** Restore the link and explain what additional device and route a separate campus subnet would require.

## 02. Basic Switch and End Device Configuration

**Setup:** Prepare a new lab switch for repeatable local management.

1. One IOS switch and one PC connected to an active access port. Use 192.0.2.21/24 for the PC and 192.0.2.2/24 for the switch management interface.
2. Set the hostname and a clear interface description. Record how the prompt changes between EXEC and configuration modes.
3. Use a lab-provisioned management VLAN and active member port. Configure the management SVI, enable it if needed, and prove access from the PC.

**Submit to pass:** Save the verified configuration and compare relevant startup and running lines. Do not include real passwords in the submission.

## 03. Protocols and Models

**Setup:** Explain the header changes during a local request that crosses a router.

1. Two LANs, one router and two hosts. Use client 192.0.2.10/24 and server 198.51.100.10/24, with the first usable address of each LAN as its gateway.
2. Set up a simulator service or use ICMP if the image lacks a suitable application.
3. Capture the same outbound packet on both Ethernet links. Mark the frame, IP packet, and any transport fields used by your service.

**Submit to pass:** Describe encapsulation at the sender, forwarding at the router and decapsulation at the destination.

## 04. Physical Layer

**Setup:** Investigate why a patched workstation is listed as disconnected.

1. One switch, one PC and two normal copper interface choices in Packet Tracer or an isolated physical lab.
2. Record the negotiated speed, duplex and link state on a working port if exposed by the device.
3. Move the test cable to a known unused or administratively disabled lab port. Classify physical disconnection separately from administrative shutdown.

**Submit to pass:** Restore an approved port and retest. Explain what the simulator cannot establish about real cable quality.

## 05. Number Systems

**Setup:** Prepare subnet and frame-type values for a switch technician.

1. Paper or a local calculator. Use decimal values 45, 173 and 224 and hexadecimal values 0x0806 and 0x86DD.
2. Write the three decimal values as eight binary bits and annotate the place values.
3. For each hexadecimal value, write the two bytes in binary and verify the conversion in reverse.

**Submit to pass:** Apply a bitwise AND to the last octet of 192.0.2.173 with the final octet of a /27 mask. Show each operand and result in binary.

## 06. Data Link Layer

**Setup:** Reason about local delivery without confusing a frame with an IP packet.

1. Two PCs and one switch on a single Ethernet LAN. Use 192.0.2.31/24 and 192.0.2.32/24.
2. Generate ordinary traffic and inspect a representative frame in the simulator.
3. Label destination MAC, source MAC, EtherType and payload. Note which wire fields are absent from your capture view.

**Submit to pass:** Change the packet destination to a different documentation subnet without adding a gateway and explain where the host's decision stops.

## 07. Ethernet Switching

**Setup:** Track a switch learning hosts and moving a workstation between ports.

1. Three lab PCs on one switch in one access VLAN. Use distinct valid addresses in 192.0.2.0/24.
2. On a fresh lab instance, record the dynamic forwarding table and predict which eligible ports can receive an unknown unicast if your simulator exposes one.
3. Generate normal communication between the first two PCs and inspect how source MAC entries appear.

**Submit to pass:** Move one PC to another approved access port in the same VLAN. Send traffic from it and verify the learning update.

## 08. Network Layer

**Setup:** Compare two routes to parts of the same destination range.

1. One lab router with two reachable next hops. Prepare one general route covering 203.0.113.0/24 and one more-specific route covering part of it.
2. Pick and record one destination inside both routes and one inside only the general route.
3. Predict the outgoing next hop for both destinations. Use targeted route queries to check the actual selection.

**Submit to pass:** Remove or disable the more-specific route in the isolated topology and repeat the same lookup. Restore the baseline afterward.

## 09. Address Resolution

**Setup:** Explain why a client targets the gateway MAC when visiting a remote subnet.

1. One router connecting 192.0.2.0/24 and 198.51.100.0/24, two hosts, and an optional same-LAN peer.
2. On a fresh simulator client, inspect the initial ARP exchange before a normal same-LAN or remote test packet.
3. Record the ARP target IPv4 address, the returned MAC, and the destination IP in the actual test packet.

**Submit to pass:** Repeat the request and distinguish cached resolution from a new ARP exchange. Note any simulation limitations.

## 10. Basic Router Configuration

**Setup:** Bring two classroom subnets online through one router.

1. One router and two PCs on separate Ethernet interfaces. Use LANs 192.0.2.0/24 and 198.51.100.0/24.
2. Assign documented router interface addresses, enable those interfaces and configure client addresses and gateways.
3. Verify each PC can reach its own gateway before testing across the two LANs. Compare the router's interface and connected-route state.

**Submit to pass:** Save the configuration, then document how a wrong client gateway would appear without making the change on a real device.

## 11. IPv4 Addressing

**Setup:** Allocate space for three departments and a point-to-point classroom link.

1. Planning worksheet. Start with 192.0.2.0/24. The LANs need 54, 26 and 12 client addresses respectively, plus one gateway each. Use a conventional /30 for the link.
2. Plan allocations from largest to smallest. State each prefix, usable range, broadcast and unused address space.
3. Assign one sample host and its gateway in each LAN. Check for reserved addresses, overlaps and insufficient capacity.

**Submit to pass:** Build one pair of LANs in a simulator and test the chosen addresses with a router.

## 12. IPv6 Addressing

**Setup:** Connect two IPv6 lab LANs and explain which addresses have local scope.

1. One router and two IPv6 hosts. Derive two distinct /64 lab prefixes from 2001:db8:1200::/48.
2. Configure either static global addresses or a supported SLAAC setup and document the method per host.
3. Record global and link-local addresses and identify the route or router advertisement that gives each host a next hop.

**Submit to pass:** Generate ordinary cross-LAN traffic. Inspect one NDP exchange or neighbor-table entry and explain why IPv4 ARP is absent.

## 13. ICMP

**Setup:** Separate local gateway, remote network and application evidence in a diagnostic run.

1. Two routed documentation LANs with a client and test server, plus ordinary ICMP and a locally configured application.
2. Record a baseline ping to the gateway and remote lab server, then run traceroute or tracert toward the server.
3. Stop only the test application while leaving network interfaces active. Repeat ping and the application test.

**Submit to pass:** Restore the application and explain what an unanswered traceroute hop or a successful echo can and cannot prove.

## 14. Transport Layer

**Setup:** Compare a TCP session with a UDP exchange on an isolated service network.

1. One test client and one local server. Use HTTP over TCP and DNS over UDP when supported by the simulator.
2. Generate normal requests to both services and identify the client and server transport endpoints.
3. For TCP, identify SYN, SYN-ACK and ACK if the capture starts before the connection. For UDP, record the datagram and any application reply.

**Submit to pass:** Describe what an acknowledgment means and explain why an absent UDP response is not by itself a transport-layer error message.

## 15. Application Layer

**Setup:** Bring a local name and web service online for a small lab site.

1. One client and one lab server. Use a local DNS entry web.example.test and a test web page. A second server is optional.
2. Verify the server by address first, then configure the local DNS record and client resolver.
3. Query the local name, open the test page by name and record what evidence comes from each service.

**Submit to pass:** Temporarily stop the test application or remove its test DNS record in the isolated lab. Compare symptoms and restore the change.

## 16. Network Security Fundamentals

**Setup:** Define and validate a minimal defensive management baseline.

1. One lab switch or router, one authorized administrator host and one separate test workstation. Use simulator-only accounts and test addresses.
2. Write a small access matrix listing which role may administer the device and which communication is needed.
3. Apply approved separation and SSH-only management where the simulator supports it. If it does not, document the control and validate the separation and exposed services that are supported.

**Submit to pass:** Use routine authorized connections to check permitted and prohibited access. Save sanitized proof and describe the rollback or recovery plan.

## 17. Build a Small Network

**Setup:** Deliver a two-room training network with a central service and document a handover.

1. One router, two access switches and two clients, plus a server on either LAN. Use 192.0.2.0/24 and 198.51.100.0/24.
2. Produce an address and port plan before connecting devices. Configure interfaces, client gateways and one local service.
3. Run an acceptance checklist for local gateway, cross-LAN reachability and the chosen service from both locations.

**Submit to pass:** Induce one simple reversible lab misconfiguration, diagnose using observations and repeat all relevant acceptance checks after correction.

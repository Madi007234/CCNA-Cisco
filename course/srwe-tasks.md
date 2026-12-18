# SRWE Practical Task Book

These are original lab assignments for Switching, Routing, and Wireless Essentials. Follow the matching explanations in the [SRWE guide](../docs/srwe-bridge.md). Use an isolated Packet Tracer file or approved training equipment. Each task stands on its own. Save a separate starting state and working state, and do not submit credentials. No task requires access to another person's device, a live network, or an official assessment platform.

## Submission and scoring

For each task, submit the topology or input worksheet, your relevant configuration or recorded observations, and a verification log. For each test in the log, state the command or GUI action, expected result, actual result, and conclusion. Use short command excerpts, not full screenshots where text output is clearer. Keep device names and interface labels consistent across submissions.

Each task is worth **10 points**. A pass is **7 or more points**, with the task's stated completion condition met. If a simulator omits a required feature, label it **not verified in this simulator**. Where a task explicitly offers a paper fallback, submit the requested evidence and mark which result is predicted. A prediction earns analysis credit, not credit for an observed runtime result.

## 01. Basic Device Configuration

**Scenario.** Prepare an isolated access switch for a classroom check-in station. The instructor should be able to reach the management address from a directly connected laptop and identify the switch and port from the saved configuration.

**Given.** Use one 2960 and one PC. Connect PC-M Fa0 to SW-M Fa0/1. Set PC-M to 192.168.99.10/24 and plan SW-M VLAN 99 management at 192.168.99.2/24. No router is present. Reserve 192.168.99.1 for a possible future gateway but do not invent a working gateway test.

**Build.** Assign the PC port to VLAN 99, label it with an interface description, configure the switch hostname and SVI, and save the working configuration. Disable one explicitly unused port of your choice. Keep the PC port active. Do not make any production credential or remote-access changes.

**Evidence and scoring.** Address and port plan (2), live hostname, SVI, and unused-port state (3), successful local ping and interface evidence (3), and proof startup configuration contains the intended settings (2). Completion requires a successful ping to the SVI and saved configuration evidence.

## 02. Switching Concepts

**Scenario.** A PC was moved during room maintenance. Show how the switch learns its MAC on the new port and why a switch learns from the source rather than the destination of a frame.

**Given.** Connect PC-A, PC-B, and PC-C to SW1 Fa0/1, Fa0/2, and Fa0/3 in the same access VLAN. All use 192.168.32.0/24 with addresses .11, .12, and .13. Fa0/4 is available for the move.

**Build.** Record the port and MAC table before the exchange. From PC-A, ping PC-B. Inspect ARP and ICMP in Simulation if available. Move PC-B to Fa0/4, wait for the port to forward, and generate traffic from PC-B. Do not clear a live switch's MAC table to create your baseline. A fresh simulator topology is enough.

**Evidence and scoring.** Correct diagram and addresses (2), two trustworthy MAC table excerpts showing the same PC-B MAC on different ports (4), identification of broadcast ARP and known-unicast data when visible (2), and source-learning explanation (2). Completion requires correctly locating PC-B after the move.

## 03. VLANs

**Scenario.** Two small teams share switches, but their Layer 2 traffic must remain separate. Document their trunk and prove that a tagged VLAN crosses it without accidentally merging the teams.

**Given.** SW1 Gi0/1 connects to SW2 Gi0/1. Each switch uses Fa0/1 for VLAN 10 and Fa0/2 for VLAN 20. VLAN 10 PCs use 192.168.10.11/24 and .12/24. VLAN 20 PCs use 192.168.20.21/24 and .22/24. No router or gateway is used.

**Build.** Create VLANs locally and use explicit access and trunk modes. Set the same unused native VLAN 999 at both trunk ends, and carry only VLANs 10 and 20 as data VLANs. Use static modes even where the switch supports Dynamic Trunking Protocol (DTP). Compare the observed VTP mode on both switches with your design. Do not join an existing VTP domain.

**Evidence and scoring.** Correct port roles and matching native VLAN (3), active and forwarding VLANs shown on both trunks (3), successful same-VLAN pings and failed cross-VLAN ping (3), and one clear note distinguishing DTP from VTP (1). Completion requires both teams to pass their own same-VLAN test.

## 04. Inter-VLAN Routing

**Scenario.** Compare two ways of connecting separate student and lab-server VLANs. The end addresses must be the same in both designs so the comparison isolates the gateway design.

**Given.** PC10 is 192.168.10.11/24, PC20 is 192.168.20.21/24, and each uses .1 in its own subnet as its gateway. In build A, attach both PCs to SW-A access ports and use SW-A Gi0/1 to R1 Gi0/0 as a trunk. In build B, attach the PCs to SW-B and connect SW-B Gi0/1 to MLS-B Gi0/1. MLS-B must support IP routing.

**Build.** In separate files, configure router-on-a-stick for build A and VLAN SVIs for build B. Do not duplicate the two gateway IPs on a single connected topology. Both data VLANs are tagged on each teaching trunk. Explain where the routing decision happens and why the destination IP does not become the gateway IP.

**Evidence and scoring.** Two labeled designs and correct addressing (2), working per-VLAN gateways and connected routes in both methods (4), local and opposite-VLAN ping evidence for both builds (3), and one packet path comparison (1). Completion requires inter-VLAN reachability in both builds.

## 05. STP Concepts

**Scenario.** A triangle of switches needs a backup Layer 2 path without a forwarding loop. Identify which path stays idle and how the topology recovers after a link failure.

**Given.** Link SW1 Gi0/1 to SW2 Gi0/1, SW1 Gi0/2 to SW3 Gi0/1, and SW2 Gi0/2 to SW3 Gi0/2. Carry VLAN 10 on the inter-switch links. Attach a PC to SW2 Fa0/1 at 192.168.51.11/24 and another to SW3 Fa0/1 at .12/24.

**Build.** Set and verify SW1 as the intended VLAN 10 root. Record the role of every inter-switch port as reported by its local switch. Choose one forwarding link whose removal leaves a viable network. Disconnect it, allow convergence, and repeat your ping. Restore the link. Keep PortFast on endpoint-facing interfaces only if you use it at all.

**Evidence and scoring.** Accurate root and port role map (3), initial ping and redundant non-forwarding role (2), revised role map and restored reachability after the single disconnection (3), and explanation of why all triangle links should not forward simultaneously (2). Completion requires evidence of an alternate path after a single failure.

## 06. EtherChannel

**Scenario.** Combine two switch links so one cable can fail without disconnecting the two teaching PCs. A successful bundle is not a claim that one conversation uses both member links at once.

**Given.** Link SW1 Fa0/23 to SW2 Fa0/23 and Fa0/24 to its peer. Connect one VLAN 10 PC to Fa0/1 on each switch. Use 192.168.61.11/24 and 192.168.61.12/24. Carry VLANs 10 and 20 across the logical trunk, but run the availability check from VLAN 10.

**Build.** Use LACP with compatible active and passive roles, or active on both sides. Verify both members and the logical trunk before disconnecting either cable. Test with Fa0/24 disconnected, then restore it and verify both members rejoin. On paper, state a working PAgP pairing and why two passive modes or mixed LACP/PAgP cannot negotiate together. No PAgP emulation is required.

**Evidence and scoring.** Correct physical map and matching member configuration (3), logical trunk and both bundled links proven (3), single-link recovery and restore evidence (3), and negotiation comparison (1). Completion requires a successful ping after one bundled member is removed.

## 07. DHCPv4

**Scenario.** One DHCP server is kept on a separate subnet. A classroom client must receive a lease from the correct address pool through a router relay, not from a local router pool.

**Given.** R1 G0/0 is 172.16.30.1/24 for the client LAN. R1 G0/1 is 172.16.40.1/24 for the server LAN. Server-S is 172.16.40.10/24 with gateway 172.16.40.1. Reserve 172.16.30.50 through .69 for dynamic leases. The client starts with no static address.

**Build.** Put the 172.16.30.0/24 scope on Server-S with gateway 172.16.30.1. Configure relay on the client-facing R1 interface. Do not create a second local DHCP scope on R1. Test with a fresh client or supported lease renewal. If Simulation shows the relay field, capture it, otherwise identify the client-side broadcast and the addressed relay destination separately.

**Evidence and scoring.** Correct scope and server return path (3), correct relay location and target (3), valid client lease details and successful gateway ping (3), and relay explanation (1). Completion requires a client lease within the specified range and correct gateway.

## 08. SLAAC and DHCPv6 Concepts

**Scenario.** A dual-stack workstation should learn an IPv6 address without manual assignment. Compare what the router advertises with what a supplementary DHCPv6 service might provide.

**Given.** Router1 G0/0 attaches to an access switch and PC6 in one VLAN. Use 2001:db8:30::/64, with router address 2001:db8:30::1/64 and link-local fe80::1. The PC uses IPv6 automatic configuration. Use an isolated link only.

**Build.** Enable IPv6 routing and router advertisements for the client network. Verify the client's global prefix and default router separately. If the model supports stateless DHCPv6, add a lab DNS option and compare configuration before and after it. If it does not, provide a short diagram of SLAAC plus stateless DHCPv6 and identify which field remains unverified. Do not require an exact PC interface identifier.

**Evidence and scoring.** Correct prefix and router interface (2), observed global address and default gateway or RA evidence (3), successful local IPv6 ping (2), and accurate description of SLAAC, stateless DHCPv6, and the source of the default route (3). Completion requires observed SLAAC in the correct prefix.

## 09. FHRP Concepts

**Scenario.** Keep the users' default gateway address stable while one of two gateway routers goes offline. Distinguish a gateway failover from an upstream path failover.

**Given.** R1 and R2 share a switch with PC-A. Use R1 10.10.10.2/24, R2 10.10.10.3/24, and PC-A 10.10.10.20/24. The virtual gateway is 10.10.10.1. Use group 10 and the same supported HSRP version on both routers. Preferred priorities are 110 for R1 and 100 for R2.

**Build.** Configure HSRP, set the PC gateway to the virtual address, and verify the initial active and standby roles. In the isolated lab, shut only the active router's client-facing interface. Check the standby transition and the unchanged PC gateway. Restore the link and explain how your preempt choice affects the final role. Do not claim upstream redundancy unless you configure and verify a remote destination with both return paths.

**Evidence and scoring.** Matching peer settings and virtual gateway (3), before and after HSRP states (3), working virtual gateway after failover (3), and a note about upstream limitations (1). Completion requires working gateway continuity or, on an unsupported simulator, a clearly marked paper demonstration with no runtime credit.

## 10. LAN Security Concepts

**Scenario.** A room has a management station, a student PC, and a DHCP uplink. Decide what each connection should be allowed to do before configuring controls. No access control lists are required.

**Given.** SW1 Fa0/1 is for an admin PC on VLAN 99. Fa0/2 is for a student PC on VLAN 10. Gi0/1 leads to authorized DHCP infrastructure for VLAN 10. Fa0/3 is unused. No inter-VLAN routing is configured. For a local test, use admin 192.168.99.10/24, management SVI 192.168.99.2/24, and student 192.168.10.11/24 or a valid classroom lease.

**Build.** Draw a trust and purpose table for all four ports. Put management and student endpoints in different VLANs, disable the unused port, and define which control would protect each role. Verify the student's VLAN assignment and the admin's ability to reach the management SVI. Use `show vlan brief` as direct evidence of segmentation. Do not treat a failed ping as proof of a firewall.

**Evidence and scoring.** Accurate port-role and trust table (3), observed VLAN and shutdown state (3), admin verification with defensible interpretation of student isolation (2), and clear distinction among port security, snooping, DAI, and STP edge protection (2). Completion requires a correct trust map and actual local admin verification.

## 11. Switch Security Configuration

**Scenario.** Introduce protections one at a time without breaking legitimate clients. Verification uses approved clients and show commands, not spoofed packets or a live network.

**Given.** In an isolated VLAN 10, SW1 Fa0/1 connects to one DHCP client and Gi0/1 receives DHCP traffic from the approved infrastructure. Use a gateway at 192.168.10.1/24 and a server scope in the same /24. Include a known-good lease before any protection is enabled.

**Build.** Apply single-client port security on the access port. Where supported, enable DHCP snooping for VLAN 10 and trust only the documented server-facing ingress. Renew the legitimate lease and confirm the binding. Consider Dynamic ARP Inspection (DAI) after that. Record any static endpoint validation requirement before deploying DAI. Do not simulate abuse to force a violation. If a platform omits a control, supply the expected show evidence as an explicitly unverified worksheet.

**Evidence and scoring.** Baseline and staged change log (2), appropriate edge and DHCP trust configuration (3), observed binding and still-working client where supported (3), and a rollback plan plus DAI prerequisite analysis (2). Completion requires no regression for the permitted client and confirmed evidence for at least one enabled protection.

## 12. WLAN Concepts

**Scenario.** Plan wireless service for two groups without assuming that a different SSID name creates isolation. Compare an autonomous AP with a controller-managed deployment.

**Given.** Staff uses VLAN 10 at 10.10.10.0/24. Guest uses VLAN 20 at 10.10.20.0/24. Devices use management VLAN 99 at 10.10.99.0/24. Equipment options are two autonomous training APs or a compatible WLC and lightweight AP. No external internet service or third-party WLAN is used.

**Build.** Draw the wireless client, AP, VLAN, gateway, and test service paths. Make one diagram for autonomous forwarding and a second for centrally switched and locally switched controller-based alternatives. Label the CAPWAP control relationship in the controller design. Choose a supported security mode for the exercise and explain how authentication differs from VLAN and IP assignment. Show what changes if the client associates successfully but appears in the wrong subnet.

**Evidence and scoring.** Accurate device-role comparison (3), labeled wireless and wired paths (3), appropriate security and management separation rationale (2), and diagnostic plan (2). Completion requires explicitly distinguishing association from correct addressing and service access.

## 13. WLAN Configuration

**Scenario.** Configure the Staff and Guest WLANs from the previous design in a model you can actually test. Show which evidence comes from the wireless GUI and which comes from the wired switches.

**Given.** Use Staff VLAN 10 at 10.10.10.0/24 and Guest VLAN 20 at 10.10.20.0/24. Add one approved local test service to each VLAN. Keep the two VLANs unrouted in this exercise so no ACL is required. Use two supported autonomous APs or a supported Packet Tracer WLC and AP combination, and record the exact model.

**Build.** Map each SSID to its VLAN or use a separate AP on a correctly configured access port for each. Configure a security mode your simulator and client support, without publishing keys. Give clients the correct addresses and test each against its same-VLAN service. If your model uses a trunk for the selected deployment, verify the required VLANs on that actual link. Do not claim WPA3 or Catalyst 9800 GUI support based on a simplified simulator.

**Evidence and scoring.** Working SSID mapping and correct AP/controller choice (3), GUI association and client address evidence (3), wired port mode or trunk evidence (2), and positive tests for both local services plus an honest boundary check (2). Completion requires a working client and correct address in each SSID's intended subnet.

## 14. Routing Concepts

**Scenario.** Act as the operator tracing traffic through a network. Decide which route applies before relying on a ping, then compare the decision with evidence.

**Given.** A route table contains these usable destinations: 192.0.2.0/24 via Router-B, 192.0.2.64/26 via Router-C, and 0.0.0.0/0 via Router-D. Test destinations are 192.0.2.65, 192.0.2.130, and 198.51.100.25. Use only these documentation ranges for the worksheet. The routes describe selection at one router, not a guaranteed end-to-end test.

**Build.** For every destination, write all matching prefixes and the longest match. Draw the original IP packet at the source and the Ethernet frame at the first hop. Indicate which addresses remain and which are rewritten at a routed boundary. If using a simulator, assign your three next hops and collect route output or a supported traceroute, but do not claim a reachable endpoint that is not present. Explain why administrative distance does not choose between installed prefixes of different lengths during forwarding.

**Evidence and scoring.** Correct matching cover for all destinations (4), correct next hops (2), accurate packet and frame description (2), and evidence or clearly labeled paper reasoning (2). Completion requires correct selection for all three destinations.

## 15. IP Static Routing

**Scenario.** Protect access to a remote server network with primary and floating backup routes in both IP families. The goal is a repeatable backup test, not a live WAN deployment.

**Given.** R1 primary uplink faces R2 on 10.1.12.0/30 and 2001:db8:12::/64. The backup faces R3 on 10.1.13.0/30 and 2001:db8:13::/64. R1 uses .1 and ::1 on both links, and each peer uses .2 and ::2. R2 and R3 reach R4 through separate links you must address. R4 serves 192.0.2.0/24 and 2001:db8:40::/64, with its server at 192.0.2.20 and 2001:db8:40::20. Pick one distinct client subnet per IP family behind R1.

**Build.** Configure R1 primary static routes through R2 and higher-distance routes through R3. Configure the onward and return paths, including the return backup where needed. Verify expected primary next hops before disconnecting only R1's primary lab link. Restore it after the backup check. Explain why an untracked static route may remain when a farther hop fails but the local next hop still appears usable.

**Evidence and scoring.** Complete dual-stack address and next-hop map (2), correct primary and floating routes plus return paths (4), before, during, and after route and reachability evidence (3), and limitation explanation (1). Completion requires both IP families to reach the server before and during the simulated local link failure.

## 16. Troubleshoot Static and Default Routes

**Scenario.** Treat a failed server ping as a ticket, not a request to guess. Record whether the first failed observation is on the forward path or the return path.

**Given.** Use a copy of the working Module 15 topology and retain its address table. The trainer condition is that the preferred R1 uplink goes down, R1 installs its backup, and a required return route on the alternate path is missing. One person can prepare the fault by changing only the alternate return configuration in a copied file. Use 192.0.2.20 and 2001:db8:40::20 as your known server targets. To check default route reasoning, separately evaluate an address outside the explicit server prefix using the R1 route table.

**Build.** Make a time-ordered log from client to server and back. Check the client's gateway, R1's forwarding information, intermediate next hops, and the return route toward the client. Make the smallest corrective change, then test with the backup still selected. Finally restore the primary path and confirm that local reachability and preferred forwarding are unchanged. For the default route check, state if no matching route or default is configured rather than assuming one exists.

**Evidence and scoring.** Time-ordered evidence and correct fault location (4), minimal repair with a restored return path (3), verified backup and primary recovery (2), and correct default route reasoning (1). Completion requires recovery under the backup without concealing the fault by reconnecting the primary early.

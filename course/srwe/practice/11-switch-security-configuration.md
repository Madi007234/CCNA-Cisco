# SRWE 11. Switch Security Configuration

**Scenario.** Introduce protections one at a time without breaking legitimate clients. Verification uses approved clients and show commands, not spoofed packets or a live network.

**Given.** In an isolated VLAN 10, SW1 Fa0/1 connects to one DHCP client and Gi0/1 receives DHCP traffic from the approved infrastructure. Use a gateway at 192.168.10.1/24 and a server scope in the same /24. Include a known-good lease before any protection is enabled.

**Build.** Apply single-client port security on the access port. Where supported, enable DHCP snooping for VLAN 10 and trust only the documented server-facing ingress. Renew the legitimate lease and confirm the binding. Consider Dynamic ARP Inspection (DAI) after that. Record any static endpoint validation requirement before deploying DAI. Do not simulate abuse to force a violation. If a platform omits a control, supply the expected show evidence as an explicitly unverified worksheet.

**Evidence and scoring.** Baseline and staged change log (2), appropriate edge and DHCP trust configuration (3), observed binding and still-working client where supported (3), and a rollback plan plus DAI prerequisite analysis (2). Completion requires no regression for the permitted client and confirmed evidence for at least one enabled protection.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

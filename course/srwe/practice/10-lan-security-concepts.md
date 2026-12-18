# SRWE 10. LAN Security Concepts

**Scenario.** A room has a management station, a student PC, and a DHCP uplink. Decide what each connection should be allowed to do before configuring controls. No access control lists are required.

**Given.** SW1 Fa0/1 is for an admin PC on VLAN 99. Fa0/2 is for a student PC on VLAN 10. Gi0/1 leads to authorized DHCP infrastructure for VLAN 10. Fa0/3 is unused. No inter-VLAN routing is configured. For a local test, use admin 192.168.99.10/24, management SVI 192.168.99.2/24, and student 192.168.10.11/24 or a valid classroom lease.

**Build.** Draw a trust and purpose table for all four ports. Put management and student endpoints in different VLANs, disable the unused port, and define which control would protect each role. Verify the student's VLAN assignment and the admin's ability to reach the management SVI. Use `show vlan brief` as direct evidence of segmentation. Do not treat a failed ping as proof of a firewall.

**Evidence and scoring.** Accurate port-role and trust table (3), observed VLAN and shutdown state (3), admin verification with defensible interpretation of student isolation (2), and clear distinction among port security, snooping, DAI, and STP edge protection (2). Completion requires a correct trust map and actual local admin verification.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

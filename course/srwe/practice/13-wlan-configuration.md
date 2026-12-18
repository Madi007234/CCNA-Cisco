# SRWE 13. WLAN Configuration

**Scenario.** Configure the Staff and Guest WLANs from the previous design in a model you can actually test. Show which evidence comes from the wireless GUI and which comes from the wired switches.

**Given.** Use Staff VLAN 10 at 10.10.10.0/24 and Guest VLAN 20 at 10.10.20.0/24. Add one approved local test service to each VLAN. Keep the two VLANs unrouted in this exercise so no ACL is required. Use two supported autonomous APs or a supported Packet Tracer WLC and AP combination, and record the exact model.

**Build.** Map each SSID to its VLAN or use a separate AP on a correctly configured access port for each. Configure a security mode your simulator and client support, without publishing keys. Give clients the correct addresses and test each against its same-VLAN service. If your model uses a trunk for the selected deployment, verify the required VLANs on that actual link. Do not claim WPA3 or Catalyst 9800 GUI support based on a simplified simulator.

**Evidence and scoring.** Working SSID mapping and correct AP/controller choice (3), GUI association and client address evidence (3), wired port mode or trunk evidence (2), and positive tests for both local services plus an honest boundary check (2). Completion requires a working client and correct address in each SSID's intended subnet.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

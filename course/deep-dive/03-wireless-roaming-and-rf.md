# Wireless roaming, RF and controller forwarding

A client can see an SSID and still fail to associate, obtain an address, or reach a service. Diagnose those stages separately. This guide uses a fictional office and does not require access to a live network.

```mermaid
flowchart LR
  A["Client scans"] --> B["Client selects AP"]
  B --> C["Client authenticates and associates"]
  C --> D["AP or controller forwards frames"]
  D --> E["Client resumes service"]
```

## From signal to usable Wi-Fi

An SSID names a wireless network. A BSSID identifies a specific basic service set, commonly one AP radio's instance of that network. Two APs can offer the same SSID while using different BSSIDs and channels. Authentication, association and security negotiation determine whether the client can exchange user traffic. With enterprise security, verify the relevant 802.1X and RADIUS stages separately from DHCP. A new association does not necessarily require a new IP address. The result depends on how the network maps or preserves the client's segment during the move.

With ordinary roaming, the client decides when to leave its current AP. 802.11k can provide information about candidate APs. 802.11v can recommend a transition, but a client need not follow it. 802.11r can shorten the security transition when the client and network support the relevant mode. None of these fixes a coverage hole or guarantees seamless voice. Compare before-and-after BSSID, authentication events and application continuity.

## RF planning and evidence

- **Signal and noise:** RSSI represents received signal strength. SNR is the separation between signal and noise. For values of -65 dBm and -92 dBm, SNR is 27 dB. RSSI alone does not reveal noise or airtime contention.
- **Co-channel contention:** APs or clients on the same channel may share airtime when they can hear each other. Neighboring networks on overlapping channels can create interference. A Wi-Fi spectrum survey and retry or channel utilization measurements help distinguish them.
- **Width and reuse:** A wider channel can support higher peak rates, but consumes more spectrum and can reduce reuse. On many 2.4 GHz deployments, 20 MHz channels 1, 6 and 11 are a common non-overlapping plan where permitted. Follow the jurisdiction and deployment context, not a universal channel list. On 5 GHz, DFS channels can require an AP to vacate a channel when radar is detected. Supported bands and channels depend on AP, client and region.
- **Power and cell size:** Excess power can make clients hear an AP farther away than the AP can reliably hear them. Do not infer bidirectional quality from AP signal strength measured at the client alone.

## Where the frame goes

In a centrally switched WLAN, client traffic can be tunneled from the AP to the controller and enter the wired network from there. In a locally switched FlexConnect WLAN, client traffic can enter the wired network at the branch AP through the mapped VLAN, while controller-based management may still exist. Local switching is not the same as local authentication. Controller and WAN reachability behavior depends on authentication design and AP mode. Compare the expected VLAN and gateway in the actual switching mode before treating a forwarding problem as an RF issue.

## Worked exercise

A walking client sees AP West at -72 dBm with noise at -85 dBm, and AP East at -66 dBm with noise at -94 dBm. West has 13 dB SNR, East has 28 dB. East looks better at that moment, but the client makes the roaming decision. West and East use channel 36 at 20 MHz. Stronger signal alone does not demonstrate lower airtime contention.

1. Start a log with client BSSID, channel, RSSI, noise and timestamp. Record the IP, gateway and reachability of a lab application.
2. Move toward East on an authorized lab network. Check whether the BSSID changes and whether the application briefly stalls. Compare timestamps with controller association events.
3. After a verified roam, if the client keeps strong RF but loses its gateway, investigate client VLAN mapping and the forwarding path first. If it never changes BSSID, check client behavior, RF and support for roaming assistance.
4. If the simulator cannot reproduce an RF walk or capture roaming exchanges, grade the interpretation of this synthetic record, not simulated timing.

References: [Cisco Catalyst 9800 802.11r configuration](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-14/config-guide/b_wl_17_14_cg/m_dot11r.html) and [Cisco CCNA exam topics](https://learningnetwork.cisco.com/s/ccna-exam-topics).

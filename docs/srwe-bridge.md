# SRWE: from switching to Wi-Fi and backup routing

[View a real device photo: Cisco Aironet wireless access point](hardware-gallery.md)

The Aironet 1131AG is an example of an access point, not a recommendation for a current deployment. [Photo credits and license](hardware-gallery.md).

### How a wireless client reaches a wired network

```mermaid
flowchart LR
    Client["Wireless client"] --> Radio["AP radio and SSID"]
    Radio --> Policy["Authentication policy"]
    Policy --> VLAN["Assigned VLAN"]
    VLAN --> Gateway["IP addressing and gateway"]
    Gateway --> Service["Permitted network service"]
```

The AP handles the radio link and maps client traffic to the intended wired segment. In a controller-based design, the controller provides centralized policy, but forwarding depends on the deployment mode. After association and authentication, verify the address and gateway and then test an allowed service. A successful association alone does not prove that the client joined the right VLAN.



This guide connects Packet Tracer practice to CCNA topics: segmentation, wireless access, addressing, and route selection. Use it with [Cisco's official CCNA 200-301 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf).

## 1. WLAN: place clients on the intended network

An **SSID** is the network name a client selects. An **AP** provides the radio connection. Configure an autonomous AP individually. In a controller-based architecture, a **WLC** manages AP and WLAN settings centrally, while the AP still provides radio access. Depending on the deployment, client traffic may pass through the controller or be switched locally at the AP. The presence of a WLC alone does not tell you which path it takes.

Put `Staff` and `Guest` in different VLANs. Access depends on the SSID-to-VLAN mapping, client addressing, and the rules between networks. Naming a network `Guest` does not isolate it. A guest network normally allows essential services and internet access while restricting internal resources, including device management. An enterprise WLAN can use 802.1X with RADIUS and individual credentials.

| Setting | What to remember |
|---|---|
| WPA2-Personal | Uses a shared pre-shared key (PSK). Convenient in a small lab, but removing one client's access requires additional controls. |
| WPA3-Personal | Uses SAE rather than the traditional WPA2-Personal PSK exchange. Both the AP and client must support it. |
| WPA2/WPA3-Enterprise | Generally uses 802.1X, EAP, and RADIUS. Users or devices authenticate individually. |
| Guest SSID | Assign a dedicated VLAN and test isolation. A captive portal and a Wi-Fi password serve different purposes. |

## 2. Native VLAN, DTP, and device management

- On a typical 802.1Q trunk, native VLAN frames are untagged unless native VLAN tagging is explicitly enabled. Match the settings on both ends.
- Set access mode and the correct VLAN explicitly on access ports. On trunk ports, configure trunk mode, the allowed VLANs, and a matching native VLAN.
- DTP negotiates trunking on some Cisco switches. Do not rely on it when connecting a router, AP, or non-Cisco device. Where supported, `switchport nonegotiate` disables DTP transmission on a static trunk. It does not replace manual port-mode configuration.
- Use a separate management VLAN, such as VLAN 99. Do not reuse it for guest traffic or as the native VLAN. Restrict SSH management to the trusted side. Verify that the SVI has the correct IP address, that the VLAN exists, and that an active port or trunk carries it.

## 3. DHCPv4, DHCPv6, and SLAAC

- DHCPv4 issues an address and subnet mask, usually with a default gateway and DNS settings. If the server is in another subnet, a relay on the client-facing interface forwards DHCP requests. A supported IPv4 IOS interface commonly uses `ip helper-address`.
- SLAAC lets an IPv6 client create an address from a prefix advertised by a router in a Router Advertisement (RA). Use /64 on a typical LAN. IPv6 clients learn the default gateway from RAs, not from DHCPv6.
- Stateless DHCPv6 can provide additional settings such as DNS alongside SLAAC. Stateful DHCPv6 can assign an address. Client behavior depends on RA flags and operating system settings. Keep RAs available if the client needs a default gateway, even with stateful DHCPv6.
- Check the address, prefix length, gateway, and DNS separately. A successful ping by IP does not verify name resolution.

## 4. Static routes and high availability

A static route specifies a destination network and a next hop or exit interface. A default route is used when no more specific route matches. Use `0.0.0.0/0` for IPv4 and `::/0` for IPv6. A single-host route uses /32 in IPv4 or /128 in IPv6.

Forwarding chooses the longest matching prefix. Administrative distance helps choose between route sources for the same prefix. A **floating static route** has a higher administrative distance than the primary route for that prefix. If the primary route disappears, the backup can enter the table if its next hop is reachable. Without tracking, a static route may not detect a downstream fault while the local interface and path to its next hop are still up.

**High availability (HA)** covers more than one failure. A backup route protects a path. A first-hop redundancy protocol such as HSRP protects the client gateway by providing a shared virtual IP. Duplicate trunk links do not replace STP or a correctly configured EtherChannel. Test backup forwarding, virtual gateway availability, and recovery after the primary device returns separately.

## 5. Packet Tracer practice

The labs are independent. Save both your command output and the expected result. If your device model lacks WPA3, RADIUS, DHCPv6, or HSRP support, mark that item **not verified in the simulator**. A ping is not a complete access-policy test, and an expected result is not a measurement.

### Lab 1. Staff and guest Wi-Fi

**Topology:** two wireless clients, an AP with a WLC or two separately configured APs, one switch, a router, and a server.

1. Create Staff VLAN 10 (`10.10.10.0/24`), Guest VLAN 20 (`10.10.20.0/24`), and Management VLAN 99 (`10.10.99.0/24`).
2. Map each SSID to its VLAN and configure addressing. Where the AP model and mode require a trunk, configure it statically. Use unused VLAN 999 as the native VLAN on both ends.
3. Select a supported security mode, such as WPA2-Personal with separate lab passwords. Compare it with 802.1X on your diagram. WPA2-Personal is not equivalent to Enterprise.
4. Allow the guest to reach a separate test resource. Block guest access to the internal Staff server and the Management VLAN.

**Verify:** Staff gets a `10.10.10.x` address and Guest gets a `10.10.20.x` address. Staff can open the assigned internal resource. Guest can open the allowed resource but not the internal one. On the switch, check `show vlan brief` and `show interfaces trunk`. If a test fails, check the SSID mapping, VLAN, and gateway before inspecting the access rules.

### Lab 2. Two IP stacks on one client segment

**Topology:** one router, one switch, one client, and a DHCPv4 server in a different subnet.

1. Use `172.16.30.0/24` and `2001:db8:30::/64` for the client network. Configure routing to the server network and DHCPv4 relay on the client-facing interface.
2. Enable IPv6 routing and RAs on the client side. Let the client obtain a global IPv6 address using SLAAC.
3. If your device model supports DHCPv6, compare SLAAC alone with SLAAC plus stateless DHCPv6 for DNS. Otherwise, demonstrate SLAAC and annotate which settings DHCPv6 would add.

**Verify:** The client has a lease from the expected IPv4 pool, a global IPv6 address within the /64, and a default gateway for each stack. Check `ipconfig /all` on the PC, plus `show ip interface brief` and `show ipv6 interface` on the router. Test IPv4 and IPv6 reachability and DNS, if configured. In Simulation Mode, compare DHCPv4 exchanges with IPv6 RS and RA messages if your version shows them.

### Lab 3. Backup paths for IPv4 and IPv6

**Topology:** R1 connects to R2 and R3. Both routes lead to R4, with a server LAN behind R4. The client behind R1 uses dual stack.

1. Use `192.0.2.0/24` and `2001:db8:40::/64` behind R4. On R1, add primary static routes to both networks via R2. Add backup routes for the same prefixes through R3 with administrative distance 20. For IPv6, use a reachable global next hop, or specify the exit interface when using a link-local next hop.
2. Configure return routes to the client through R2 and R3. Do not change the client settings during failover.
3. Save the route table and traceroute before the change. Shut down R1's interface toward R2 and repeat both checks. Re-enable the interface and confirm the primary path returns.

**Verify:** `show ip route static` and `show ipv6 route static` show the active next hop move from R2 to R3 and then back to R2. The client reaches the server over both stacks after failover. If not, check the return path. If your device supports HSRP, use `show standby brief` in a separate gateway-redundancy check. This lab demonstrates path redundancy, not gateway redundancy.

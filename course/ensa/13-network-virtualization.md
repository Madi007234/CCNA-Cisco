# 13 Network Virtualization

**Outcome:** distinguish virtual compute, logical routing, and overlay networking.

### Layers and roles

A hypervisor provides virtual machines with CPU, memory, and network interfaces. Containers usually share the host kernel while isolating processes and resources. A virtual switch connects virtual NICs to other local interfaces and uplinks. A VRF provides a separate routing table on a device. An overlay builds a logical network on top of an underlay transport. VLAN and VRF solve different problems: VLAN separates Layer 2 domains, while VRF separates Layer 3 tables.

### Worked example

Two lab groups use 10.20.30.0/24. A shared routing table cannot treat the same prefix as independently belonging to two groups without more context. Two VRFs maintain separate tables and can map the same prefix to different next hops. Traffic does not automatically route between VRFs. Any exchange requires an explicit routing policy and still needs access controls and auditability.

The underlay forwards outer packets between encapsulation points. The overlay provides the logical networks. Encapsulation adds headers, so the underlay MTU matters.

### Verify

On an IOS XE image that supports VRFs, compare `show vrf` and `show ip route vrf STUDY-A`. Some images use `show ip vrf`. These checks require a prepared lab VRF and may not be available in Packet Tracer. If so, draw two tables and look up the destination by hand.

### How it works

```mermaid
flowchart LR
    A["Identify the virtual network"]
    B["Choose the routing context"]
    C["Look up destination"]
    D["Forward over transport"]
    E["Deliver in that context"]
    A --> B --> C --> D --> E
```

The same prefix, 10.20.30.0/24, can appear in both STUDY-A and STUDY-B. The incoming routing context selects the table before the destination lookup. A remote overlay endpoint then uses an independent underlay path when encapsulation is involved. A valid underlay route alone does not show that the overlay selected the right context.

**Verify the trace:** Compare `show ip route vrf STUDY-A` with the other lab VRF and record the expected next hop in each. Verify that the test does not assume traffic leaks between the tables.

### Controller-based networking and SD-Access

The data plane forwards packets, the control plane learns and selects paths, and the management plane exposes configuration and operational state. A controller can centralize policy without processing every user packet. A northbound API connects applications to controller services such as inventory. Southbound interfaces connect the controller to infrastructure using supported management protocols or APIs.

Software-Defined Networking (SDN) separates policy and control from local packet forwarding. In Cisco Software-Defined Access (SD-Access), the underlay provides IP reachability. The overlay carries virtual networks. LISP commonly serves the fabric control plane, VXLAN carries overlay traffic and TrustSec can express group-based access policy. Cisco Catalyst Center, previously Cisco DNA Center, manages fabric intent and visibility. Verify the underlying routes, overlay segment membership and application policy separately. A successful API request does not verify forwarding.

Reference: [Cisco validated SD-Access design](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/cisco-validated-solution-profiles/validated_profile_financial_vertical_sda_sdwan.html).

### Practice

Write down two route entries for the same prefix with different next hops. Identify the context needed before lookup and describe how you would check that route leaking is not configured.

**Self-check:** A healthy underlay confirms transport connectivity. It does not prove that the correct overlay segment is selected.

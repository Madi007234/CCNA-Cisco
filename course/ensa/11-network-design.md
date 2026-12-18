# 11 Network Design

**Outcome:** design a small campus with clear device roles, explicit failure domains, and acceptance criteria.

### Hierarchy and failure domains

Access connects endpoints. Distribution aggregates access and often enforces policy. Core provides high-speed transport between major blocks. In a small campus, distribution and core may share a collapsed-core layer. Duplicating devices without independent links and power can leave a single point of failure.

### Worked example

Two buildings serve 80 classroom devices, 30 staff devices, and isolated guest Wi-Fi. Give students and staff separate VLANs and use a dedicated guest segment with controlled egress. A /25 has 126 conventional host addresses and can cover 80 endpoints. A /27 has 30 conventional host addresses but one is needed for the gateway. Use /26 for 30 client addresses plus a gateway and leave room for growth.

| Requirement | Example acceptance criterion |
|---|---|
| Segmentation | Guests cannot reach the management network |
| Resilience | Isolating one link does not remove all paths for a building |
| Addressing | Subnets do not overlap and meet the capacity estimate |
| Operations | Ports are documented and configuration can be rolled back |

### Verify

Connect requirements to observable checks. `show vlan brief`, `show interfaces trunk`, `show spanning-tree`, and `show etherchannel summary` provide evidence at different parts of the design. Adding a redundant Layer 2 cable without loop prevention can make availability worse.

### How it works

```mermaid
flowchart LR
    A["Define requirements"]
    B["Separate user segments"]
    C["Size subnets and uplinks"]
    D["Plan failure domains"]
    E["Test acceptance criteria"]
    A --> B --> C --> D --> E
```

A classroom workstation enters an access VLAN while guest Wi-Fi uses its own segment. The distribution layer aggregates those VLANs and applies policy at a routed boundary where appropriate. A redundant uplink provides a second path only if its access, distribution, power, or cable dependencies do not leave the same single failure point.

**Verify the trace:** Check VLAN and trunk state with the appropriate show commands. On a prepared lab, verify the chosen service still works after one planned uplink failure and guest access remains isolated.

### Practice

Draw a two-uplink campus and label the switched and routed boundaries. For each resilience choice, name a planned failure and describe what should change while management is still reachable.

**Self-check:** Two cables do not guarantee independence. Look for shared ports, chassis, power, and physical cable routes.

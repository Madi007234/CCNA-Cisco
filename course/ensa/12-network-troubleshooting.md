# 12 Network Troubleshooting

**Outcome:** isolate a network fault using observations, correct one confirmed cause, and verify service afterward.

### Method

1. Define the symptom, affected scope, expected behavior, and recent changes.
2. Collect the baseline using read-only checks.
3. Form a testable hypothesis.
4. Make the smallest reversible change in the lab or an approved maintenance window.
5. Confirm that service is restored without unintended changes. Document the result.

### Worked example

A workstation gets an address but cannot reach a server on a remote network. Compare its prefix length and gateway to the plan. If the gateway responds, check the next hop, destination prefix, and return route. If the IP works but the name does not, investigate DNS separately. If ping works but the application does not, check the specific TCP port, ACL, and application status.

| Area | Checks |
|---|---|
| Layer 1 | `show interfaces` for link state and errors |
| Layer 2 | `show vlan brief` and `show interfaces trunk` for VLAN membership and trunk carriage |
| Layer 3 | `show ip interface brief` and `show ip route` for addressing and next hops |
| Access | `show ip access-lists` for entries and counters |

Use approved destinations and normal diagnostics. Avoid intensive polling or debugging on a production network for a classroom exercise.

### How it works

```mermaid
flowchart LR
    A["Describe the symptom"]
    B["Capture a baseline"]
    C["Pick one hypothesis"]
    D["Test and correct"]
    E["Verify and document"]
    A --> B --> C --> D --> E
```

A lab client reaches its gateway but not a remote IPv4 server. This makes an immediate local link failure less likely. Check the router's route to the server, then the server-side return path. If an approved test shows only one application port fails while the IP is reachable, move to the ACL and application listener instead of making broad routing changes.

**Verify the trace:** Write the evidence for or against each hypothesis. After a reversible fix, repeat the original service test and one unaffected baseline test.

### Practice

In the lab, ask a classmate to change one setting, such as a workstation mask or the VLAN list on one trunk. Without looking at their screen, log the observation, hypothesis, check, result, fix, and retest.

**Self-check:** If several VLANs on the same trunk work and just one fails, start with access-port membership and the allowed VLAN list rather than restarting the network.

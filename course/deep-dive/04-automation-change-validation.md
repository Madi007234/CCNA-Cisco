# Automation and change validation

Automation makes changes repeatable, including mistakes. Treat prediction, proposed changes, approval and verification as separate steps. This exercise uses synthetic data only and never applies a live configuration.

```mermaid
flowchart LR
  A["Capture baseline"] --> B["Review intended diff"]
  B --> C["Test in isolation"]
  C --> D{"Checks pass?"}
  D -->|Yes| E["Record results for review"]
  D -->|No| F["Revise or stop"]
```

## Build a testable proposal

1. Record the current inventory and state with timestamps. Keep configuration data, credentials and private network records out of unapproved tools.
2. Specify the expected outcome. For example, one existing access port changes from VLAN 10 to VLAN 20, all unrelated ports stay unchanged, and the client in the new VLAN can obtain a lease and reach its permitted gateway.
3. Compare intended and observed settings before writing. Validate types, target identity and interface scope. If any observation is missing or stale, report it as unknown rather than inventing a value.
4. Use read-only checks or a disposable authorized lab. Ansible check mode predicts changes for modules that support it. Unsupported modules may do nothing and report no useful preview. Diff output can disclose sensitive values, so restrict its use and sanitize any shared result. A preview cannot prove post-change reachability.
5. Define acceptance checks and reversal conditions in advance. An observed route, lease or permitted application request is stronger evidence than a tool returning success. A baseline and a safe restoration procedure must be available before a real change, which is outside the scope of this exercise.

## Predictive versus generative tools

Predictive models estimate a future or unknown metric from observations. A generative model can summarize measurements or propose checks in text. Neither is evidence that a network actually changed. Validate a prediction on later samples and compare it with a simple baseline before claiming it helps. Use time ordering when separating training and evaluation so that later observations cannot leak into earlier predictions.

Synthetic example: an interface recorded 36%, 45% and 54% utilization across the last three five-minute intervals. A simple linear extrapolation predicts 63% next, while a persistence baseline predicts 54%. The next observed value is 51%. The extrapolation is off by 12 percentage points and the persistence baseline by 3. This one interval favors persistence. It is not proof that persistence always wins. A batch job, missing sample or interface speed change can make either estimate misleading. Record the sampling window and how utilization was normalized.

A text model might suggest “the uplink needs more capacity.” Treat that as a hypothesis. Look for repeated saturation, queue drops and application effects. If the samples and counters do not support it, stop and collect more evidence instead of applying the suggestion.

## Worked verification exercise

| Check | Baseline | Expected test state | Acceptance condition |
| --- | --- | --- | --- |
| Access port Gi1/0/7 | VLAN 10 | VLAN 20 | Only the intended port moves |
| Uplink trunk | Allows VLANs 10 and 20 | Same list | Both VLANs remain allowed |
| Test client | Address from VLAN 10 | Valid lease from VLAN 20 | Address, mask and gateway fit the new subnet |
| Gateway from test client | Reachable in VLAN 10 | Reachable in VLAN 20 | Correct gateway responds and unrelated checks stay stable |

Suppose the synthetic post-change snapshot shows Gi1/0/7 in VLAN 20, the trunk list unchanged and the client still using a VLAN 10 address. The intended switch setting matches. The change does not pass acceptance because the client is still in the wrong subnet. Check whether the snapshot is current, whether the client renewed its lease and whether the VLAN 20 DHCP path works in the lab. If the checks stay inconclusive, record the change as not verified. Do not mark it successful merely because the configuration diff looked correct.

References: [Ansible check and diff modes](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html) and [Cisco CCNA exam topics](https://learningnetwork.cisco.com/s/ccna-exam-topics).

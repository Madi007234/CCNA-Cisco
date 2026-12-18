# 05. Automation, APIs and SDN

## How it works

```mermaid
flowchart LR
  A["Expected port state"] --> C["Compare snapshots"]
  B["Observed port state"] --> C
  C --> D["Report and exit code"]
  D --> E["Review findings"]
```

Keep the intended state separate from the observations. In the offline example, the intended VLAN comes from the design and the observed VLAN comes from the sample inventory. The script compares both fields for each expected port. It reports a different value, a missing record, or a match. It never changes device settings.

Begin with the mismatched sample. Confirm that only Fa0/11 needs review and the command exits with status 1. Change the observed value to match the design and confirm both ports pass with status 0. Remove that port's observation and verify that it reports missing data rather than assuming the port is down. These three outcomes distinguish a configuration discrepancy, a verified match and a gap in the available evidence.

On an authorized device, the optional Ansible play collects show output for review. Treat that output as an observation rather than permission to update the device. In an SDN design, the controller can distribute policy while the device forwards packets. Verify the forwarding result using device state and lab traffic rather than assuming a successful API response proves the network is working.

## Offline practice without credentials

Compare intended and observed port settings. The observed values below are sample data, not raw IOS output or an API response.

ports.json:

~~~json
{
  "expected": {"Fa0/10": {"vlan": 10, "up": true}, "Fa0/11": {"vlan": 20, "up": true}},
  "observed": {"Fa0/10": {"vlan": 10, "up": true}, "Fa0/11": {"vlan": 10, "up": true}}
}
~~~

check_ports.py:

~~~python
import json
from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("Usage: python check_ports.py ports.json")

data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
issues = 0
for port, expected in sorted(data["expected"].items()):
    actual = data["observed"].get(port)
    if actual is None:
        print(f"CHECK {port}: no record")
        issues += 1
    elif actual != expected:
        print(f"CHECK {port}: expected {expected}, observed {actual}")
        issues += 1
    else:
        print(f"OK {port}")
sys.exit(1 if issues else 0)
~~~

Run python check_ports.py ports.json from the directory containing both files. On macOS or Linux the command is often python3. To see the exit code, use $LASTEXITCODE in PowerShell or echo $? in a POSIX shell. Initially, Fa0/10 is OK and Fa0/11 is CHECK because it is in VLAN 10 instead of VLAN 20. The exit code is 1. Change the observed VLAN for Fa0/11 to 20 and rerun. Both ports should be OK and the exit code should be 0. Finally, remove observed Fa0/11 and make sure the script says no record. This script never applies a configuration.

## Connect the report to a lab

1. Record show interfaces status and match each row to its interface. If information was not recorded, leave the observation absent instead of turning it into false.
2. Create expected from your VLAN plan. Use JSON numbers for VLANs and true or false for port state.
3. Give a partner the snapshot and report. They should be able to reproduce your findings without connecting to a device.

Optionally, collect read-only state from an authorized device over SSH. Set up an Ansible inventory with group lab_ios, platform cisco.ios.ios and connection ansible.netcommon.network_cli. Use a secrets store or prompt for credentials. Never commit passwords.

~~~yaml
- name: Capture lab status
  hosts: lab_ios
  gather_facts: false
  tasks:
    - name: Read interface status
      cisco.ios.ios_command:
        commands:
          - show ip interface brief
      register: result
    - name: Display the captured result
      ansible.builtin.debug:
        var: result.stdout_lines
~~~

With cisco.ios and ansible.netcommon already installed, run ansible-playbook -i inventory.yml status.yml. This play reads device state only. The exact output and available commands vary by platform. Packet Tracer does not guarantee external SSH or API access to its simulated IOS. If Ansible cannot reach the device, submit the offline version with the snapshot and label it as such. See the [cisco.ios.ios_command documentation](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_command_module.html).

## Model SDN and APIs

An underlay provides IP connectivity between infrastructure nodes. An overlay builds logical segments on top. The data plane forwards packets. The control plane decides where to send them. A controller can centralize policy while switches and routers continue handling traffic. Northbound APIs connect applications to a controller. Southbound interfaces connect the controller to the infrastructure.

Compare these operations in a fictional lab API:

| Request | Purpose | What to verify |
| --- | --- | --- |
| GET /inventory | Read an inventory | Response code, authorization context and JSON shape |
| POST /jobs | Create a job | Input, response code and returned job ID |
| PATCH /ports/Fa0%2F10 | Change part of a model port record | Authorization, current state and a rollback path |

These endpoints are fictional. Do not try them on services you do not control. When preparing for v2.0, practice assessing AI recommendations as well. Use a sanitized snapshot, name the sources the tool should use and ask for a way to verify the recommendation. Do not give an unapproved service credentials or an internal configuration. Compare its suggested next hop with show ip route rather than trusting the generated output.

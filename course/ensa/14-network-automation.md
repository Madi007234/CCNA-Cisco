# 14 Network Automation

**Outcome:** read a structured interface snapshot, distinguish models from protocols, and describe safe verification without contacting a live network device.

### Terminology

YANG describes data structure. NETCONF and RESTCONF provide ways to access device data. JSON and XML are formats, not transport protocols. RESTCONF commonly uses HTTPS and YANG models. GET retrieves data. Creating or changing state uses other methods and requires appropriate permissions. Keep tokens and passwords out of reports, and do not turn off TLS verification just for convenience.

### Local example

Save the following as `interfaces.json`:

```json
{"interfaces":[{"name":"G0/0","admin":"up","oper":"up"},{"name":"G0/1","admin":"up","oper":"down"},{"name":"G0/2","admin":"down","oper":"down"}]}
```

Save `audit.py` in the same directory:

```python
import json
from pathlib import Path

path = Path(__file__).with_name("interfaces.json")
data = json.loads(path.read_text(encoding="utf-8"))
for item in data["interfaces"]:
    if item["admin"] == "up" and item["oper"] != "up":
        print(f"Check {item['name']}: {item['oper']}")
```

Run `python audit.py` or `py audit.py` on Windows. It should print exactly one line: `Check G0/1: down`. This fixture uses a teaching schema, not a claimed representation of every device API. Compare the rule with your interpretation of `show ip interface brief` on the lab device. The script reads a file and makes no device changes.

### How it works

```mermaid
flowchart LR
    A["Read JSON snapshot"]
    B["Check admin and oper fields"]
    C["Select mismatches"]
    D["Print the report"]
    E["Compare expected output"]
    A --> B --> C --> D --> E
```

The Python example reads one local snapshot. G0/0 is enabled and up, so it is skipped. G0/1 is enabled but down, so it is printed. G0/2 is disabled by configuration and intentionally omitted. The script reports an operational discrepancy without modifying a network device.

**Verify the trace:** Run the fixture and compare output to `Check G0/1: down`. Change G0/1 to `oper` value `up` and confirm there is no output. Restore the original fixture afterward.

### Data formats and configuration tools

JSON uses braces for objects with string keys, square brackets for ordered arrays, and values such as strings, numbers, booleans, and null. XML uses elements, attributes and text. YAML often uses indentation and supports lists and mappings. Check the meaning and type of each value, not only valid syntax. JSON true is not the string "true". Do not commit secrets in any format.

Here is one interface with the same name and enabled flag in three formats:

```text
JSON  {"interfaces":[{"name":"GigabitEthernet0/1","enabled":true}]}
XML   <interfaces><interface><name>GigabitEthernet0/1</name><enabled>true</enabled></interface></interfaces>
YAML  interfaces:
        - name: GigabitEthernet0/1
          enabled: true
```

| Tool | Typical control flow | Configuration |
| --- | --- | --- |
| Ansible | A control node pushes tasks over supported network transports, usually without an agent on the device | YAML playbooks and collections |
| Puppet | A managed node normally runs an agent that requests a catalog and applies it | Declarative manifests with resources |
| Chef Infra | The client normally retrieves configuration from the server and converges locally | Ruby-based recipes and cookbooks |

Push and pull describe these common architectures, not every possible deployment. For each tool, verify which network platforms it supports, what will change, and whether reapplying the configuration is safe.

### REST methods and response codes

GET reads a resource, POST submits work or creates a resource when documented, PUT replaces a representation, PATCH applies a partial update and DELETE requests removal. Typical responses are 200 success, 201 created, 202 accepted for later work, 204 success with no body, 400 bad request, 401 authentication required, 403 forbidden, 404 not found, 409 conflict, 429 rate limited and 500 server error. A success response is not proof that a network change achieved its goal.

In a synthetic lab, compare intended and actual JSON responses, verify the expected type, and use an independent read-back to confirm the state. Keep retries deliberate and avoid applying changes outside the authorized scope.

References: [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110), [Ansible validation modes](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html).

### Practice

Add an administratively disabled port and a second enabled but failed port. Confirm that the output includes only enabled ports whose operational state is not up. Then test an empty list. Describe the evidence needed for a dry run and the checks you would perform after making an approved change.

**Self-check:** Idempotence means that applying the same desired state again does not make another change once the system already matches it. Not every API operation is idempotent.

## Model-driven management interfaces

- [**NETCONF** (Network Configuration Protocol)](../protocols/catalog/netconf.md) - Read and change modeled device configuration.
- [**RESTCONF** (RESTCONF Protocol)](../protocols/catalog/restconf.md) - Use HTTP methods to work with modeled data over a REST-style interface.

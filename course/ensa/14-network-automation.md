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

### Practice

Add an administratively disabled port and a second enabled but failed port. Confirm that the output includes only enabled ports whose operational state is not up. Then test an empty list. Describe the evidence needed for a dry run and the checks you would perform after making an approved change.

**Self-check:** Idempotence means that applying the same desired state again does not make another change once the system already matches it. Not every API operation is idempotent.

## Model-driven management interfaces

- [**NETCONF** (Network Configuration Protocol)](../protocols/catalog/netconf.md) - Read and change modeled device configuration.
- [**RESTCONF** (RESTCONF Protocol)](../protocols/catalog/restconf.md) - Use HTTP methods to work with modeled data over a REST-style interface.

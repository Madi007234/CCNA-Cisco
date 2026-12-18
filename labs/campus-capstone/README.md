# Campus capstone with VLANs, DHCP and routing

Use a 2960 switch and a 1941 router. Connect CAMPUS-SW G0/1 to CAMPUS-RTR G0/0. Plug STAFF-PC into Fa0/1 and LAB-PC into Fa0/2.

| Host | VLAN | IPv4 mode and prefix | IPv6 address | IPv6 gateway |
| --- | --- | --- | --- | --- |
| STAFF-PC | 10 | DHCP on 10.31.10.0/24 | 2001:db8:31:10::10/64 | 2001:db8:31:10::1 |
| LAB-PC | 20 | DHCP on 10.31.20.0/24 | 2001:db8:31:20::10/64 | 2001:db8:31:20::1 |

1. Create access VLANs and a trunk restricted to VLANs 10 and 20.
2. Configure two router subinterfaces with matching VLAN tags and gateways.
3. Add DHCP pools for both IPv4 networks. Configure static IPv6 on the PCs. Select DHCP for IPv4 on both PCs.

On the switch, use `show vlan brief` and `show interfaces trunk`. On the router, use `show ip dhcp binding`, `show ip interface brief` and `show ipv6 route`. Check each host's assigned IPv4 network and gateway. Ping both gateways and test cross-VLAN IPv4 and IPv6 pings. If both hosts fail across VLANs, check router physical link state and trunk tags before editing the IP plan.

## Using the files

The starter files contain only the device names. Build the configuration on a clean device or copy the relevant commands one block at a time from the examples. Start the device CLI in privileged EXEC mode and enter `configure terminal` before applying commands. The examples are original, intentionally short configuration snippets, not complete IOS startup files.

The checklist only checks literal active commands and their configuration modes. It cannot test cabling, keys, credentials, protocol adjacency, ACL counters, or forwarding. Run the verification steps in Packet Tracer yourself. Use the exact interfaces listed here or adapt both the example and checker for your device.

From the repository root, check a known-good fixture or your exported configs:

```bash
python -m ccna grade campus-capstone labs/campus-capstone/examples
python -m ccna grade campus-capstone submissions
```

Save one text export per device in the submission directory. Use the device names from `lab.json` exactly, including capitalization. On Windows, use `py -3` in place of `python` if needed.

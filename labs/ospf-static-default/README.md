# OSPF area 0 with a static default

Use three 1941 routers. Connect EDGE G0/0 to BRANCH G0/0 and EDGE G0/1 to ISP G0/0. Put a PC on BRANCH G0/1 with address `10.20.0.10/24` and gateway `10.20.0.1`. ISP Loopback0 is the simulated outside destination, not an Internet connection.

1. Form an area 0 adjacency between EDGE and BRANCH. ISP participates only in static routing.
2. Install a default route on EDGE. Advertise it to BRANCH with OSPF while the static default exists.
3. Configure return routing on ISP.

Verify `show ip ospf neighbor`, `show ip route`, and a ping from the branch PC to `198.51.100.1`. BRANCH should learn an external default through OSPF. If the branch PC cannot reach the loopback, check both the forward and return routes before changing OSPF.

## Using the files

The starter files contain only the device names. Build the configuration on a clean device or copy the relevant commands one block at a time from the examples. Start the device CLI in privileged EXEC mode and enter `configure terminal` before applying commands. The examples are original, intentionally short configuration snippets, not complete IOS startup files.

The checklist only checks literal active commands and their configuration modes. It cannot test cabling, keys, credentials, protocol adjacency, ACL counters, or forwarding. Run the verification steps in Packet Tracer yourself. Use the exact interfaces listed here or adapt both the example and checker for your device.

From the repository root, check a known-good fixture or your exported configs:

```bash
python -m ccna grade ospf-static-default labs/ospf-static-default/examples
python -m ccna grade ospf-static-default submissions
```

Save one text export per device in the submission directory. Use the device names from `lab.json` exactly, including capitalization. On Windows, use `py -3` in place of `python` if needed.

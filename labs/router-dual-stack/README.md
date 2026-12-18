# Dual-stack router interfaces

Use a Cisco 1941 and two PCs, one on each router-facing LAN. Add a switch per LAN if convenient. Configure the PCs manually:

| PC | IPv4 | IPv4 gateway | IPv6 | IPv6 gateway |
| --- | --- | --- | --- | --- |
| PC-A | 192.168.10.10/24 | 192.168.10.1 | 2001:db8:10::10/64 | 2001:db8:10::1 |
| PC-B | 192.168.20.10/24 | 192.168.20.1 | 2001:db8:20::10/64 | 2001:db8:20::1 |

Verify `show ip interface brief`, `show ipv6 interface brief` and `show ipv6 route` on R1. Ping the opposite PC over IPv4 and IPv6. The first ping may need to retry while ARP or IPv6 neighbor discovery runs. This lab uses static host addresses rather than scoring SLAAC.

## Using the files

The starter files contain only the device names. Build the configuration on a clean device or copy the relevant commands one block at a time from the examples. Start the device CLI in privileged EXEC mode and enter `configure terminal` before applying commands. The examples are original, intentionally short configuration snippets, not complete IOS startup files.

The checklist only checks literal active commands and their configuration modes. It cannot test cabling, keys, credentials, protocol adjacency, ACL counters, or forwarding. Run the verification steps in Packet Tracer yourself. Use the exact interfaces listed here or adapt both the example and checker for your device.

From the repository root, check a known-good fixture or your exported configs:

```bash
python -m ccna grade router-dual-stack labs/router-dual-stack/examples
python -m ccna grade router-dual-stack submissions
```

Save one text export per device in the submission directory. Use the device names from `lab.json` exactly, including capitalization. On Windows, use `py -3` in place of `python` if needed.

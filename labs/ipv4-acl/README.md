# Scoped IPv4 access control

Use only your simulated network. Attach Guest PC to R1 G0/0 at `192.168.30.20/24` with gateway `192.168.30.1`. Attach Server-PT to G0/1 at `192.168.40.10/24` with gateway `192.168.40.1`. Enable HTTP on the server.

1. Confirm that the PC can ping the server and reach its HTTP page before applying the ACL.
2. Build the named extended ACL, deny HTTP to the one server first, then permit other guest IPv4 traffic to the server subnet.
3. Apply the ACL inbound on the guest-facing interface.

Verify `show ip access-lists` and `show ip interface GigabitEthernet0/0`. From the guest PC, ping the server and try opening `http://192.168.40.10`. Ping should work and HTTP should fail. Check counters where supported. Only the listed traffic from the guest subnet to the server subnet is allowed through that interface. Everything else hits the implicit deny. The checker tests that entries exist, not their order or operational effect, so the manual test matters.

IOS may display numbered ACL entries or show TCP port 80 as `www`. The fixture uses `eq 80`. If your running-config differs semantically, compare the exact entry and confirm the policy by following the verification steps.

## Using the files

The starter files contain only the device names. Build the configuration on a clean device or copy the relevant commands one block at a time from the examples. Start the device CLI in privileged EXEC mode and enter `configure terminal` before applying commands. The examples are original, intentionally short configuration snippets, not complete IOS startup files.

The checklist only checks literal active commands and their configuration modes. It cannot test cabling, keys, credentials, protocol adjacency, ACL counters, or forwarding. Run the verification steps in Packet Tracer yourself. Use the exact interfaces listed here or adapt both the example and checker for your device.

From the repository root, check a known-good fixture or your exported configs:

```bash
python -m ccna grade ipv4-acl labs/ipv4-acl/examples
python -m ccna grade ipv4-acl submissions
```

Save one text export per device in the submission directory. Use the device names from `lab.json` exactly, including capitalization. On Windows, use `py -3` in place of `python` if needed.

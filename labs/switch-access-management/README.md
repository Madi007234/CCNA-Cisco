# Switch access and management VLAN

Use one Catalyst 2960 and a management PC on `FastEthernet0/1`. Give the PC `192.168.99.10/24`. The switch SVI is `192.168.99.2/24`. The configured gateway, `192.168.99.1`, is optional for same-subnet tests and requires a real router if testing off-subnet access.

1. Configure VLAN 99, its SVI and the access port.
2. For a real SSH test in the simulator, add your own local lab user using the console. Generate an RSA key on the device after setting hostname and domain. Do not reuse real credentials or capture them in exported examples.
3. Apply SSH version 2 and the VTY settings. If your simulator does not implement the second VTY range, test all supported lines manually.

Verify `show vlan brief`, `show ip interface brief`, `show ip ssh` and a ping from the PC. Confirm SSH works after local user and key setup and Telnet is refused. Credentials and generated keys are left out of the fixtures. Packet Tracer exposes different SSH options by model and version.

## Using the files

The starter files contain only the device names. Build the configuration on a clean device or copy the relevant commands one block at a time from the examples. Start the device CLI in privileged EXEC mode and enter `configure terminal` before applying commands. The examples are original, intentionally short configuration snippets, not complete IOS startup files.

The checklist only checks literal active commands and their configuration modes. It cannot test cabling, keys, credentials, protocol adjacency, ACL counters, or forwarding. Run the verification steps in Packet Tracer yourself. Use the exact interfaces listed here or adapt both the example and checker for your device.

From the repository root, check a known-good fixture or your exported configs:

```bash
python -m ccna grade switch-access-management labs/switch-access-management/examples
python -m ccna grade switch-access-management submissions
```

Save one text export per device in the submission directory. Use the device names from `lab.json` exactly, including capitalization. On Windows, use `py -3` in place of `python` if needed.

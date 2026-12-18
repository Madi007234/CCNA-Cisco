# VLAN trunks and LACP EtherChannel

Use two Catalyst 2960 switches. Wire SW1 `FastEthernet0/23` to SW2 `FastEthernet0/23` and repeat for port 24. Put a VLAN 10 PC on each switch's port 1 and a VLAN 20 PC on each switch's port 2. Configure the member ports one at a time with matching trunk settings, then configure Port-channel 1.

| VLAN | SW1 PC | SW2 PC |
| --- | --- | --- |
| 10 | 192.168.10.11/24 | 192.168.10.12/24 |
| 20 | 192.168.20.21/24 | 192.168.20.22/24 |

Verify `show etherchannel summary`, `show interfaces trunk`, and `show vlan brief`. The Layer 2 Port-channel should be up and both links bundled. Same-VLAN pings should succeed. Cross-VLAN pings should fail because there is no router. Disconnect one channel member, allow the topology to converge, then repeat a same-VLAN ping. Reconnect it afterwards.

Use `switchport mode trunk` directly on 2960 models with fixed 802.1Q encapsulation. Do not add a trunk encapsulation selection command if the device does not offer it.

## Using the files

The starter files contain only the device names. Build the configuration on a clean device or copy the relevant commands one block at a time from the examples. Start the device CLI in privileged EXEC mode and enter `configure terminal` before applying commands. The examples are original, intentionally short configuration snippets, not complete IOS startup files.

The checklist only checks literal active commands and their configuration modes. It cannot test cabling, keys, credentials, protocol adjacency, ACL counters, or forwarding. Run the verification steps in Packet Tracer yourself. Use the exact interfaces listed here or adapt both the example and checker for your device.

From the repository root, check a known-good fixture or your exported configs:

```bash
python -m ccna grade vlan-etherchannel labs/vlan-etherchannel/examples
python -m ccna grade vlan-etherchannel submissions
```

Save one text export per device in the submission directory. Use the device names from `lab.json` exactly, including capitalization. On Windows, use `py -3` in place of `python` if needed.

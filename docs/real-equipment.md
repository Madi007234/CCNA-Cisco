# Work with real Cisco equipment

Use an isolated teaching rack or hardware assigned by your instructor. A Packet Tracer command may not exist on a specific switch model or IOS image. Confirm the model, release, port names, your reserved time, and which configuration changes are approved before connecting.

## 1. Identify the cable and port

- **Console cable** - connects your terminal to the local management console. A USB console cable may need a vendor driver. An RJ45-shaped console port is not an ordinary Ethernet port.
- **Ethernet cable** - connects PCs, switches, and routers for the lab network. Use the instructor's patching chart and do not join an isolated lab to a campus uplink.
- **Fiber** - use only the assigned matching transceivers and patch leads. Follow your lab's optical safety instructions. Never look into a fiber end or transceiver.

[See the hardware photos](hardware-gallery.md) for visual examples.

## 2. Open a local console

1. Connect the console cable. On Windows, use Device Manager to identify the COM port. Open a serial session in a terminal emulator such as PuTTY. On macOS and Linux, identify the USB serial device rather than guessing a path.
2. For a Catalyst 2960, Cisco documents 9600 baud, 8 data bits, no parity, 1 stop bit, and no flow control. Verify the settings for your own model in its [hardware installation guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960/hardware/installation/guide/2960_hg/hgcliset.html).
3. Press Enter once. Match the prompt to the physical device. If it is the wrong device, close the session. If the console shows a boot loader, recovery state, or unexpected login, stop and involve the lab administrator.

```mermaid
flowchart LR
    Cable["Console cable"] --> Terminal["Serial terminal"]
    Terminal --> ReadOnly["Identify device and ports"]
    ReadOnly --> Backup["Record approved baseline"]
    Backup --> Change["Apply one lab change"]
    Change --> Check["Verify and restore as directed"]
```

## 3. Inspect before changing

Use read-only commands on the assigned device. Keep console access while changing management settings.

```text
show version
show inventory
show interfaces status
show ip interface brief
show vlan brief
show interfaces trunk
show running-config
```

Some models do not implement every command. Do not publish unredacted output. Running configurations may contain passwords, SNMP communities, personal usernames, serial numbers, and internal addresses.

## 4. Change and verify one thing at a time

1. Capture the approved baseline privately. Use the instructor's approved backup destination. Prefer encrypted transfer where supported and do not send a working configuration to a public file service.
2. Make the smallest configuration change that accomplishes the lab goal. Use your assigned VLANs and addresses.
3. Compare state before and after. Example: verify the access VLAN and trunk membership before changing inter-VLAN routes. Test both an allowed path and an expected denial when learning ACLs.
4. Save running configuration to startup configuration only when the instructor approves. A save changes what the device loads next time. Do not erase, factory-reset, or reload shared equipment on your own.
5. At the end, restore the assigned baseline using the approved handover procedure, verify it, and clear lab access credentials if the instructor requests it.

## Common symptoms

| Symptom | Safe first check |
| --- | --- |
| No console output | Check the console port, USB serial driver, and selected serial settings |
| Garbled characters | Match port speed and framing to the device guide |
| Interface administratively down | Check whether the port is intentionally disabled before enabling it |
| Up/up but no ping | Check source address, VLAN, gateway, and the return path |
| SSH works on one management path only | Compare the permitted source subnet, VTY settings, and routing path |
| An unexpected image or password prompt | Stop and ask the lab administrator instead of attempting recovery |

For an isolated hands-on exercise, use the [four-segment workshop](../labs/guided/four-segment-campus.md) and the [IOS command reference](ios-command-reference.md).

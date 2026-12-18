# 02. Basic Switch and End Device Configuration

[View a real device photo: Catalyst Ethernet switch with populated line-card slots](../../docs/hardware-gallery.md)

A real Catalyst 4506-E. Your Packet Tracer switch may use a different port layout. [Photo credits and license](../../docs/hardware-gallery.md).

## Learning objectives

- Distinguish user EXEC, privileged EXEC, global configuration, and interface configuration modes.
- Configure an IPv4 management address on a switch SVI and test that address.
- Save a configuration and explain the difference between running-config and startup-config.

## Worked example

A 2960 switch named SW-LAB and a PC share the network 192.168.42.0/24. The switch can forward frames without an IP address. An IP address on a Switched Virtual Interface (SVI) lets you manage the switch itself. A default gateway lets a Layer 2 switch send replies to management clients in other subnets.

This isolated lab uses VLAN 1 to keep the example simple. On a real network, separate management traffic from user traffic according to your network policy.

```text
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW-LAB
SW-LAB(config)# interface vlan 1
SW-LAB(config-if)# ip address 192.168.42.2 255.255.255.0
SW-LAB(config-if)# no shutdown
SW-LAB(config-if)# exit
SW-LAB(config)# ip default-gateway 192.168.42.1
SW-LAB(config)# end
SW-LAB# show ip interface brief
SW-LAB# copy running-config startup-config
```

The example shows the IOS prompts. Type only what follows `#` or `>`. When saving, press Enter to accept the default destination filename if IOS asks. The running configuration is active now. The startup configuration is what the switch loads on its next boot.

## How it works

```mermaid
flowchart LR
    A["User EXEC"] -->|enable| B["Privileged EXEC"]
    B -->|configure terminal| C["Global configuration"]
    C -->|interface vlan 1| D["SVI configuration"]
    D -->|end| B
    B -->|copy| E["Saved startup config"]
```

1. Read the prompt before entering a command. `SW-LAB(config-if)#` means a change applies to the currently selected interface, not to every port.
2. After assigning the SVI address and ending configuration mode, use `show running-config` to confirm the live change. Use `show startup-config` to compare the saved copy before and after saving.
3. Test from the directly connected PC before testing from another subnet. This separates a local VLAN or SVI problem from a problem in the switch's return path to a remote management client.

## Hands-on practice

1. Connect PC-A to FastEthernet0/1 on the switch. Give the PC address 192.168.42.10/24. You do not need a gateway for this local test.
2. Configure the switch as shown. From interface configuration mode, add `description Lab PC` to FastEthernet0/1.
3. Run `ping 192.168.42.2` from PC-A and record the state of VLAN 1.
4. Use `shutdown` on the physical port and compare the output. Restore it with `no shutdown`. Save the working configuration after restoring the link.
5. Run `show startup-config` and find the switch name and SVI address.

## Verify and troubleshoot

- On supported switch models, `show interfaces status` lists physical port states.
- Use `show vlan brief` to check the VLAN assignment for PC-A's port.
- In a typical setup, the SVI is `up/up` when it is administratively enabled and at least one active port in its VLAN is forwarding.
- `administratively down` means the interface was shut down in configuration. A physical port that shows `down/down` often has no signal. Confirm the cable, the interface at the other end, and the rest of the configuration before deciding why.
- A wrong default gateway normally does not stop communication within one /24. An incorrect SVI address or mask may change whether the PC treats the destination as local.

## Self-check

1. Why give a switch an IP address when it forwards Ethernet frames using MAC addresses? The address lets you manage the switch itself.
2. What does `show running-config` show after an unsaved change? The new settings that are active now.
3. What should you check before changing the mask if the SVI is `down/down`? Check whether the VLAN and physical port are active, and whether the port belongs to that VLAN.

## Remote management

- [**SSH** (Secure Shell)](../protocols/catalog/ssh.md) - Use encrypted management on authorized devices.
- [Telnet](../protocols/catalog/telnet.md) - Recognize legacy cleartext management and why to disable it.

## Read configuration in smaller pieces

These IOS output filters change only what you see, not the running configuration. Use a non-sensitive lab configuration and redact secrets, keys, and management addresses before sharing any results.

| Filter | Example | What a useful result looks like |
|---|---|---|
| `section` | `show running-config \| section ^interface` | Interface headings with their associated subcommands. |
| `include` | `show running-config \| include ^hostname` | Only matching lines, such as the configured hostname. |
| `begin` | `show running-config \| begin ^interface` | Output starting at the first matching heading and continuing to the end. |
| `exclude` | `show running-config \| exclude ^!` | Everything except lines that start with the configuration separator. |

The patterns are regular expressions. The caret anchors a match to the start of a line. A missing line can mean your pattern did not match the indentation or case. An output filter is not access control or reliable secret redaction. Check `show running-config | ?` to see what your IOS image supports.

## Boot and owner-authorized recovery

At startup, a platform initializes hardware, uses its bootloader and boot settings to select a system image, brings up IOS or IOS XE, and loads a saved startup configuration into running state when applicable. The exact components and fallback behavior vary by platform. A working running configuration may differ from what the device will load next, so verify before saving and record `show version` and applicable boot status as part of the maintenance baseline.

If access is lost on equipment you administer, use the organization's authorized recovery process. Identify the exact model, software release, encryption or password-recovery policy, backup status, and outage implications. Have an approved rollback plan. Do not reuse generic bootloader instructions across models.

References: [Cisco IOS command filters](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/Cisco_IOS_Configuration_Fundamentals_Command_Reference/show_through_show_fm_summary.html) and [Cisco's official IOS and IOS XE router password-recovery guidance](https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-xe-16/217045-troubleshoot-password-recovery-in-cisco.html).

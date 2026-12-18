# INF 313 Lecture 02 Companion: IOS and the CLI

This original handout covers the topic of the instructor's practice lecture. It is not the original slide deck.

## Learn the modes

| Prompt | Mode | Typical task |
|---|---|---|
| `R1>` | User EXEC | Start basic operational checks |
| `R1#` | Privileged EXEC | Read device state or save verified settings |
| `R1(config)#` | Global configuration | Make device-level changes |
| `R1(config-if)#` | Interface configuration | Change the selected interface |

Cisco IOS uses `enable` to enter privileged EXEC, `configure terminal` for global configuration and `end` to return to privileged EXEC. Use `?` to inspect available syntax for the current mode.

## Build and check

In an isolated lab, open the router console, give the router a local hostname and assign one active interface `192.0.2.1/24`. Set the connected test host to `192.0.2.2/24`. Verify link state with `show ip interface brief` and run a ping from the test host. An administratively down port and a disconnected port are different observations.

For the management part of the lab, follow the instructor's SSH procedure using a fresh lab-only secret that is never recorded in reports. Verify the SSH service with `show ip ssh`. Save verified settings with `copy running-config startup-config`.

**Exit check:** Explain why a console session works before the router has an IP address and why an SSH session does not.

Further reading: [Basic switch and end device configuration](../../course/itn/02-basic-switch-and-end-device-configuration.md).

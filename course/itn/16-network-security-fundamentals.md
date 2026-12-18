# 16. Network Security Fundamentals

**Goal:** Understand baseline safeguards and configure administrative access on a lab Cisco IOS router.

## What to protect

Confidentiality limits access to authorized people or systems. Integrity protects against unauthorized change. Availability means services can be used as needed. A threat is a possible cause of harm, a vulnerability is a weakness, and risk accounts for likelihood and impact in context.

| Situation | Safeguard | Verification |
| --- | --- | --- |
| Excessive permissions | Least privilege and individual accounts | An account can perform only the necessary tasks |
| Uncontrolled changes | Backups, logging, and a known configuration | A checked copy and recovery procedure are available |
| Exposed management | SSH and restricted management-network access | The authorized lab client can connect over SSH |
| Unnecessary services | Disable unused services after a review | Required functions work and unneeded services are off |

Defense in depth uses multiple safeguards. SSH protects the communication channel, not account privileges or access policy. AAA stands for Authentication, Authorization, and Accounting. Authentication identifies a user, Authorization determines permissions, and Accounting records activity.

## Configure lab SSH

Work only on your own lab router. Keep the console available while testing remote access. The router should already have an address reachable from the management LAN. Replace the placeholder with your own lab password. Do not publish the password.

```text
configure terminal
hostname R1
ip domain-name netlab.example
username netadmin secret <your-unique-lab-password>
crypto key generate rsa modulus 2048
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
end
show ip ssh
```

Some Packet Tracer IOS images prompt for the key size separately. Check supported commands on your lab device. VTY ranges vary by model. Review `show running-config` for additional VTY ranges that may need the same policy. Production management settings are outside this lab.

## How it works

```mermaid
flowchart LR
    A["Authorized management PC"] --> B["Router accepts an SSH session"]
    B --> C["IOS verifies the local user"]
    C --> D["Account permissions govern commands"]
    D --> E["Configured logging records activity"]
```

1. The management PC reaches the router over the lab's management LAN. The configured VTY lines accept SSH rather than Telnet.
2. SSH establishes an encrypted channel and presents the router's identity to the client. IOS checks the supplied account against its local user database for this configuration.
3. After authentication, the account's assigned privileges govern its available commands. Session accounting is separate and requires appropriate logging or AAA configuration.

**Verify the trace:** Keep the console open and use a known authorized lab account from the management PC. Check `show ip ssh` and the relevant VTY configuration on the router. Confirm that the intended account can perform its assigned work without granting additional privileges.

## Practice and troubleshooting

1. From the authorized PC, verify reachability, then run `ssh -l netadmin 192.168.10.1` if that is the lab router's address.
2. Verify SSH v2 with `show ip ssh`. From the console, check `login local` and `transport input ssh` on all applicable VTY lines.
3. After a successful SSH login, save the configuration and keep a local backup. Do not commit configuration secrets to a public repository.
4. If access fails, check the interface and address first. Then check keys, hostname and domain, SSH version, local user, and VTY settings.

## Self-check

- Why keep the console connected? **It offers a recovery path if remote settings are wrong.**
- What does `transport input ssh` change? **It allows only SSH as an incoming protocol on the selected VTY lines.**
- Does enabling SSH fix overly broad privileges? **No.** Authorization needs a separate policy.

Source: [Cisco, Configure SSH on Routers](https://www.cisco.com/c/en/us/support/docs/security-vpn/secure-shell-ssh/4145-ssh.html).

# 03 Network Security Concepts

**Outcome:** connect a network risk to a defensive control and a way to verify it without performing attacks.

### Protection model

Confidentiality, integrity, and availability are separate objectives. An asset has value, a threat can cause harm, and a vulnerability is a weakness. Risk considers the likelihood and impact of harm. Preventive, detective, and recovery controls serve different purposes.

| Risk | Defensive control | Evidence |
|---|---|---|
| Unauthorized administration | A separate management network, SSH, AAA, least privilege | Approved administrators can access only the functions they need |
| Incorrect configuration changes | Configuration review, backups, change logs | The person and time associated with a change can be identified |
| Unnecessary access between segments | Explicitly allow required flows and deny the rest | Approved flows work and unapproved flows cannot connect |
| Missing operational visibility | Time synchronization, centralized syslog, alerts | Relevant events can be correlated across devices |

### Worked example

Guests need internet access. Staff also need the corporate DNS service and an application. Avoid placing both groups in one trusted VLAN. Sketch the trust boundaries, then list the source and destination of each required flow. Document administrative access separately. Approve the policy before applying it. In a lab, test normal access to the approved service and verify that the disallowed access is blocked.

### Verify

On the lab router, compare `show ip ssh`, `show logging`, and `show ip interface brief` with the approved configuration. Avoid enabling verbose debugging on production devices. Do not publish logs containing personal data or credentials.

### How it works

```mermaid
flowchart LR
    A["Identify the required flow"]
    B["Check access policy"]
    C["Allow or deny"]
    D["Log relevant events"]
    E["Review and improve"]
    A --> B --> C --> D --> E
```

A guest device makes a normal request to the approved internet gateway. The guest VLAN is kept separate from the management VLAN, so this permitted flow does not imply access to switch administration. An administrator instead connects from a management segment, authenticates under an individual account, and leaves an audit record for approved changes.

**Verify the trace:** From authorized lab endpoints, confirm the allowed service works and the management service is not reachable from the guest segment. Compare the checks with the approved flow table and timestamps.

### Recognize attack categories from defensive evidence

| Category | Observable clue | Defensive action |
| --- | --- | --- |
| DoS or DDoS (Denial of Service or Distributed Denial of Service) | Sustained drops or resource exhaustion | Compare to baseline and escalate to the authorized operator |
| Spoofing and impersonation | An identity or address disagrees with trusted inventory | Verify independently and inspect first-hop protections |
| Social engineering, phishing, or credential compromise | Unexpected successful logins or repeated failures | Check account logs, revoke suspect sessions and require MFA |
| Man-in-the-middle or policy violation | Unexpected certificate or gateway identity | Verify certificates and neighbor state against the approved baseline |
| Malware or data exposure | Unexpected processes or transfers | Preserve evidence and follow the incident isolation plan |

Phishing is a social engineering technique that uses deceptive messages. Spoofing forges an identity, while a man-in-the-middle (on-path) incident involves interception between peers. Correlate several sources before classifying an anomaly. One symptom is not proof of an attack.

### AAA: TACACS+ and RADIUS

AAA means Authentication, Authorization, and Accounting. Authentication verifies identity, authorization decides privileges, and accounting records activity. TACACS+ typically uses TCP 49 and is often used for device administrator access and per-command authorization. Traditional RADIUS typically uses UDP 1812 for authentication and authorization and 1813 for accounting. It is common for 802.1X and WLAN access. These are common uses, not restrictions. Traditional RADIUS does not protect every attribute. Protect both management paths. In an authorized lab, verify console fallback before changing remote AAA, then confirm a legitimate login and its accounting record.

Reference: [Cisco comparison](https://www.cisco.com/c/en/us/support/docs/security-vpn/remote-authentication-dial-user-service-radius/13838-10.html).

### Practice

Propose three controls for a management VLAN. For each one, name its owner, what evidence would demonstrate that it works, and how you would recover if the change caused a problem.

**Self-check:** SSH protects session contents but does not replace authentication, network access restrictions, or an audit trail.

## Management access and authentication

- [**SSH** (Secure Shell)](../protocols/catalog/ssh.md) - Protect the management session.
- [IEEE 802.1X](../protocols/catalog/dot1x.md) - Control access at the port before ordinary client traffic.
- [**RADIUS** (Remote Authentication Dial-In User Service)](../protocols/catalog/radius.md) - Authenticate network access through a server.
- [**TACACS+** (Terminal Access Controller Access-Control System Plus)](../protocols/catalog/tacacs-plus.md) - Separate device administration authentication and command authorization.

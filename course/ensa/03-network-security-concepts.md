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

### Practice

Propose three controls for a management VLAN. For each one, name its owner, what evidence would demonstrate that it works, and how you would recover if the change caused a problem.

**Self-check:** SSH protects session contents but does not replace authentication, network access restrictions, or an audit trail.

# ENSA 16 Controller-Based Networking and SD-Access

**Scenario:** A branch underlay can reach all fabric nodes, but a synthetic snapshot shows a client associated with the wrong virtual network. The controller inventory request succeeds.

**Task:** Draw management, control and data plane responsibilities. Label one northbound controller API and one southbound interaction. Trace the intended client path through underlay, VXLAN overlay, LISP control plane and policy. Identify the first observation that would distinguish wrong segmentation from an underlay failure.

**Evidence and score:** Correct plane and API labels (4), technically accurate fabric path (4), independent verification beyond the successful inventory request (2). Use provided or invented training data if the simulator does not model the fabric.

## Submission

Use an isolated training network. Record the topology, platform version, commands or observations, and results. Redact credentials. Label any unsupported test **NOT VERIFIED** and describe how you would verify it.

[Back to the curriculum](../../README.md#enterprise-networking-security-and-automation)

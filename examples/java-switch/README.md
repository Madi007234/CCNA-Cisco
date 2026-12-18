# Trace Ethernet switching in Java

Use Java 21 or newer. Run the model from the repository root:

```sh
java examples/java-switch/SwitchLab.java < examples/java-switch/frames.txt
java examples/java-switch/SwitchLab.java --test
```

For PowerShell, send the fixture with `Get-Content examples/java-switch/frames.txt | java examples/java-switch/SwitchLab.java`.

Each line describes one frame, with VLAN, ingress port, source MAC, and destination MAC. Predict the first frame's flood, the second frame's unicast delivery to the learned port, and why the third frame cannot reuse a MAC learned in another VLAN.

This model has no physical links, aging timer, spanning tree, or aggregation. Compare the output with the [Ethernet switching lesson](../../course/itn/07-ethernet-switching.md).

# ITN practice midterm

**Scope:** modules 1-10. **Time:** 20 minutes for theory, 35 minutes for the practical task.

## Theory - 10 points

From the repository root, run:

```sh
python3 -m ccna quiz itn-midterm
```

On Windows PowerShell, use `py -3` instead of `python3`. The checker explains each answer immediately. For a closed-note attempt, record your answers before reviewing feedback. Score the 10 theory questions and the lab separately. Build the lab only in Packet Tracer or on equipment you are authorized to configure.

## Practical - Reopen two classrooms

Two classrooms must reach each other without sharing a Layer 2 broadcast domain. Build `PC-A - SW-A - R1 - SW-B - PC-B` on blank devices. SW-A serves classroom A, SW-B serves classroom B. There is no Internet connection and no dynamic routing.

| Segment | IPv4 | IPv6 |
| --- | --- | --- |
| A | `192.0.2.0/24` | `2001:db8:10::/64` |
| B | `198.51.100.0/24` | `2001:db8:20::/64` |

### Requirements

1. Assign R1 the first unicast address in each prefix and each PC host ID 10 in decimal for IPv4 and `10` in hexadecimal for IPv6. Document the gateway at each endpoint.
2. Configure dual-stack LAN interfaces on R1. Demonstrate successful IPv4 and IPv6 traffic from both sides. Do not use a second router or add a route for a directly connected LAN.
3. Use simulation to inspect one initial IPv4 exchange. Record the destination Ethernet MAC and destination IP on A's LAN and again on B's LAN. Explain which changes when R1 forwards.
4. On a copy, give PC-A the wrong IPv4 gateway while keeping IPv6 unchanged. Verify the local link is still usable, isolate the cause without changing R1, then restore the baseline and retest.

### Evidence and scoring - 10 points

| Evidence | Points |
| --- | ---: |
| Labeled diagram, correct addresses, and documented gateways | 2 |
| Interface and connected-route output for both address families | 2 |
| Two-way end-to-end tests over IPv4 and IPv6 | 2 |
| Frame trace correctly distinguishes the next hop and final destination | 2 |
| Before-and-after fault evidence and a justified correction | 2 |

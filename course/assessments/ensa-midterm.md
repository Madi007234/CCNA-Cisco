# ENSA practice midterm

**Scope:** modules 1-8. **Time:** 20 minutes for theory, 45 minutes for the practical task.

## Theory - 10 points

From the repository root, run:

```sh
python3 -m ccna quiz ensa-midterm
```

On Windows PowerShell, use `py -3` instead of `python3`. The checker explains each answer immediately. For a closed-note attempt, record your answers before reviewing feedback. Score the 10 theory questions and the lab separately. Build the lab only in Packet Tracer or on equipment you are authorized to configure.

## Practical - Branch access to a partner service

Build a small branch with **R-BRANCH**, **R-EDGE**, and an isolated partner server. The branch has separate Staff and Guest LANs. Staff may use HTTP and ICMP to the server. Guest may ping the server but must not open its HTTP page. Do not connect the lab to the Internet.

| Segment | Addressing |
| --- | --- |
| Staff | `10.50.10.0/24`, branch gateway `.1`, test PC `.10` |
| Guest | `10.50.20.0/24`, branch gateway `.1`, test PC `.10` |
| Router transit | `192.0.2.0/30`, branch `.1`, edge `.2` |
| Partner | `203.0.113.0/24`, edge `.2`, HTTP server `.20` |

### Requirements

1. Run single-area OSPFv2 on the transit link. Advertise the branch LANs and the partner prefix, with endpoint ports passive. Confirm that the branch learns the partner prefix and that the edge has the return routes.
2. Apply an IPv4 policy at the narrowest useful boundary: deny Guest HTTP only for the specified server, keep permitted ICMP reachable, and do not affect Staff access. Document the direction and rule order.
3. Configure PAT on R-EDGE for Staff and Guest source networks. Keep the translation selector distinct from the filtering policy. Generate Staff HTTP or IPv4 Echo traffic and show the translated address or relevant counters.
4. Record a pass/fail matrix for Staff HTTP, Staff ping, Guest HTTP, and Guest ping. Explain why a blocked HTTP request with a successful ping does not prove the route is broken.
5. On a copy, make the branch transit link passive. Record the effect on OSPF neighbors and learned routes, then restore and retest. Do not remove the ACL to make the test pass.

### Evidence and scoring - 10 points

| Evidence | Points |
| --- | ---: |
| Topology and addressing are consistent | 1 |
| Correct adjacency, passive LANs, and both routing directions | 2 |
| ACL scope, direction, and expected permit/deny test matrix | 3 |
| PAT state and an observed translation for approved traffic | 2 |
| Fault isolation evidence and restored baseline | 2 |

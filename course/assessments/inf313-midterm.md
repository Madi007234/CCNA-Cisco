# INF 313 practice midterm

**Scope:** practice lectures 1-8. **Time:** 20 minutes for theory, 45 minutes for the practical task.

## Theory - 10 points

From the repository root, run:

```sh
python3 -m ccna quiz inf313-midterm
```

On Windows PowerShell, use `py -3` instead of `python3`. The checker explains each answer immediately. For a closed-note attempt, record your answers before reviewing feedback. Score the 10 theory questions and the lab separately. Build the lab only in Packet Tracer or on equipment you are authorized to configure.

## Practical - Address and route a two-site campus

Two routers each serve a local LAN. Connect them with two separate point-to-point links. One is the primary path and the other is a backup. Use `10.48.20.0/24` for all IPv4 allocations. Use `2001:db8:48::/48` for four distinct IPv6 links. Begin from blank devices or your own simulator copy.

### Requirements

1. Allocate IPv4 subnets for 58 hosts at Site A, 27 hosts at Site B, and two /30 transit links. Treat the gateway as part of each host requirement. Allocate largest first, avoid overlap, and show each mask, usable range and broadcast address.
2. Allocate a separate IPv6 /64 to each LAN and transit link. Record the first routed address, PC addresses, and default gateways. Do not apply IPv4's broadcast rule to IPv6.
3. Configure specific static routes in both directions. Use a higher administrative distance for the backup next hops in both address families. Do not run OSPF while collecting static-routing evidence.
4. Capture chosen next hops and successful host-to-host tests in both families. Disconnect the primary lab link, confirm the backup route is installed on both routers, and repeat the tests. Restore the primary path and verify the preferred route returns.
5. Explain why a route on just one router cannot prove delivery and why the longest-prefix match is separate from administrative distance.

### Evidence and scoring - 10 points

| Evidence | Points |
| --- | ---: |
| Non-overlapping IPv4 VLSM allocation with correct ranges | 3 |
| IPv6 prefixes, router and endpoint addresses | 2 |
| Primary and backup routes in both directions | 2 |
| Before, during, and after failover evidence | 2 |
| Correct explanation of return path, prefix selection, and route preference | 1 |

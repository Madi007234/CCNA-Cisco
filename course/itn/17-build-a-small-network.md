# 17. Build a Small Network

**Goal:** Plan a small network, verify one service from two LANs, and isolate a fault using a repeatable checklist.

## Requirements

A university department needs Staff (up to 20 interfaces, including gateway and server) and Lab (up to 10, including the gateway). Both must open one internal page. No internet access is needed. Define success first: correct addresses, inter-LAN reachability, a working DNS name, an HTTP page, and saved configurations.

Use R1, two access switches, PC-Staff, PC-Lab, and Server. R1 has two physical LAN interfaces in this design, so no trunk is required.

| Network | Prefix | Gateway | Example hosts |
| --- | --- | --- | --- |
| Staff | 192.168.70.0/27 | .1 | PC .10, Server .20 |
| Lab | 192.168.70.32/28 | .33 | PC .34 |

A /27 offers 30 ordinary host addresses, while a /28 offers 14. Document the addresses and ports before assigning them.

## Packet Tracer practice

1. Draw the topology and label interfaces and prefixes. Connect Server and PC-Staff to S1, and PC-Lab to S2.
2. Configure .1/27 on R1's Staff interface and .33/28 on Lab. Enable both interfaces using `no shutdown`. Address the hosts from the table. Server also needs gateway .1 to reply to Lab.
3. Enable HTTP and DNS on Server. Add the A record `portal.example.test` pointing to .20, then set both PCs to use 192.168.70.20 as their DNS server.
4. On each PC, ping its gateway, ping 192.168.70.20, then open `http://portal.example.test`.
5. Run `show ip interface brief` and `show ip route connected` on R1. Save the configuration and keep a copy of the working topology.

## Acceptance checklist

| Test | Expected | If it fails |
| --- | --- | --- |
| Physical links | Required ports are active | Cable, port number, and state |
| Gateway | Local PC receives an Echo Reply | IP, mask, interface, LAN |
| Server by IP | Server replies to both LANs | Connected routes and server return path |
| Server by name | Name resolves to .20 | DNS server, A record |
| HTTP | Page opens | URL, service, port |
| Saved state | Known-good topology and config are retained | Running/startup config, local lab copy |

For growth, note available switch ports, unused addresses, bandwidth needs and single points of failure. Identify the failure a redundant device should cover before adding it.

## Fault exercise

In a copy of the lab, remove Server's default gateway. The page should continue to open from Staff but fail from Lab. This is not a general HTTP outage. The server cannot return traffic to the remote subnet. Restore .1 and test again from both LANs. Change one variable at a time and record the result before and after.

## Self-check

- Why ping .33 before testing a URL from Lab? **It isolates local connectivity from DNS and HTTP.**
- Does /28 fit 20 Staff interfaces? **No.** An ordinary /28 can use 14 host addresses.
- The page works from Staff but Lab cannot reach it by IP. What next? **Check the route to Server and its return path, including the server's gateway.**

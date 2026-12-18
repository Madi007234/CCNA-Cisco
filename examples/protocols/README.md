# Protocol workbench

Three runnable examples using only Python's standard library. They read arguments and print JSON. No sockets, hardware, network access, or setup beyond Python are needed.

Run from `examples/protocols`:

```console
python toolkit.py route 192.0.2.4 0.0.0.0/0 192.0.2.0/24 192.0.2.0/26
python toolkit.py tcp 1500 20 20 3000
python toolkit.py dhcp discover offer request ack
python -m unittest -v
```

On Windows, substitute `py -3` if needed.

## 1. Longest prefix

```text
192.0.2.4 -> matches /0, /24, /26 -> selects the most specific /26
```

In `route()`, `ip_network()` parses each prefix. The family and membership checks discard irrelevant routes, then `max()` compares prefix lengths. No match produces JSON `null`. This example does not simulate routing protocols, administrative distance, equal-cost multipath, next-hop reachability, or forwarding.

## 2. TCP payload budget

```text
1500-byte IP MTU
+------------+------------+--------------------------+
| IP: 20     | TCP: 20    | max TCP payload: 1460    |
+------------+------------+--------------------------+
3000 application bytes -> 1460 + 1460 + 80
```

In `tcp()`, subtract the selected header sizes from the IP MTU. Ceiling division counts the segments, and the remainder determines the last segment's data. `total_ip_bytes` includes headers on those data segments. It excludes Ethernet overhead, ACKs, retransmissions, negotiated MSS, and any difference between the stated MTU and the actual path MTU. Supply larger headers yourself to model options or IPv6.

## 3. DHCPv4 messages

```text
INIT -> DISCOVER -> SELECTING -> OFFER -> OFFER_RECEIVED
     -> REQUEST -> REQUESTING -> ACK -> BOUND
                                NAK -> INIT
```

In `dhcp()`, each accepted event advances a cursor into the state list. A NAK at the requesting step resets the cursor. Unexpected events are rejected. This is a single-client teaching trace. It does not model multiple offers, retries, timers, renewal, relay, or lease allocation.

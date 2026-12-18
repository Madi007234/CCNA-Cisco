# ITN 09. Address Resolution

**Setup:** Explain why a client targets the gateway MAC when visiting a remote subnet.

1. One router connecting 192.0.2.0/24 and 198.51.100.0/24, two hosts, and an optional same-LAN peer.
2. On a fresh simulator client, inspect the initial ARP exchange before a normal same-LAN or remote test packet.
3. Record the ARP target IPv4 address, the returned MAC, and the destination IP in the actual test packet.

**Submit to pass:** Repeat the request and distinguish cached resolution from a new ARP exchange. Note any simulation limitations.

## Submission

Use an isolated lab and remove credentials from submitted evidence. **10 points:** plan (2), procedure (4), verification and explanation (4). Record anything you could not reproduce.

[Back to the curriculum](../../README.md#introduction-to-networks)

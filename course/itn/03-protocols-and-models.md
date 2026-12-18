# 03. Protocols and Models

[Full seven-layer OSI map](../protocols/04-osi-model.md) - [Individual protocol pages](../protocols/README.md)


## Learning objectives

- Map the responsibilities of the OSI and TCP/IP models to fields you can observe.
- Trace encapsulation and decapsulation for a simple client-server exchange.
- Distinguish an Ethernet frame, an IP packet, and transport-layer data.

## Worked example

PC-A opens a page on the web server at 192.168.43.20 over HTTP. If you enter a hostname, the client may first use DNS. Here the address is already known, so name resolution is not required for the request.

| Step | What is added or used |
| --- | --- |
| Application | HTTP creates a request for the page |
| Transport | TCP uses destination port 80 for plain HTTP |
| Network | IP carries source and destination IP addresses |
| Data Link | Ethernet supplies MAC addresses for this link |
| Physical | The medium carries the bits as signals |

When a router forwards the packet, it builds a new Ethernet header for the next link. In normal routing without NAT, the destination IP remains the address of the final server. The IPv4 TTL changes, so it would be incorrect to say that the IP header is unchanged. At the server, the layers process the received data in reverse order.

OSI has seven layers. The TCP/IP model is often shown with four: Application, Transport, Internet, and Network Access. The models describe responsibilities, not two different wire formats. For example, the OSI Physical and Data Link layers usually fall under TCP/IP Network Access.

## How it works

```mermaid
flowchart LR
    H["HTTP request"] --> T["TCP segment"]
    T --> I["IP packet"]
    I --> E["Ethernet frame"]
    E --> P["Bits on the link"]
```

1. Find the HTTP exchange in Simulation. An HTTP request is application data carried inside a TCP segment, not a separate Ethernet frame that skips the transport layer. The TCP segment is the payload of the IP packet.
2. In the outbound PDU, account for each kind of address. The destination MAC identifies the receiver on this link, the destination IP identifies the final host, and the destination TCP port identifies the service at that host.
3. If you inspect the corresponding response, expect the client and server IPs and ports to reverse roles. Compare request and response rather than treating every packet with a port 80 field as a client request.

## Hands-on practice

1. Connect a PC and a server to a switch. Assign 192.168.43.10/24 and 192.168.43.20/24, respectively.
2. Enable HTTP in the server's Services tab. Switch Packet Tracer to Simulation and show ARP, TCP, and HTTP events.
3. From the PC, open `http://192.168.43.20`. Use Capture/Forward to find the ARP exchange, TCP setup, and HTTP request.
4. Open PDU Information for one HTTP request. Record the destination MAC, destination IP, destination port, and application protocol. Identify which field helps the receiving host pass data to the intended service.
5. Disable HTTP on the server without changing its IP address. Compare ping results with what happens when you try to open the page.

## Verify and troubleshoot

A successful ping confirms that ICMP works on that path. It does not confirm that an HTTP service is listening. If ping works but the page does not load, check that HTTP is enabled and inspect the address and protocol in the browser. If you cannot see TCP or ARP in Simulation, check the event filters. A missing ARP event may simply mean the host already knows the MAC address.

## Self-check

1. Does a new destination MAC after a router mean the final server has changed? No. It identifies the next hop for the current link.
2. Which layer uses TCP port numbers? Transport.
3. Why does opening a URL test more than ping? It also depends on a transport connection and an application response.

## Packet walkthrough: DNS to HTTPS

This walkthrough follows a single browser request through a two-LAN lab. The example uses HTTPS over TCP, not HTTP/3. Use the addresses only in an isolated lab. For Packet Tracer images without a working HTTPS service, use HTTP to observe routing and TCP, then study the TLS stage with a separate authorized HTTPS lab or the diagram below.

### Scenario

| Device | IPv4 address | Role |
|---|---|---|
| Client | 192.0.2.20/24 | Browses to `https://web.example.test/status` |
| DNS resolver | 192.0.2.53/24 | Returns the lab server's address |
| R1 G0/0 | 192.0.2.1/24 | Client-side gateway |
| R1 G0/1 | 198.51.100.1/24 | Server-side gateway |
| Web server | 198.51.100.10/24 | Serves a test response on TCP 443 |

The client gateway is 192.0.2.1 and the web server gateway is 198.51.100.1. Configure a matching test certificate and trust it in the lab before expecting HTTPS to succeed. No NAT is used.

```mermaid
flowchart LR
    A["Client requests web.example.test"] --> B["Resolve name using DNS"]
    B --> C["Resolve the local next hop"]
    C --> D["Forward to the server network"]
    D --> E["Open TCP connection"]
    E --> F["Authenticate server and negotiate TLS"]
    F --> G["Exchange protected HTTP messages"]
```

### 1. DNS finds the destination IP

The client asks its configured resolver for an A record. The resolver returns 198.51.100.10 for the lab name. Because the resolver is on-link in this scenario, the client may first use ARP to learn the resolver's MAC. A cached DNS result can skip the query, and a cached ARP entry can skip the discovery frames.

Run `nslookup web.example.test 192.0.2.53` from the lab client. Good output identifies the configured resolver and returns the expected address. A positive answer does not show whether the web process is listening. If a browser uses a different resolver or a cached record, compare its destination with your test results.

### 2. ARP or NDP finds the next hop

The client applies its /24 prefix and determines that 198.51.100.10 is not on-link. It ARPs for 192.0.2.1, not for the server. The TCP SYN then has an IP destination of 198.51.100.10 and an Ethernet destination of R1's client-side MAC. The switch forwards within the VLAN using the frame's destination MAC.

For an IPv6 version, use separate documentation prefixes such as `2001:db8:10::/64` and `2001:db8:20::/64`. The client normally learns its default router from a Router Advertisement. It uses Neighbor Solicitation and Neighbor Advertisement to resolve the chosen next hop when necessary. A cached IPv6 neighbor entry can avoid this exchange. DNS can return an AAAA record instead of, or alongside, an A record. Always verify which address family the client actually used.

### 3. Routing chooses the outgoing link

R1 removes the incoming Ethernet header, looks up the destination prefix, decreases the IPv4 TTL, and places the packet in a new Ethernet frame for its outgoing LAN. On this link, the source MAC is R1's server-side MAC and the destination MAC is the server's MAC. The IPv4 destination stays 198.51.100.10. The server sends its response through its own gateway because the client is off-link.

| Observation | On the client LAN | On the server LAN |
|---|---|---|
| IP source and destination for the SYN | 192.0.2.20 to 198.51.100.10 | Same, because no NAT is present |
| Ethernet source and destination | Client to R1 G0/0 | R1 G0/1 to server |
| IPv4 TTL | Initial value | Initial value minus one |
| TCP ports | Temporary client port to 443 | Same for this forwarded SYN |

### 4. TCP, TLS and HTTP answer different questions

1. **TCP establishes the transport connection.** The client sends SYN, the server responds SYN-ACK, and the client sends ACK. The reverse direction uses source port 443 and the client's temporary destination port. A SYN-ACK indicates a peer accepted the opening attempt, not that the requested HTTPS resource exists.
2. **TLS negotiates protection and validates the peer.** The client verifies that the server identity matches the requested name and that the certificate chain is trusted. Certificate validity also depends on time. A trust or hostname error can occur after TCP succeeds.
3. **HTTP requests a resource.** Inside the encrypted session, the client asks for `/status`. A 200 response means that request succeeded. A 404 still shows that an HTTP server responded, but it did not find the requested resource.

Use `curl -v https://web.example.test/status` in the trusted lab, or `curl.exe -v https://web.example.test/status` in Windows PowerShell where needed. A successful run shows a connection to the expected IP, successful certificate verification and the HTTP status. Do not disable certificate verification to hide a setup error. Check the browser developer tools for the status and timing, since application data is encrypted in a network capture.

### 5. Verify the path without assuming what ping proves

| Where | Check | What good evidence means |
|---|---|---|
| Client | `ipconfig /all` on Windows, or `ip addr` and `ip route` on Linux, or `ifconfig` and `route -n get default` on macOS | Address, prefix, gateway and resolver agree with the diagram. On Linux the resolver may need a separate check in NetworkManager or with `resolvectl status` when available. |
| Client | `arp -a` on Windows and macOS, or `ip neigh` on Linux | The gateway has the expected link-layer mapping after an IPv4 test. With IPv6 on Linux use `ip -6 neigh` and `ip -6 route`. |
| Cisco IOS | `show ip interface brief` and `show ip route 198.51.100.10` | The relevant interface is up/up and the route points to the intended LAN. Check the return path too. |
| Cisco IOS | `show ip arp` or `show ipv6 neighbors` | The next-hop or directly connected host has the expected link-layer entry after traffic. |
| Client | `ping 198.51.100.10` | Echo Reply confirms ICMP reachability in both directions for that test. It does not verify DNS, TCP 443, TLS or HTTP. |
| Client | `tracert 198.51.100.10` on Windows, or `traceroute 198.51.100.10` on Linux and macOS | A visible intermediate response is consistent with the lab route. A missing hop can reflect filtering or rate limiting and does not alone prove forwarding failure. |

#### Practice: separate four outcomes

Predict the first failing step before diagnosing each case: a missing A record, an incorrect client gateway, an untrusted certificate, and a non-existent HTTP path. Use the same topology and change only one setting at a time in your lab. Compare DNS, routing, TLS and response evidence before restoring the baseline.

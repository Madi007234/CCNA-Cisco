# 15. Application Layer

**Goal:** Trace a service request from IP configuration and name lookup to the HTTP response.

## Service and protocol

The TCP/IP Application Layer covers functions that OSI separates into Application, Presentation, and Session. A protocol sets rules for the messages. A service uses them to do a job. HTTP sets the request and response format, while a web application decides what to return.

| Protocol | Use | Common ports |
| --- | --- | --- |
| DHCPv4 | Client IP configuration and leases | UDP 67 server, UDP 68 client |
| DNS | Names and resource records | UDP or TCP 53 |
| HTTP | Web requests and responses | TCP 80 in this lab |
| HTTPS | HTTP protected by TLS | TCP 443 with HTTP/1.1 or HTTP/2, UDP with HTTP/3 over QUIC |
| SMTP | Mail submission or relay | TCP 25 for server-to-server relay |
| IMAP | Access to mail kept on a server | TCP 143, or 993 with implicit TLS |

Default ports are conventions, not proof that a particular service is running. In peer-to-peer systems, a node may both request and provide resources. In a typical client-server exchange, each side has a defined role.

## Example: lab.example.test

1. A DHCPv4 client normally uses Discover, Offer, Request, and ACK (DORA) for its first lease. DHCP can also provide a subnet mask, gateway and DNS address.
2. The client asks DNS for an A or AAAA record for `lab.example.test`. A returns IPv4 and AAAA returns IPv6.
3. With an address, the client starts a transport session. HTTPS verifies the server identity using its certificate.
4. The server sends an application response. HTTP 200 indicates successful handling. HTTP 404 means the requested resource was not found in that context, not that the network is down.

## How it works

```mermaid
flowchart LR
    A["DHCP supplies network settings"] --> B["DNS resolves the hostname"]
    B --> C["Client connects to the web service"]
    C --> D["Server returns an HTTP response"]
```

1. A new DHCP client obtains its IP address, mask, and any advertised DNS setting. This does not fetch a web page.
2. When the user asks for `lab.example.test`, the DNS server returns its configured A record, 192.168.40.2.
3. In this HTTP lab, the client connects to TCP port 80 at 192.168.40.2 and sends a request. An HTTP response such as status 200 comes after DNS and TCP are already working.

**Verify the trace:** Use a client without a cached lookup to compare `http://lab.example.test` and `http://192.168.40.2`. In Simulation Mode, the name-based request should show DNS before HTTP. An address-based request avoids the hostname lookup in this lab.

## Packet Tracer practice

1. In one lab LAN, enable DHCP, DNS, and HTTP on Server. Give it a static address such as 192.168.40.2/24 and exclude it from the DHCP pool. Add the A record `lab.example.test` pointing to 192.168.40.2.
2. Enable DHCP on the PC. Confirm the address and DNS settings in `ipconfig /all` or IP Configuration. Open `http://192.168.40.2` and `http://lab.example.test`.
3. Disable DNS in the lab and compare results using a fresh client or a different name. A cached answer can keep the first hostname working.
4. If DNS and HTTP events are available in Simulation Mode, find the name query and then the HTTP request to the address it returned.

## Troubleshooting

- **No valid IP settings:** Check DHCP before HTTP. Across LANs, DHCPv4 commonly needs a relay.
- **IP works but name fails:** Check the DNS server, record, and cache.
- **DNS returns the expected result but the page hangs:** Check the service listener, transport port, and server response.

## Self-check

- Does AAAA return IPv4? **No, it returns IPv6.**
- Which DORA message confirms a lease? **ACK.**
- Does HTTP 404 prove that the host is down? **No.** The HTTP server replied, but it did not find the resource.

## Addressing and name lookup

- [**DHCPv4** (Dynamic Host Configuration Protocol for IPv4)](../protocols/catalog/dhcpv4.md) - Obtain IPv4 settings before using the network.
- [**DNS** (Domain Name System)](../protocols/catalog/dns.md) - Resolve names and inspect query results separately from web access.

## Web and secure sessions

- [**HTTP** (Hypertext Transfer Protocol)](../protocols/catalog/http.md) - Read requests, responses, and status codes.
- [**HTTPS** (Hypertext Transfer Protocol Secure)](../protocols/catalog/https.md) - Connect HTTP to protected transport.
- [**TLS** (Transport Layer Security)](../protocols/catalog/tls.md) - Understand peer authentication and session protection.

## File transfer

- [**FTP** (File Transfer Protocol)](../protocols/catalog/ftp.md) - Distinguish the control and data connections.
- [**TFTP** (Trivial File Transfer Protocol)](../protocols/catalog/tftp.md) - Recognize the simple, unauthenticated transfer protocol used in some device workflows.
- [**SFTP** (SSH File Transfer Protocol)](../protocols/catalog/sftp.md) - Transfer files over SSH. It is not FTP over TLS.

## Email

- [**SMTP** (Simple Mail Transfer Protocol)](../protocols/catalog/smtp.md) - Submit or relay mail.
- [**IMAP** (Internet Message Access Protocol)](../protocols/catalog/imap.md) - Synchronize a mailbox.
- [**POP3** (Post Office Protocol version 3)](../protocols/catalog/pop3.md) - Retrieve messages, often for local storage.

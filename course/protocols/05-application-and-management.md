# Application and management protocols

Ports below are conventional defaults, not a guarantee that a service is listening. Use only the assigned lab devices, test services, and synthetic credentials.

## SSH

**Default:** TCP 22. **Job:** encrypted remote administration or secure channels between a client and a server.

1. The client opens TCP and exchanges SSH version strings with the server.
2. Both sides negotiate cryptographic algorithms, perform key exchange, and establish encrypted transport. The client verifies the server's host key against a trusted fingerprint or its known hosts.
3. The user is authenticated, commonly with a public key or password inside the protected channel.
4. The client opens a channel for a shell or another supported service. Closing one channel need not close the entire SSH connection.

On an assigned switch, use `show ip ssh` to see whether the SSH service is available. Verify the fingerprint through an approved channel before trusting a new host. If a key unexpectedly changes, investigate it rather than accepting the change. [SSH architecture](https://www.rfc-editor.org/rfc/rfc4251).

## Telnet

**Default:** TCP 23. **Job:** legacy remote terminal access. Telnet transports terminal data and negotiates options such as echo using control sequences within the same TCP stream.

Unlike SSH, typical Telnet sessions do not encrypt credentials or terminal commands. Do not enable Telnet for real device management or use a real credential in a demonstration. On IOS, review the VTY transport controls and confirm that only SSH is allowed when the lab calls for secure management. For a classroom comparison use a description or a supplied sanitized trace, not live user traffic. [Telnet specification](https://www.rfc-editor.org/rfc/rfc854).

| Behavior | SSH | Typical Telnet |
| --- | --- | --- |
| Transport establishment | TCP | TCP |
| Identity check | Server host key, then user authentication | No equivalent encrypted identity exchange in the basic protocol |
| Terminal data protection | Encrypted and integrity protected | Normally cleartext |
| Use in a managed network | Preferred for administration | Historical comparison |

## HTTP

**Conventional port:** TCP 80 for cleartext HTTP/1.1. **Job:** request and response exchange for web resources.

The client sends a method and target, plus headers and possibly a body. The server returns a status, headers, and optionally a body. For example, `GET /index.html` requests a representation and `200 OK` reports success. `404` means the service responded but did not find that resource. A timeout is not the same as an HTTP error status. In an isolated lab compare the HTTP request, TCP state, and DNS result independently. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110).

## HTTPS

**Conventional port:** 443. **Job:** carry HTTP with confidentiality, integrity, and server authentication.

1. For HTTP/1.1 or HTTP/2 over HTTPS, the client establishes TCP and then negotiates TLS. In HTTP/3, QUIC over UDP incorporates the TLS handshake.
2. The client verifies the certificate chain and verifies that the service identity matches the requested hostname.
3. After protection is established, the HTTP request and response travel inside the protected connection.
4. A TCP connection that opens but fails TLS validation suggests a different problem from routing or DNS. Inspect the requested name, certificate, and clock without disabling validation.

```mermaid
flowchart LR
    Name["Resolve host name"] --> Conn["Establish TCP or QUIC"]
    Conn --> Security["Negotiate protection and verify identity"]
    Security --> Request["Send HTTP request"]
    Request --> Status["Read response status"]
```

See [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) and [HTTP/3](https://www.rfc-editor.org/rfc/rfc9114).

## DHCPv4

**Ports:** UDP 67 for the server and UDP 68 for the client. **Job:** lease IPv4 configuration.

1. **Discover:** the client searches for a server. A brand-new client has no usable IPv4 address, so the initial exchange can use broadcast.
2. **Offer:** a server proposes an address and lease information.
3. **Request:** the client identifies the offer it wants or later asks to keep a lease.
4. **ACK:** the server confirms the lease. A NAK rejects the attempted configuration and the client must reacquire it.

If the server is outside the broadcast domain, a relay on the client-facing router interface forwards the request. The server uses relay information to choose the correct pool. Verify the client's address, mask, default gateway, and DNS separately from server-side `show ip dhcp binding`. Initial DORA is not the exact packet sequence for every renewal. See [DHCPv4](https://www.rfc-editor.org/rfc/rfc2131) and the [DHCP relay lab](../../labs/guided/dhcp-relay-troubleshooting.md).

## DHCPv6

**Ports:** UDP 546 for clients and UDP 547 for servers and relays. **Job:** supply IPv6 addresses and/or configuration options.

- **Stateful:** the typical exchange is Solicit, Advertise, Request, Reply. A server can allocate an address and provide extra options.
- **Stateless:** the host can form its address with SLAAC and ask DHCPv6 for other options, for example a DNS resolver.
- **Default route:** the host normally learns a default router from Router Advertisements, not from DHCPv6. Check the router lifetime and discovery state separately.

IPv6 uses multicast for much local discovery and does not use IPv4 ARP or broadcasts. Compare the IPv6 addressing, router information, and DNS option source in the [SLAAC and stateless DHCPv6 lab](../../labs/guided/ipv6-slaac-dhcpv6.md). See [IPv6 Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861).

## DNS

**Port:** TCP and UDP 53 for ordinary DNS. A client commonly asks a recursive resolver. A cache miss can lead the resolver to ask the root, the relevant top-level domain, and then the authoritative server. Cached answers expire according to TTL. A returned address, a negative response, and a timeout are different observations. Compare a name lookup with reaching an authorized service by address, and preserve the expected service name for an HTTPS validation test.

## FTP TFTP and SFTP

| Protocol | What happens | Conventional ports |
| --- | --- | --- |
| FTP | A persistent control connection negotiates separate data connections. Active and passive modes differ in which side opens the data connection. Basic FTP is not encrypted. | TCP 21 for control, separate data ports |
| TFTP | A request starts a simple UDP transfer with numbered blocks and acknowledgments. Subsequent packets use the chosen transfer identifiers. | UDP 69 for the initial request |
| SFTP | File operations run over an authenticated SSH channel. SFTP is not FTP with TLS. | Usually TCP 22 |

Use SFTP or another approved protected transfer method for configuration backups. Do not expose a TFTP lab service to a shared network.

## NTP SNMP and Syslog

- **NTP, UDP 123:** devices exchange timing data and select a usable source. Compare synchronized time and clock offset before matching events across devices. Time zone display is different from clock synchronization.
- **SNMP, UDP 161 and 162:** a manager polls agent objects, commonly on 161. Notifications commonly arrive on 162. A trap is not confirmed in the same way as an inform. Prefer SNMPv3 with authentication and privacy for real management.
- **Syslog:** a device emits an event with severity, facility, source, and timestamp. Delivery depends on the transport and configuration. UDP 514 and TLS over TCP 6514 are common conventions. Check time, source, and severity before drawing conclusions from log order.

## SMTP IMAP and POP3

SMTP transfers or submits mail. IMAP synchronizes a mailbox while retaining server state. POP3 is oriented toward downloading messages. In a lab, distinguish submitting a message to the outgoing server from reading it in a mailbox. Common conventional ports include TCP 25 for relay, 587 for message submission, 993 for IMAP over TLS, and 995 for POP3 over TLS. Do not use a real mailbox or a real password for a simulator exercise.

## Practice - identify the next useful check

Classify these symptoms in an isolated lab.

1. Name resolution succeeds, but the web server responds with 404. Inspect the request path and application, not the gateway first.
2. IPv6 addresses appear but a host has no IPv6 default route. Check Router Advertisements and the router lifetime, not just the DHCPv6 lease.
3. A switch allows Telnet but not SSH. Review its VTY transport configuration and SSH prerequisites. Use the lab's secure management procedure rather than signing in over Telnet.
4. A DHCPv4 request never reaches a server on another subnet. Check the client-facing relay and the route back to the client network.

For TCP, UDP, ports, and a runnable handshake example, open [Transport and Application Protocols](02-transport-and-applications.md). For Ethernet, ARP, IPv6 discovery, and ICMP, open [Link and Addressing Protocols](01-link-and-addressing.md).

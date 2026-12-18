# Transport and Application Protocols

Start with `client → transport → server`. Record endpoint addresses, ports, message sequence, and the failure point. Use your own lab services and routine requests.

## TCP and UDP

TCP identifies a flow by endpoint addresses and ports. In a normal opening handshake, the client sends SYN with its initial sequence number, the server returns SYN-ACK, and the client acknowledges the server's SYN. TCP sequence numbers count bytes, acknowledgments describe the next expected sequence, and the receive window reports how much data the receiver can accept. TCP can retransmit lost bytes and delivers an ordered stream. The FIN exchange closes directions independently, while RST aborts a connection.

UDP has source port, destination port, length, and checksum fields. It preserves datagram boundaries without a transport handshake, ordering, or retransmission. The application decides what to do about loss. DNS often uses UDP but can also use TCP, and QUIC runs over UDP.

```mermaid
flowchart LR
    A["TCP SYN"] --> B["TCP SYN-ACK"] --> C["TCP ACK"] --> D["Data and acknowledgments"]
    E["UDP datagram"] --> F["Peer may respond"]
```

**Verify:** Compare a normal TCP web connection and a UDP DNS lookup in Packet Tracer or Wireshark. Follow one pair of endpoints and check that each direction has its own source and destination ports. See [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) and [RFC 768](https://www.rfc-editor.org/rfc/rfc768).

## HTTP and TLS

A normal HTTP request identifies a method and target. For example, a client sends GET for `/status`, and the server returns a status such as 200 with content. Headers describe the message and representation. HTTP/1.1 commonly carries this over TCP port 80. HTTPS adds authenticated encryption. In a typical TLS 1.3 HTTPS connection over TCP, ClientHello proposes versions and parameters, ServerHello selects them, and the server normally presents evidence of its identity such as a certificate. The client verifies identity and handshake integrity before normal protected application requests. On the wire, HTTP inside TLS is not visible as clear text. HTTP/3 uses QUIC rather than the TCP sequence below.

```mermaid
flowchart LR
    A["TCP connection"] --> B["TLS hello messages"] --> C["Verify server identity"] --> D["Encrypted HTTP request and response"]
```

**Verify:** Use the browser Network and Security panels with a lab service. Separate DNS lookup, TCP connection, TLS checks, and the HTTP status. A valid certificate does not mean the requested URL exists. See [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) and [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446).

## DNS recursion and caching

The stub resolver usually asks a recursive resolver for a name and record type, such as A or AAAA. The request includes a transaction identifier. A cache hit can answer without upstream lookups. On a cache miss, the resolver can query root, TLD, and authoritative servers or use an upstream forwarder. Referrals guide it toward an authoritative response. Cached records are reused within their permitted TTL. The DNS answer supplies naming data, not proof that an application is reachable.

```mermaid
flowchart LR
    A["Client requests a name"] --> B["Recursive resolver checks cache"]
    B --> C["Cache hit returns answer"]
    B --> D["Cache miss follows referrals"] --> E["Authoritative answer cached"] --> F["Answer returned"]
```

**Verify:** Query an approved lab name with `nslookup` or `dig`. Compare answers and TTLs from two requests, noting that caches and forwarding can affect the observation. See [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034) and [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035).

## SSH, NTP, SNMP, and Syslog

| Protocol | Typical transport and port | Normal exchange | Verification |
|---|---|---|---|
| SSH | TCP 22 | Transport negotiation and server host-key verification, user authentication, then encrypted channels for a session | With an approved lab device, verify the expected host key and use `show ip ssh`. Do not accept an unexpected identity change blindly. |
| NTP | UDP 123 | Client and server exchange timing information. The client uses timestamps to estimate delay and offset before adjusting its clock | Compare `show clock detail` and `show ntp associations`. A reachable peer and a selected synchronization source are different observations. |
| SNMP | UDP 161 for common polling, UDP 162 for common notifications | A manager requests values by OID. The agent sends responses and may send notifications. SNMPv3 authPriv provides authentication and privacy | Check an allowed lab poll for an interface counter and compare it with the device's own counters. |
| Syslog | Commonly UDP 514, or TCP 6514 for Syslog over TLS | A device forwards events with fields such as priority, timestamp, hostname, application, and message | Generate an approved lab link event and compare `show logging` with the collector's timestamp. UDP transport alone provides no delivery guarantee. |

Other common defaults: HTTP TCP 80, HTTPS TCP 443, HTTP/3 commonly UDP 443, DNS TCP or UDP 53, DHCPv4 UDP 67 and 68, DHCPv6 UDP 547 and 546. These are conventions, not proof of the application on a particular port. ICMP does not use transport ports.

See [RFC 4251](https://www.rfc-editor.org/rfc/rfc4251), [RFC 5905](https://www.rfc-editor.org/rfc/rfc5905), [RFC 3411](https://www.rfc-editor.org/rfc/rfc3411), [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424), and [RFC 5425](https://www.rfc-editor.org/rfc/rfc5425).

## Local Python example: trace a synthetic TCP handshake

Save as `handshake.py` and run `python handshake.py` or `py handshake.py` on Windows.

```python
# Fake starting sequence numbers from an invented two-host lab.
client_isn = 100
server_isn = 500

# SYN consumes one sequence number on each side.
print(f"Client SYN: seq={client_isn}")
print(f"Server SYN-ACK: seq={server_isn}, ack={client_isn + 1}")
print(f"Client ACK: seq={client_isn + 1}, ack={server_isn + 1}")
```

Expected acknowledgments are 101 and 501. Replace both starting numbers and predict the new output before running the program. It models fields without opening a socket or sending network traffic.

# Domain Name System (DNS)

**DNS** (Domain Name System). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** Application layer. Conventional DNS uses UDP or TCP port 53. Other transports and ports exist for encrypted DNS.

## How it works

DNS looks up records associated with names. An A record carries an IPv4 address and an AAAA record carries an IPv6 address. A CNAME record identifies another name. A client usually starts by asking its configured resolver. That resolver may already have a cached response, or may retrieve an answer from upstream servers.

1. The client sends a query naming a record type and a domain name. For many conventional queries the request goes to UDP 53, though DNS also works over TCP.
2. A recursive resolver can answer from cache or follow delegations toward an authoritative server for the name.
3. DNS answers carry a time to live (TTL) that limits how long a resolver may reuse that record under ordinary caching rules. If a response is marked truncated, a client can retry over TCP.
4. The application uses the returned information separately. Resolving a web server's address does not prove its service or route is working.

## Verify in a lab

In isolated Packet Tracer, enable DNS on a simulated server. Add an A record for `web.example.test` pointing to the lab web server. Configure the PC to use that DNS server. Try the web server by IP first, then by name. Inspect the DNS query and answer in Simulation. If your PC supports it, use `nslookup web.example.test` to test name resolution independently.

## Common pitfall

If the site works by IP but not name, verify the client resolver address, query spelling, and record contents before changing routes or HTTP settings. If DNS succeeds but the site fails by both name and IP, look beyond DNS.

## Primary reference

- [RFC 1034: DNS concepts](https://www.rfc-editor.org/rfc/rfc1034.html), [RFC 1035: DNS implementation](https://www.rfc-editor.org/rfc/rfc1035.html), and [RFC 7766: DNS over TCP](https://www.rfc-editor.org/rfc/rfc7766.html)

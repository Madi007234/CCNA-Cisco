# DHCPv6

**DHCPv6** (Dynamic Host Configuration Protocol for IPv6). [Abbreviation glossary](../../GLOSSARY.md).

**Ports:** UDP 546 for clients and UDP 547 for servers and relays. **Job:** supply IPv6 addresses and/or configuration options.

- **Stateful:** the typical exchange is Solicit, Advertise, Request, Reply. A server can allocate an address and provide extra options.
- **Stateless:** the host can form its address with SLAAC and ask DHCPv6 for other options, for example a DNS resolver.
- **Default route:** the host normally learns a default router from Router Advertisements, not from DHCPv6. Check the router lifetime and discovery state separately.

IPv6 uses multicast for much local discovery and does not use IPv4 ARP or broadcasts. Compare the IPv6 addressing, router information, and DNS option source in the [SLAAC and stateless DHCPv6 lab](../../../labs/guided/ipv6-slaac-dhcpv6.md). See [IPv6 Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861).


[Protocol index](../README.md) · [Seven OSI layers](../04-osi-model.md)

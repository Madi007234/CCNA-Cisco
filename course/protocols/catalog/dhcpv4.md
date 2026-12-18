# DHCPv4

**DHCPv4** (Dynamic Host Configuration Protocol for IPv4). [Abbreviation glossary](../../GLOSSARY.md).

**Ports:** UDP 67 for the server and UDP 68 for the client. **Job:** lease IPv4 configuration.

1. **Discover:** the client searches for a server. A brand-new client has no usable IPv4 address, so the initial exchange can use broadcast.
2. **Offer:** a server proposes an address and lease information.
3. **Request:** the client identifies the offer it wants or later asks to keep a lease.
4. **ACK:** the server confirms the lease. A NAK rejects the attempted configuration and the client must reacquire it.

If the server is outside the broadcast domain, a relay on the client-facing router interface forwards the request. The server uses relay information to choose the correct pool. Verify the client's address, mask, default gateway, and DNS separately from server-side `show ip dhcp binding`. Initial DORA is not the exact packet sequence for every renewal. See [DHCPv4](https://www.rfc-editor.org/rfc/rfc2131) and the [DHCP relay lab](../../../labs/guided/dhcp-relay-troubleshooting.md).


[Protocol index](../README.md) · [Seven OSI layers](../04-osi-model.md)

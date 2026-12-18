# Stateless Address Autoconfiguration (SLAAC)

**SLAAC** (Stateless Address Autoconfiguration). [Abbreviation glossary](../../GLOSSARY.md).

[Back to protocol guides](../README.md)

**Layer and ports:** IPv6 Layer 3 address configuration driven by Router Advertisement messages. SLAAC is a process, not a separate transport protocol, and has no ports.

## How it works

SLAAC lets a host form its own IPv6 address from information supplied by a local router. The router advertises a prefix and lifetimes, but it does not assign a particular address to each host. Modern systems may generate stable opaque or temporary interface identifiers. Do not assume a predictable suffix based on the MAC address.

1. The host receives an ICMPv6 Router Advertisement (RA) with a suitable Prefix Information option. Its Autonomous (A) flag permits address creation from the prefix.
2. The host combines the prefix with an interface identifier and marks the resulting address tentative.
3. Duplicate Address Detection checks local use. If no conflict is found, the host can use the address.
4. The preferred lifetime affects when the address should stop being selected for new connections. The valid lifetime controls when the address is no longer valid. The router lifetime is separate and governs use of the router as a default next hop.

## Verify in a lab

In a private Packet Tracer LAN, enable `ipv6 unicast-routing` on the router and configure a /64 on its LAN interface. Set a PC to IPv6 Auto Config. Compare the PC's resulting prefix and default gateway with `show ipv6 interface` on IOS. In Simulation, inspect the RA fields that your device model displays. Expect the correct prefix, not one particular host suffix.

## Common pitfall

A host can receive a prefix suitable for SLAAC from a router whose advertised Router Lifetime is zero. It may configure an address without learning a default gateway from that router.

## Primary reference

- [RFC 4862: IPv6 Stateless Address Autoconfiguration](https://www.rfc-editor.org/rfc/rfc4862.html)

# Point-to-Point Protocol (PPP)

**PPP** (Point-to-Point Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Supplemental WAN topic.** PPP carries multiple network-layer protocols over a point-to-point data link. It operates at OSI Layer 2 and has no TCP or UDP port. PPP is an open standard. Its use on serial interfaces is most relevant to legacy WAN exercises.

## Normal operation

1. Link Control Protocol (LCP) establishes the link and negotiates options.
2. If configured, an authentication phase runs before network-layer traffic is carried.
3. A Network Control Protocol (NCP) opens each supported network-layer protocol. For example, IPCP handles IPv4 parameters.
4. Data travels over the link until the peers terminate it or detect a failure.

## Verify in a lab

Use two isolated routers with matching serial encapsulation if the simulator offers serial modules. Inspect `show interfaces serial` for encapsulation and line status. Test a ping only after verifying IP configuration at both ends.

[Primary reference: RFC 1661](https://www.rfc-editor.org/rfc/rfc1661) · [Protocol index](../README.md)

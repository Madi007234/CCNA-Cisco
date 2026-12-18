# Port Address Translation (PAT)

**PAT** (Port Address Translation). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Address translation with Layer 4 identifiers. PAT has no listening port of its own.

## How it works

1. Multiple local clients start traffic that matches the overload rule.
2. The translator combines the outside address with per-flow information, often by assigning unique TCP or UDP source ports as needed.
3. Return packets are matched to the translation state and delivered to the original inside endpoint.

## Verify in an isolated lab

Have two authorized lab clients connect to the same test service. Check show ip nat translations while both sessions are active. Expect shared translated address use with distinct translation tuples. A successful single-client test does not prove that both simultaneous sessions are handled correctly.

[Protocol curriculum](../README.md) · [Primary reference](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-addressing/ip-addressing/m_iadnat-cgn.html)

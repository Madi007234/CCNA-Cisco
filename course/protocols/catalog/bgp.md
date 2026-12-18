# Border Gateway Protocol (BGP)

**BGP** (Border Gateway Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Routing application over TCP port 179.

## How it works

1. Configured peers form a TCP session and exchange BGP OPEN messages.
2. An established session can advertise or withdraw prefixes with attributes. Local selection applies policy and compares usable paths.
3. A selected route also needs a reachable next hop before it can provide usable forwarding.

## Verify in an isolated lab

Use two isolated routers in different private autonomous systems with documentation prefixes. Check show ip bgp summary and the route for one advertised prefix. Distinguish Established from prefix receipt, and prefix receipt from reachability. Verify a route table entry and a host test with a return path.

[Protocol curriculum](../README.md) · [Primary reference](https://www.rfc-editor.org/rfc/rfc4271)

# Generic Routing Encapsulation (GRE)

**GRE** (Generic Routing Encapsulation). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** IP encapsulation, IP protocol 47. GRE does not inherently encrypt traffic.

## How it works

1. A tunnel endpoint wraps an inner packet in GRE and sends it through an outer IP path.
2. The underlay routes to the remote tunnel endpoint. The endpoint removes the outer headers.
3. The receiver routes the inner packet toward its destination. Added headers reduce the space available for the inner packet.

## Verify in an isolated lab

In an isolated two-router tunnel, check both outer endpoints before pinging an inner address. Compare the tunnel route with the route used to reach its destination. A working tunnel shows encapsulation and reachability, not confidentiality. Use an authorized capture or counters to check the expected traffic path.

[Protocol curriculum](../README.md) · [Primary reference](https://www.rfc-editor.org/rfc/rfc2784)

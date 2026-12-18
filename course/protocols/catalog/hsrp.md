# Hot Standby Router Protocol (HSRP)

**HSRP** (Hot Standby Router Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** First-hop redundancy on a shared LAN. HSRP for IPv4 uses UDP port 1985.

## How it works

1. Routers in a group agree on a virtual gateway address used by clients.
2. The active router forwards for the virtual gateway. A standby router observes it and can assume the role after failure.
3. Priority influences selection, and preemption can change what happens when a preferred router returns.

## Verify in an isolated lab

Use two lab gateways and one client pointing to the virtual IP. Record show standby brief on each router, then remove the active router's lab LAN link. Observe the role change and retry the client test. Upstream reachability requires a working route on the replacement gateway as well.

[Protocol curriculum](../README.md) · [Primary reference](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipapp_fhrp/configuration/xe-16-6/fhp-xe-16-6-book.pdf)

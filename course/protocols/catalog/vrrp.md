# Virtual Router Redundancy Protocol (VRRP)

**VRRP** (Virtual Router Redundancy Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** First-hop redundancy. IP protocol 112, not a UDP service.

## How it works

1. Routers on a shared LAN are configured for the same virtual router and virtual IP.
2. An elected active router sends advertisements and forwards for the virtual gateway. Other routers monitor the advertisements.
3. A backup can take over if the active router stops advertising. Priority and configuration affect the election.

## Verify in an isolated lab

Check show vrrp brief in an isolated setup, then disable one gateway interface and watch which router owns the virtual service. The client's default gateway normally stays the same. Test a permitted service beyond that gateway separately from the election result.

[Protocol curriculum](../README.md) · [Primary reference](https://www.rfc-editor.org/rfc/rfc9568)

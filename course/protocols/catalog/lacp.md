# Link Aggregation Control Protocol (LACP)

**LACP** (Link Aggregation Control Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 2 control, no TCP or UDP ports. A bundle can carry Layer 2 or Layer 3 traffic.

## How it works

1. An active port initiates LACP exchange. A passive port responds but does not start the exchange.
2. Peers select compatible members and form one logical link. Matching member settings matter for a stable bundle.
3. Traffic uses eligible members according to a distribution algorithm. A single flow need not use every member.

## Verify in an isolated lab

Build a two-member port channel, use show etherchannel summary to check member state, then disconnect one lab cable. Record whether the bundle remains up, which member carries traffic, and whether host traffic resumes or continues. Test failover separately from aggregate throughput.

[Protocol curriculum](../README.md) · [Primary reference](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/etherchannel/etherchannel-configuration-guide/etherchannels.html)

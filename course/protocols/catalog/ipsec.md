# IP Security (IPsec)

**IPsec** (Internet Protocol Security). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 3 security family. ESP is IP protocol 50, AH is 51, and NAT traversal commonly carries ESP in UDP 4500.

## How it works

1. A security policy selects which traffic is protected, bypassed or discarded.
2. A suitable security association specifies keys and protection parameters. ESP protects selected data according to the policy.
3. The receiving peer identifies the association, checks the protected packet as configured, and recovers the protected payload.

## Verify in an isolated lab

On an authorized lab IPsec tunnel, send a permitted test flow and inspect show crypto ipsec sa before and after. Check that encryption and decryption counters change on the appropriate peers. Confirm the intended application works and distinguish tunnel status from access policy.

[Protocol curriculum](../README.md) · [Primary reference](https://www.rfc-editor.org/rfc/rfc4301)

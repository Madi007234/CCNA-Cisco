# Network Address Translation (NAT)

**NAT** (Network Address Translation). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Layer 3 address translation. NAT is not a protocol with its own port.

## How it works

1. An eligible packet arrives at the translating device.
2. A configured static mapping or dynamic pool determines the translated IP address.
3. The device uses the mapping in the reverse direction for return traffic. Routing and access policy still apply.

## Verify in an isolated lab

Use a lab edge and separate test host. Record the local and translated addresses from show ip nat translations while generating expected traffic. Distinguish a translation entry from end-to-end success. Check return traffic, route selection and any filtering if the application still fails.

[Protocol curriculum](../README.md) · [Primary reference](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-addressing/ip-addressing/m_iadnat-cgn.html)

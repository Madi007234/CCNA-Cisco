# High-Level Data Link Control (HDLC)

**HDLC** (High-Level Data Link Control). [Abbreviation glossary](../../GLOSSARY.md).

**Supplemental and historical WAN topic.** HDLC defines Layer 2 framing on data links and uses no TCP or UDP ports. Cisco HDLC is a proprietary variant used on Cisco synchronous serial interfaces. Its encapsulation is not interchangeable with PPP or necessarily with another vendor's HDLC implementation.

## Normal operation

1. Both ends use compatible encapsulation on the serial link.
2. The sender wraps network-layer packets in frames. Cisco HDLC identifies the payload protocol so the receiver can hand it to the correct network-layer process.
3. The receiving interface checks the frame for errors. Cisco serial keepalives can help establish whether the link protocol is operating.

## Verify in a lab

Use a pair of isolated routers with supported serial interfaces. Check `show interfaces serial` on both ends for HDLC encapsulation and line protocol status. Verify IP addressing before testing a ping.

[Primary reference: Cisco serial interface guide](https://www.cisco.com/en/US/docs/ios/interface/configuration/guide/ir_cfg_ser_if_external_docbase_0900e4b18062a2d8_4container_external_docbase_0900e4b181100bc3.html) · [Protocol index](../README.md)

# Internet Key Exchange Version 2 (IKEv2)

**IKEv2** (Internet Key Exchange version 2). [Abbreviation glossary](../../GLOSSARY.md).

**Layer and identifiers:** Key management over UDP 500, commonly UDP 4500 with NAT traversal.

## How it works

1. IKE_SA_INIT negotiates cryptographic choices and exchanges key agreement values and nonces.
2. IKE_AUTH authenticates peers and can establish the first CHILD SA used for protected traffic.
3. The peers can create or rekey CHILD SAs without treating each protected packet as a new handshake.

## Verify in an isolated lab

Use a pre-authorized lab tunnel. Check show crypto ikev2 sa and compare peer identity and negotiation status with the plan. Then inspect the IPsec SA and packet counters. An established IKE SA alone does not prove the protected application path is working.

[Protocol curriculum](../README.md) · [Primary reference](https://www.rfc-editor.org/rfc/rfc7296)

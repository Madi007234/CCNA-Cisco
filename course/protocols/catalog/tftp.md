# TFTP

**TFTP** (Trivial File Transfer Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer over UDP. The initial request goes to server port 69. The server normally replies from an allocated transfer identifier, used as its UDP port for that transfer.

## How it works

1. The client sends RRQ to read a named file, or WRQ to write one. The request includes a transfer mode.
2. Without option negotiation, a read starts with DATA block 1. Each DATA block is acknowledged by block number.
3. The sender transmits the next block after acknowledgement. A DATA block shorter than the negotiated block size marks the end. The receiving peer still acknowledges it.

## Verify in an isolated lab

Read a tiny known text fixture using a lab-only TFTP server. Compare the downloaded content to the original and identify the change from server port 69 to the transfer port in the capture.

**Pitfall:** TFTP has no login or encryption in its base design and is unsuitable for sensitive files. A filter allowing UDP 69 alone can still block the transfer.

Primary references: [RFC 1350](https://www.rfc-editor.org/rfc/rfc1350) and [RFC 2347](https://www.rfc-editor.org/rfc/rfc2347).

[Back to Protocols](../README.md)

# SMTP

**SMTP** (Simple Mail Transfer Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer over TCP. Port 25 is normally for server-to-server relay. Submission commonly uses TCP 587, or TCP 465 with implicit TLS. SMTP submits or relays messages. It does not retrieve mailbox contents.

## How it works

1. After the server greeting, the client sends EHLO and reads the advertised extensions. A configured session can negotiate STARTTLS before credentials are entered.
2. MAIL FROM and RCPT TO identify the envelope sender and recipients. DATA begins delivery of the message headers and body.
3. The server returns a result after accepting or rejecting the message. Acceptance for processing does not guarantee delivery to the final inbox.

## Verify in an isolated lab

Use a closed mail lab and fictional addresses. Compare the recipient envelope and the visible To header, then confirm the result in the receiver's local log.

**Pitfall:** Do not send exercises to real mailboxes. Temporary failures and permanent failures require different handling, and accepted messages may still be queued or filtered.

Primary references: [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321), [RFC 6409](https://www.rfc-editor.org/rfc/rfc6409), and [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314).

[Back to Protocols](../README.md)

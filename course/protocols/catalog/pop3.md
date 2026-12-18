# POP3

**POP3** (Post Office Protocol version 3). [Abbreviation glossary](../../GLOSSARY.md).

Application layer over TCP. Port 110 is the conventional POP3 service, with STLS if supported. Port 995 uses implicit TLS. POP3 supports fetching messages and optional deletion, rather than general mailbox-folder synchronization.

## How it works

1. The server greets the client. The client establishes the intended protection and authenticates to enter the transaction state.
2. LIST can show available messages and their sizes. RETR fetches a selected message. DELE marks a message for deletion during the session.
3. A normal QUIT in the transaction state enters the update phase, when the server removes messages marked for deletion.

## Verify in an isolated lab

In a closed lab, use an invented mailbox and retrieve one message without deletion. Verify that it remains available on a second login. Then explain how enabling deletion changes the result.

**Pitfall:** A download is not automatically a deletion. Client settings and whether a session reaches the update phase matter. POP3 does not send mail.

Primary references: [RFC 1939](https://www.rfc-editor.org/rfc/rfc1939), [RFC 2595](https://www.rfc-editor.org/rfc/rfc2595), and [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314).

[Back to Protocols](../README.md)

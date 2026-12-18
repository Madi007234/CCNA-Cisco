# IMAP

**IMAP** (Internet Message Access Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer over TCP. Port 143 is the conventional IMAP service, optionally upgraded with STARTTLS when supported. Port 993 uses implicit TLS. IMAP works with messages and folders on the server.

## How it works

1. The server greets the client. The client can query capabilities and establishes a protected, authenticated session.
2. SELECT chooses a mailbox. FETCH retrieves selected attributes, headers or message data. Commands carry client tags so responses can be matched.
3. Server-side flags can update without retrieving or deleting the entire message. A tagged completion reports the command result.

## Verify in an isolated lab

Using an invented mailbox in a closed lab, mark a test message as read on one authorized client and verify the shared state from another. Check service and session logs for encrypted connections.

**Pitfall:** IMAP is not responsible for submitting outgoing mail. Local caching and synchronization delays can make two clients briefly show different states.

Primary references: [RFC 9051](https://www.rfc-editor.org/rfc/rfc9051) and [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314).

[Back to Protocols](../README.md)

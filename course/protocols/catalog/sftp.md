# SFTP

**SFTP** (SSH File Transfer Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer over SSH, commonly TCP 22. SFTP means SSH File Transfer Protocol, not FTP with TLS. Its messages travel in an SSH session rather than using FTP-style control and data connections.

## How it works

1. The client opens SSH, verifies the server host key and authenticates the authorized user.
2. The client starts the SFTP subsystem. Client and server exchange protocol version information.
3. The client can open a remote file, transfer blocks through a file handle, and close it. Status replies indicate success or errors.

## Verify in an isolated lab

On a lab SSH server, verify the expected host key and transfer a small public fixture using an SFTP client. Compare hashes before and after. The network capture shows SSH traffic rather than readable file contents.

**Pitfall:** Successful SSH authentication does not guarantee permission to write a particular directory. Do not accept an unexpected host-key change before checking it.

Primary references: [RFC 4254 SSH Connection Protocol](https://www.rfc-editor.org/rfc/rfc4254) and [IETF SFTP file transfer specification draft](https://datatracker.ietf.org/doc/draft-ietf-secsh-filexfer/).

[Back to Protocols](../README.md)

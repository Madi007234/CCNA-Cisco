# FTP

**FTP** (File Transfer Protocol). [Abbreviation glossary](../../GLOSSARY.md).

Application layer. TCP 21 is the normal control port. Data uses a separate TCP connection. In active mode, the server typically initiates data from port 20. In passive mode, the client connects to a server-advertised port.

## How it works

1. The client opens the control connection and the server sends a greeting.
2. After lab login, commands such as PWD and TYPE change or query the session state.
3. PASV or EPSV can arrange a passive data connection. A directory listing or file transfer uses that separate connection, then a control reply reports completion.

## Verify in an isolated lab

Transfer a small invented text file between lab machines. Identify the command channel, the negotiated data port, and the final reply in a capture restricted to those hosts.

**Pitfall:** A successful login does not guarantee the data channel works through a firewall. Classic FTP sends credentials and contents without encryption. Use SFTP or an appropriate protected service for real files.

Primary references: [RFC 959](https://www.rfc-editor.org/rfc/rfc959) and [RFC 2428](https://www.rfc-editor.org/rfc/rfc2428).

[Back to Protocols](../README.md)

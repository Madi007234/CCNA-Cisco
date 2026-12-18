# SSH

**SSH** (Secure Shell). [Abbreviation glossary](../../GLOSSARY.md).

**Default:** TCP 22. **Job:** encrypted remote administration or secure channels between a client and a server.

1. The client opens TCP and exchanges SSH version strings with the server.
2. Both sides negotiate cryptographic algorithms, perform key exchange, and establish encrypted transport. The client verifies the server's host key against a trusted fingerprint or its known hosts.
3. The user is authenticated, commonly with a public key or password inside the protected channel.
4. The client opens a channel for a shell or another supported service. Closing one channel need not close the entire SSH connection.

On an assigned switch, use `show ip ssh` to see whether the SSH service is available. Verify the fingerprint through an approved channel before trusting a new host. If a key unexpectedly changes, investigate it rather than accepting the change. [SSH architecture](https://www.rfc-editor.org/rfc/rfc4251).


[Protocol index](../README.md) · [Seven OSI layers](../04-osi-model.md)

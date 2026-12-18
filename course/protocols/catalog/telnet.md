# Telnet

**Default:** TCP 23. **Job:** legacy remote terminal access. Telnet transports terminal data and negotiates options such as echo using control sequences within the same TCP stream.

Unlike SSH, typical Telnet sessions do not encrypt credentials or terminal commands. Do not enable Telnet for real device management or use a real credential in a demonstration. On IOS, review the VTY transport controls and confirm that only SSH is allowed when the lab calls for secure management. For a classroom comparison use a description or a supplied sanitized trace, not live user traffic. [Telnet specification](https://www.rfc-editor.org/rfc/rfc854).

| Behavior | SSH | Typical Telnet |
| --- | --- | --- |
| Transport establishment | TCP | TCP |
| Identity check | Server host key, then user authentication | No equivalent encrypted identity exchange in the basic protocol |
| Terminal data protection | Encrypted and integrity protected | Normally cleartext |
| Use in a managed network | Preferred for administration | Historical comparison |


[Protocol index](../README.md) · [Seven OSI layers](../04-osi-model.md)

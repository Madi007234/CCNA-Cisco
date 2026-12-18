# HTTP

**HTTP** (Hypertext Transfer Protocol). [Abbreviation glossary](../../GLOSSARY.md).

**Conventional port:** TCP 80 for cleartext HTTP/1.1. **Job:** request and response exchange for web resources.

The client sends a method and target, plus headers and possibly a body. The server returns a status, headers, and optionally a body. For example, `GET /index.html` requests a representation and `200 OK` reports success. `404` means the service responded but did not find that resource. A timeout is not the same as an HTTP error status. In an isolated lab compare the HTTP request, TCP state, and DNS result independently. [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110).


[Protocol index](../README.md) · [Seven OSI layers](../04-osi-model.md)

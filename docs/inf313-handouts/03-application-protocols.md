# INF 313 Lecture 03 Companion: Application Protocols

This original handout covers the topic of the instructor's practice lecture. It is not the original slide deck.

## Follow the browser

A host can get its addressing and resolver settings through DHCP. When it opens a hostname, it may query DNS before making an application request. DNS can succeed while a web service is down. Conversely, a valid IP route does not ensure that a name resolves.

| Service | Main purpose | Evidence to look for |
|---|---|---|
| DHCP | Supply network settings | Appropriate address, gateway and DNS resolver |
| DNS | Look up resource records | Expected answer for the requested name |
| HTTP or HTTPS | Exchange web requests and responses | Server status and returned content |
| FTP | Transfer files using separate control and data connections | Successful file listing or transfer in an isolated demo |
| SMTP, IMAP, POP3 | Submit or retrieve mail | Successful lab operation using only invented accounts |

Use encrypted file delivery in real deployments. Avoid copying or publishing real mail addresses, account details or secret values.

## Compare two tests

Set up a local web service and give it an invented DNS name such as `lab.example.test` in the simulator. Compare the browser result using the test address directly and using the hostname. If the address works but the hostname does not, record the configured resolver and inspect the lookup before modifying the router. Next compare the result when the server application is deliberately stopped in your own simulator.

**Exit check:** Identify a test that distinguishes name resolution failure from a server that is not listening.

Further reading: [Application Layer](../../course/itn/15-application-layer.md).

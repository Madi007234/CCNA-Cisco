# IPv4 forwarding lab in JavaScript

[Curriculum](course/README.md) | [Student guide](docs/student-workflow.md)

A router can have several installed prefixes that cover the same destination. This offline exercise asks which one wins. Use Node.js 22 or newer.

```sh
node examples/forwarding/forwarding.mjs examples/forwarding/routes.json 192.0.2.127 192.0.2.128 192.0.2.200 203.0.113.1
node --test examples/forwarding/forwarding.test.mjs
```

Predict the result before running the command. The four destinations use the /24, /25, /32, and /0 routes respectively. The boundary between .127 and .128 matters: .127 does not belong to 192.0.2.128/25.

## Read the code

1. **Parse the address.** Each of the four octets contributes a base-256 digit. The resulting integer is between 0 and 4,294,967,295.
2. **Compile the routes.** A prefix of length `n` covers `2 ** (32 - n)` addresses. The program rejects non-network prefixes with host bits set.
3. **Choose a match.** The program checks installed routes from the longest prefix to the shortest. It returns the first containing the destination, or `null` without a match.

Remove the default route and run the last address again. Explain the difference between selecting a next hop and proving that the next hop is reachable. This model assumes routes are already installed. It does not model administrative distance, protocol metrics, equal-cost paths, or packet forwarding.

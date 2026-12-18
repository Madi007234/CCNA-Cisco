# Plan IPv6 subnets in Go

The input is a canonical IPv6 prefix of /64 or shorter. The second argument is a zero-based decimal subnet index. For a /56, indices 0 through 255 fit. Install Go 1.22 or newer.

```sh
cd examples/go-prefix
go run . 2001:db8:1:ab00::/56 19
go test ./...
```

Expected: `2001:db8:1:ab13::/64`. Nineteen is hexadecimal 13. Try index 256 and explain why it is rejected. The code expands the address into 16 bytes, updates the subnet field in the first 64 bits, and leaves all host bits clear. Compare this experiment with [IPv6 addressing](../../course/itn/12-ipv6-addressing.md).

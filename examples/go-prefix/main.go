package main

import (
	"encoding/binary"
	"fmt"
	"net/netip"
	"os"
	"strconv"
)

// Subnet64 adds a zero-based subnet index to a canonical IPv6 prefix.
func Subnet64(parent netip.Prefix, index uint64) (netip.Prefix, error) {
	if !parent.IsValid() || !parent.Addr().Is6() || parent.Addr().Is4In6() ||
		parent.Bits() > 64 || parent != parent.Masked() {
		return netip.Prefix{}, fmt.Errorf("expected a canonical IPv6 prefix of /64 or shorter")
	}
	if index > (^uint64(0) >> parent.Bits()) {
		return netip.Prefix{}, fmt.Errorf("index does not fit in %s", parent)
	}

	address := parent.Addr().As16()
	binary.BigEndian.PutUint64(address[:8], binary.BigEndian.Uint64(address[:8])|index)
	return netip.PrefixFrom(netip.AddrFrom16(address), 64), nil
}

func main() {
	if len(os.Args) != 3 {
		fmt.Fprintln(os.Stderr, "usage: go run . IPV6_PREFIX SUBNET_INDEX")
		os.Exit(2)
	}
	parent, err := netip.ParsePrefix(os.Args[1])
	index, indexErr := strconv.ParseUint(os.Args[2], 10, 64)
	if err != nil || indexErr != nil {
		fmt.Fprintln(os.Stderr, "invalid IPv6 prefix or decimal subnet index")
		os.Exit(2)
	}
	result, err := Subnet64(parent, index)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}
	fmt.Println(result)
}

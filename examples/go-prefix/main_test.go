package main

import (
	"net/netip"
	"testing"
)

func TestSubnetBoundaries(t *testing.T) {
	for _, tc := range []struct {
		parent string
		index  uint64
		want   string
	}{
		{"2001:db8:1::/48", 0, "2001:db8:1::/64"},
		{"2001:db8:1::/48", 65535, "2001:db8:1:ffff::/64"},
		{"2001:db8:1:ab00::/56", 19, "2001:db8:1:ab13::/64"},
		{"2001:db8:1:ab01::/64", 0, "2001:db8:1:ab01::/64"},
		{"::/0", ^uint64(0), "ffff:ffff:ffff:ffff::/64"},
	} {
		p := netip.MustParsePrefix(tc.parent)
		got, err := Subnet64(p, tc.index)
		if err != nil || got.String() != tc.want || !p.Contains(got.Addr()) {
			t.Errorf("(%s, %d) got %v, %v, want %s", p, tc.index, got, err, tc.want)
		}
	}
}

func TestRejectInvalidPlans(t *testing.T) {
	for _, tc := range []struct {
		prefix string
		index  uint64
	}{
		{"192.0.2.0/24", 0}, {"2001:db8::1/64", 0},
		{"2001:db8::/65", 0}, {"2001:db8::/56", 256},
		{"2001:db8::/64", 1},
	} {
		if _, err := Subnet64(netip.MustParsePrefix(tc.prefix), tc.index); err == nil {
			t.Errorf("wanted to reject %s with index %d", tc.prefix, tc.index)
		}
	}
}

import unittest
from toolkit import route, tcp, dhcp

class ProtocolTests(unittest.TestCase):
    def test_longest_match(self):
        self.assertEqual(route("192.0.2.4", ["0.0.0.0/0", "192.0.2.0/24", "192.0.2.0/26"]),
                         "192.0.2.0/26")

    def test_family_and_miss(self):
        self.assertIsNone(route("2001:db8::1", ["0.0.0.0/0", "2001:db8:1::/48"]))

    def test_segmentation(self):
        self.assertEqual(tcp(1500, 20, 20, 3000),
                         {"max_payload_bytes": 1460, "segments": 3,
                          "final_payload_bytes": 80, "total_ip_bytes": 3120})

    def test_exact_multiple_and_empty(self):
        self.assertEqual(tcp(1500, 20, 20, 1460)["final_payload_bytes"], 1460)
        self.assertEqual(tcp(1500, 20, 20, 0)["segments"], 0)
        with self.assertRaises(ValueError):
            tcp(40, 20, 20, 1)

    def test_discover_to_bound(self):
        self.assertEqual(dhcp(["discover", "offer", "request", "ack"]), "BOUND")
        self.assertEqual(dhcp(["discover", "offer", "request", "nak", "discover"]), "SELECTING")

    def test_invalid_order(self):
        with self.assertRaises(ValueError):
            dhcp(["offer"])

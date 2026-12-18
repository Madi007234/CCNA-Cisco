import unittest
from ccna.ios import Config, parse

class IOSTest(unittest.TestCase):
    def test_modes_and_prompts(self):
        cfg = Config()
        self.assertIn("enable", cfg.line("conf t"))
        cfg.line("enable")
        cfg.line("configure terminal")
        cfg.line("interface Gi0/1")
        self.assertEqual(cfg.prompt, "lab(config-if)#")
        cfg.line("no shutdown")
        cfg.line("exit")
        self.assertEqual(cfg.prompt, "lab(config)#")
        cfg.line("hostname SW2")
        self.assertTrue(cfg.has("global","hostname SW2"))
        self.assertTrue(cfg.has("interface GigabitEthernet0/1","no shutdown"))

    def test_wrong_port_does_not_score(self):
        cfg = parse("interface Gi0/2\n ip address 192.0.2.10 255.255.255.0\n")
        self.assertFalse(cfg.has("interface Gi0/1","ip address 192.0.2.10 255.255.255.0"))

    def test_removal_and_replacement(self):
        cfg = parse("hostname R1\nhostname R2\ninterface gi0/0\nno shutdown\nshutdown\n"
                    "ip address 192.0.2.1 255.255.255.0\nip address 192.0.2.2 255.255.255.0\n")
        self.assertFalse(cfg.has("global","hostname R1"))
        self.assertTrue(cfg.has("global","hostname R2"))
        self.assertFalse(cfg.has("interface gi0/0","no shutdown"))
        self.assertFalse(cfg.has("interface gi0/0","ip address 192.0.2.1 255.255.255.0"))

    def test_numbered_acl_order(self):
        cfg = parse("ip access-list extended TEST\n 20 permit ip any any\n 10 deny tcp any any eq 80")
        mode = "ip access-list extended TEST"
        self.assertTrue(cfg.has(mode,"deny tcp any any eq 80"))
        self.assertTrue(cfg.before(mode,"deny tcp any any eq 80","permit ip any any"))
        self.assertFalse(cfg.before(mode,"permit ip any any","deny tcp any any eq 80"))

    def test_negation_with_comment(self):
        cfg = parse("! hostname IGNORE\nip route 192.0.2.0 255.255.255.0 198.51.100.1\n"
                    "no ip route 192.0.2.0 255.255.255.0 198.51.100.1\n")
        self.assertFalse(cfg.has("global","hostname IGNORE"))
        self.assertFalse(cfg.has("global","ip route 192.0.2.0 255.255.255.0 198.51.100.1"))

    def test_crlf_shell_and_secret_not_saved(self):
        cfg = parse("R1#conf t\r\nR1(config)#hostname Router1\r\nR1(config)#enable secret example\r\n"
                    "R1(config)#echo hello\r\n")
        self.assertTrue(cfg.has("global","hostname Router1"))
        self.assertNotIn("example",cfg.render())
        self.assertEqual(len(cfg.issues),2)
        self.assertTrue(parse(cfg.render()).has("global","hostname Router1"))

    def test_non_ascii_controls_not_echoed(self):
        cfg = parse("interface Gi0/1\n description invalid"+"\x1b"+"control")
        self.assertEqual(len(cfg.issues),1)
        self.assertNotIn("\x1b",cfg.render())

    def test_explicit_domain_alias(self):
        cfg=parse("ip domain name training.example")
        self.assertTrue(cfg.has("global","ip domain-name training.example"))

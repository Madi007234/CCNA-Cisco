"""Small, deterministic model for training configs. Never executes IOS commands."""
from __future__ import annotations

import re
from collections import defaultdict

MAX_BYTES = 256 * 1024
MODE = re.compile(
    r"(?:interface [a-z][a-z0-9./-]*|router (?:ospf(?:v3)?|eigrp|bgp) [a-z0-9_-]+|"
    r"line (?:vty|console|aux) \d+(?: \d+)?|vlan \d+|"
    r"(?:ip|ipv6) access-list (?:standard |extended )?[a-z0-9_-]+|"
    r"ip dhcp pool [a-z0-9_-]+)", re.I
)
PROMPT = re.compile(r"^[A-Za-z0-9_.-]{1,40}(?:\(config[^)]{0,30}\))?[#>]\s*")
NO_STATE = {"no shutdown", "no switchport", "no ip domain-lookup", "no ip domain lookup",
            "no service password-encryption", "no ip http server", "no ip http secure-server"}
GLOBAL = (
    "hostname ", "ip domain", "ip domain-name", "ipv6 unicast-routing", "ip default-gateway ", "ip route ",
    "ipv6 route ", "spanning-tree ", "service password-encryption", "ip ssh ",
    "ip access-list ", "access-list ", "aaa ", "ip nat ", "ip dhcp excluded-address ",
    "logging ", "ntp ", "clock timezone ", "ip http server", "ip http secure-server"
)
LOCAL = {
    "interface": ("description ", "ip address ", "ipv6 address ", "shutdown", "switchport",
                  "encapsulation ", "channel-group ", "channel-protocol ", "spanning-tree ",
                  "ip access-group ", "ipv6 traffic-filter ", "no switchport", "duplex ", "speed ",
                  "ip helper-address ", "ip nat ", "standby ", "ip ospf ", "ipv6 ospf "),
    "router": ("network ", "router-id ", "passive-interface ", "default-information originate",
               "auto-summary", "version ", "redistribute ", "neighbor "),
    "line": ("transport input ", "login", "exec-timeout ", "logging synchronous", "access-class "),
    "vlan": ("name ",),
    "acl": ("permit ", "deny ", "remark "),
    "pool": ("network ", "default-router ", "dns-server ", "domain-name ", "lease "),
}
SINGLE = ("hostname", "description", "ip default-gateway", "ip address", "name",
          "router-id", "switchport mode", "switchport access vlan", "switchport trunk native vlan",
          "switchport trunk allowed vlan", "transport input", "exec-timeout", "channel-group",
          "encapsulation", "ip ssh version", "default-router", "dns-server", "network-mask",
          "duplex", "speed")
SECRETS = re.compile(r"^(?:enable (?:secret|password)|username .*\b(?:secret|password)|password|"
                     r"snmp-server community|.*authentication-key)\b")

def acl_body(text: str) -> str:
    return re.sub(r"^\d+ ", "", text)

def norm(text: str) -> str:
    """Normalize case and horizontal whitespace. Never expands abbreviations."""
    value = " ".join(text.strip().lower().split())
    value = re.sub(r"^ip domain name ", "ip domain-name ", value)
    if value.startswith("int "):
        value = "interface " + value[4:]
    if value.startswith("interface "):
        value = re.sub(r"^interface (gi|g|fa|f|eth|po|vl)(?=\d)",
                       lambda m: "interface " + {"gi":"gigabitethernet","g":"gigabitethernet",
                       "fa":"fastethernet","f":"fastethernet","eth":"ethernet","po":"port-channel",
                       "vl":"vlan"}[m[1]], value)
    return value

def submode(mode: str) -> str:
    if "access-list" in mode:
        return "acl"
    if mode.startswith("ip dhcp pool "):
        return "pool"
    return mode.split(" ",1)[0]

def allowed(mode: str, value: str) -> bool:
    candidate = value[3:] if value.startswith("no ") else value
    if mode == "global" and value.startswith("no ") and MODE.fullmatch(candidate):
        return True
    if submode(mode) == "acl":
        candidate = acl_body(candidate)
    pairs = GLOBAL if mode == "global" else LOCAL.get(submode(mode), ())
    return (value in NO_STATE or
            any(candidate == p.rstrip() or candidate.startswith(p.rstrip() + " ") for p in pairs))

class Config:
    def __init__(self) -> None:
        self.sections: dict[str, list[str]] = defaultdict(list)
        self.mode = "global"
        self.level = ">"
        self.issues: list[tuple[int,str]] = []

    def _update(self, value: str) -> None:
        if value.startswith("no ") and MODE.fullmatch(value[3:]) and self.mode == "global":
            self.sections.pop(value[3:], None)
            return
        active = self.sections[self.mode]
        def discard(base: str) -> None:
            active[:] = [line for line in active if line != base and not line.startswith(base+" ")]
        if value.startswith("no "):
            discard(value[3:])
            if value not in NO_STATE:
                return
        else:
            discard("no " + value)
        if value == "login local":
            discard("login")
        if value == "login":
            discard("login local")
        if submode(self.mode) == "acl" and (seq := re.match(r"^(\d+) ", value)):
            discard(seq[1])
        for prefix in SINGLE:
            if value.startswith(prefix+" "):
                discard(prefix)
                break
        if value not in active:
            active.append(value)

    def line(self, raw: str, *, batch: bool = False) -> str:
        if any(ord(c) < 32 and c != "\t" or ord(c) == 127 for c in raw):
            return "% Управляющий символ в команде."
        s = PROMPT.sub("", raw.strip())
        if not s:
            return ""
        if s.startswith("!"):
            self.mode = "global"
            return ""
        v = norm(s)
        if v == "enable":
            self.level = "#"
            return ""
        if v in {"configure terminal", "conf t"}:
            if self.level == ">" and not batch:
                return "% Сначала введи enable."
            self.level, self.mode = "config", "global"
            return ""
        if v == "end":
            self.level, self.mode = "#", "global"
            return ""
        if v == "exit":
            if self.level == "config" and self.mode == "global":
                self.level = "#"
            self.mode = "global"
            return ""
        if v in {"show running-config", "show run", "do show running-config", "do show run"}:
            return self.render()
        if v in {"write memory", "copy running-config startup-config"}:
            return "В тренажёре используй :save, чтобы записать .cfg."
        if v.startswith(("show ", "do show ", "ping ", "traceroute ")):
            return "% Эта проверка выполняется в Packet Tracer."
        if v in {"?", "help"}:
            return "enable, configure terminal, exit, end, show running-config. Команды вводи целиком."
        if SECRETS.search(v):
            return "% Не вводи пароли и ключи в учебный файл."
        if not batch and self.level != "config":
            return "% Открой режим конфигурации: enable, затем configure terminal."
        if MODE.fullmatch(v):
            self.level, self.mode = "config", v
            self.sections.setdefault(v, [])
            return ""
        if not allowed(self.mode, v):
            return "% Команда неизвестна в этом режиме или не поддерживается тренажёром."
        self._update(v)
        return ""

    def has(self, mode: str, command: str) -> bool:
        key, value = norm(mode), norm(command)
        if value.startswith("no ") and MODE.fullmatch(value[3:]) and key == "global":
            return value[3:] not in self.sections
        if submode(key) == "acl":
            value = acl_body(value)
        return value in self.active(key)

    def active(self, mode: str) -> list[str]:
        key = norm(mode)
        lines = self.sections.get(key, [])
        if submode(key) != "acl":
            return lines
        # If the export supplies sequence numbers for all ACEs, IOS evaluates
        # the rules in numeric order rather than the pasted order.
        if lines and all(re.match(r"^\d+ ", line) for line in lines):
            lines = sorted(lines, key=lambda line: int(line.split()[0]))
        return [acl_body(line) for line in lines]

    def before(self, mode: str, left: str, right: str) -> bool:
        active = self.active(mode)
        lhs, rhs = norm(left), norm(right)
        if submode(norm(mode)) == "acl":
            lhs, rhs = acl_body(lhs), acl_body(rhs)
        return lhs in active and rhs in active and active.index(lhs) < active.index(rhs)

    def render(self) -> str:
        out = list(self.sections.get("global", []))
        for name, commands in self.sections.items():
            if name != "global":
                out += ["!", name, *(" " + command for command in commands)]
        return "\n".join([*out, "!", "end", ""])

    @property
    def prompt(self) -> str:
        if self.level != "config":
            return "lab" + self.level
        suffix = {"global":"", "interface":"-if", "router":"-router", "vlan":"-vlan",
                  "line":"-line", "pool":"-dhcp", "acl":"-acl"}[submode(self.mode)]
        return "lab(config" + suffix + ")#"

def parse(text: str) -> Config:
    if len(text.encode("utf-8")) > MAX_BYTES:
        raise ValueError("Файл больше 256 КиБ.")
    config = Config()
    for number, raw in enumerate(text.splitlines(), 1):
        s = PROMPT.sub("", raw.strip())
        if not s or s.lower() in {"building configuration...", "current configuration:"} or s.lower().startswith("current configuration : "):
            continue
        # IOS running-config leaves top level commands unindented. A pasted CLI
        # transcript may not have indentation, so only recognized globals reset it.
        if raw and not raw[0].isspace() and not PROMPT.match(raw) and config.mode != "global":
            v = norm(raw)
            if allowed("global", v) and not allowed(config.mode, v):
                config.mode = "global"
        result = config.line(raw, batch=True)
        if result.startswith("%"):
            config.issues.append((number,result[2:]))
    return config

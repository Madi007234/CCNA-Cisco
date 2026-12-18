"""Deterministic, offline protocol demonstrations."""
import argparse
import ipaddress
import json

def route(destination, prefixes):
    target = ipaddress.ip_address(destination)
    matches = []
    for prefix in prefixes:
        network = ipaddress.ip_network(prefix)
        if target.version == network.version and target in network:
            matches.append(network)
    return str(max(matches, key=lambda item: item.prefixlen)) if matches else None

def tcp(mtu, ip_header, tcp_header, data):
    payload = mtu - ip_header - tcp_header
    if min(ip_header, tcp_header, data) < 0 or payload <= 0:
        raise ValueError("Sizes must be nonnegative and MTU must exceed both headers combined.")
    segments = (data + payload - 1) // payload
    return {"max_payload_bytes": payload, "segments": segments,
            "final_payload_bytes": data % payload or (payload if segments else 0),
            "total_ip_bytes": data + segments * (ip_header + tcp_header)}

def dhcp(messages):
    sequence = ("DISCOVER", "OFFER", "REQUEST", "ACK")
    states = ("INIT", "SELECTING", "OFFER_RECEIVED", "REQUESTING", "BOUND")
    step = 0
    for message in messages:
        event = message.upper()
        if step == 3 and event == "NAK":
            step = 0
        elif step < len(sequence) and sequence[step] == event:
            step += 1
        else:
            raise ValueError(f"{event} is not expected in {states[step]}.")
    return states[step]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    r = commands.add_parser("route"); r.add_argument("destination"); r.add_argument("prefixes", nargs="+")
    t = commands.add_parser("tcp")
    for field in ("mtu", "ip_header", "tcp_header", "data"):
        t.add_argument(field, type=int)
    d = commands.add_parser("dhcp"); d.add_argument("messages", nargs="+")
    args = parser.parse_args()
    try:
        if args.command == "route":
            output = {"selected_prefix": route(args.destination, args.prefixes)}
        elif args.command == "tcp":
            output = tcp(args.mtu, args.ip_header, args.tcp_header, args.data)
        else:
            output = {"state": dhcp(args.messages)}
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(output, sort_keys=True))

if __name__ == "__main__":
    main()

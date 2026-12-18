# 06. Data Link Layer

## Learning objectives

- Explain why the data link layer puts data in frames.
- Distinguish the roles of Logical Link Control (LLC) and Media Access Control (MAC).
- Distinguish a physical topology from the logical path a frame follows.

## Worked example

A computer creates an IP packet for another computer. On an Ethernet link, that packet is carried inside a frame. The frame's header contains source and destination MAC addresses. The Frame Check Sequence (FCS) at the end helps the receiving interface detect corruption. An FCS does not correct bits or guarantee delivery. A frame with an invalid FCS is normally discarded.

In the classroom model, LLC connects the data link layer with higher-layer protocols. MAC handles data-link addressing and access to the medium. In an Ethernet II frame, EtherType identifies the protocol carried in the payload. It is not a MAC address or a physical port number.

Switched Ethernet operating in full duplex lets both ends of a link send at the same time. Devices sharing a Wi-Fi channel contend for access to the radio medium. An office can have a physical star topology because all its cables meet at a switch. For a known unicast exchange, however, the frames only travel on the ports needed to reach the destination.

## Hands-on practice

1. Connect two PCs to a switch. Assign 192.168.46.10/24 and 192.168.46.20/24.
2. In Simulation, select the ARP and ICMP filters. Run a ping between the PCs. Open the PDU information and find the IP addresses separately from the MAC addresses.
3. Find an ARP Request sent to the broadcast destination MAC `ff:ff:ff:ff:ff:ff`. Next find an ICMP Echo Request with a unicast destination MAC.
4. Add a router and a third PC in a separate subnet. On paper, show where the router removes the incoming data-link header and builds a new one for the outgoing link. Module 08 walks through the configuration for an inter-subnet ping.
5. On both links, label the source and destination MAC addresses separately from the end-to-end IP addresses.

## Verify and troubleshoot

If ARP does not appear in Simulation, the device may already know the destination MAC. Check its cache, or try a new peer. If traffic cannot cross even a local link, inspect port status and VLAN membership before troubleshooting IP routes. Packet Tracer does not display every detail of the physical Ethernet frame. An FCS missing from a PDU view is not evidence that Ethernet does not use one.

## Self-check

1. Which interface checks the FCS? The interface receiving the frame.
2. Does a router preserve the incoming data-link header to the final destination? No. It prepares a frame for the next link.
3. Does a physical star mean every frame is sent to every port? No. The switch forwards a known unicast to its matching port.

# 04. Physical Layer

## Learning objectives

- Explain how the physical layer carries bits over copper, fiber, and radio.
- Distinguish bandwidth, throughput, and goodput.
- Start a connectivity investigation with physical-layer observations.

## Worked example

In a workshop, a PC connects to a switch over copper Ethernet. Between buildings, choose suitable fiber and transceivers by checking the standard and distance, not just the connector shape. Use Wi-Fi for mobile devices. Wireless clients share the radio medium, so interference and other active clients can affect the speed you observe.

Bandwidth here means the nominal capacity of the link. Throughput is the rate achieved in practice. Goodput counts only useful application data. If an 80 MB file takes 10 seconds to transfer, the goodput is 8 MB/s or 64 Mb/s in decimal units. The Ethernet port did not necessarily negotiate its physical speed down to 64 Mb/s.

Full duplex lets both ends of a point-to-point link send and receive at the same time. A duplex mismatch or a damaged cable can reduce performance and increase error counters. Similar symptoms can have different causes, so change one factor at a time and compare the results.

## Hands-on practice

1. Connect PC-A to a 2960 switch using a copper straight-through cable. Record the port names. Configure unique IP addresses for PC-A and PC-B in the same LAN.
2. Run a ping. If PC-A uses Fa0/1, run `show interfaces fastEthernet 0/1` and find the state, speed, and duplex settings.
3. Unplug PC-A's cable and repeat the interface check. Reconnect it to the same port and wait for the link to come back.
4. Choose an appropriate medium for a PC 8 meters from a switch and a link between buildings 600 meters apart. For the longer link, name the information you would need before choosing fiber.
5. Calculate the goodput for a 60 MB file transferred in 12 seconds, in both bytes and bits per second.

## Verify and troubleshoot

No link indication generally calls for a check of the cable, the port, and the device at the other end. Substitute one known-good cable or port first without changing other conditions. If the link is up, check the subnet mask and VLAN before declaring that a ping failure is physical. Packet Tracer has limits on real CRC counters and throughput measurements. Missing counters in a simulation are not evidence that a real link is healthy.

## Self-check

1. What is the goodput in the exercise? 5 MB/s or 40 Mb/s.
2. Are two transceivers interchangeable just because the connectors look alike? No. Check the fiber type, standard, wavelength, compatibility, and supported distance.
3. Does a link light confirm that an HTTP server is available? No. It only reports on the local physical connection.

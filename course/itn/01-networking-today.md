# 01. Networking Today

## Learning objectives

- Identify end devices, intermediary devices, and network media.
- Explain where a LAN ends and why a network needs a router.
- Describe observable signs of fault tolerance, scalability, quality of service, and security.

## Worked example

A media studio needs two workstations, a file server, and a connection to an external network. Connect the two PCs and the server to a switch. The switch forwards Ethernet frames within the LAN. Connect a router to the switch and to the external link. The router forwards IP packets between networks. The Ethernet cable carries signals. The file server is an end device, even though it serves many clients.

| Component | Role in the example |
| --- | --- |
| PC-A, PC-B, and the file server | End devices that create or receive data |
| Switch-1 | Forwards Ethernet frames within the LAN |
| Router-1 | Connects the LAN to another network |
| Ethernet cable | Carries signals between neighboring ports |

A physical diagram answers, "Which ports and cables connect these devices?" A logical diagram answers, "Which network does each device belong to, and how does it reach another network?" In a small LAN the diagrams may look similar, but they describe different things.

Consider four design properties in this studio. Fault tolerance means one failed path does not necessarily stop communication if a correctly configured backup path exists. Scalability describes how easily you can add users without rebuilding the network. Quality of service (QoS) prioritizes traffic during congestion, but does not make a link faster. Security limits access and protects data. An extra cable does not provide fault tolerance by itself. Parallel Layer 2 links without loop prevention can disrupt the network.

## How it works

```mermaid
flowchart LR
    A["PC-A"] --> S["LAN switch"]
    B["PC-B"] --> S
    S --> F["File server"]
    S --> R["Default gateway"]
    R --> X["External network"]
```

1. When PC-A needs the local file server, it first uses its IP address and subnet mask to decide whether the server is on-link. It can then send the frame through the LAN without visiting the router.
2. When PC-A needs an off-link address, it sends the frame to the router's LAN interface. The router picks the next link. Without a gateway or an applicable route, the same PC can use the local server but cannot reach that external destination.
3. One cable failure can isolate PC-B without affecting PC-A. To see why, mark the incoming and outgoing switch ports used by each exchange on the diagram. Each arrow shows an available path, not a direction in which a cable can carry traffic.

## Hands-on practice

1. Add two PCs, a 2960 switch, and a router in Cisco Packet Tracer.
2. Connect both PCs to the switch. Connect the router to a separate switch port. The router interface can stay shut down, since it is not needed for communication between the PCs.
3. Give PC-A address 192.168.31.11 and PC-B address 192.168.31.12. Use mask 255.255.255.0 on both. Leave their Default Gateway fields blank for now.
4. Draw a port map and label the LAN links. Run `ping 192.168.31.12` from PC-A.
5. Unplug only PC-B's cable, repeat the test, and explain why the result changes.

## Verify and troubleshoot

If the first test fails, check the link indicators and cable. After making a connection, give the switch port time to reach its forwarding state. Then check the addresses and masks on both PCs. The first ping may time out while a host learns the destination MAC address. Repeat the test before assuming a persistent fault.

## Self-check

1. Does traffic between two PCs in the same subnet on one switch need a router? No, as long as their ports are in the same logical network.
2. Can QoS help when a cable is unplugged? No. It changes how existing traffic is handled, but cannot restore the link.
3. What changes if you move the server to another IP network? Add routing between the networks and configure the correct default gateways on the end devices.

# 03. Protocols and Models

[Full seven-layer OSI map](../protocols/04-osi-model.md) · [Individual protocol pages](../protocols/README.md)


## Learning objectives

- Map the responsibilities of the OSI and TCP/IP models to fields you can observe.
- Trace encapsulation and decapsulation for a simple client-server exchange.
- Distinguish an Ethernet frame, an IP packet, and transport-layer data.

## Worked example

PC-A opens a page on the web server at 192.168.43.20 over HTTP. If you enter a hostname, the client may first use DNS. Here the address is already known, so name resolution is not required for the request.

| Step | What is added or used |
| --- | --- |
| Application | HTTP creates a request for the page |
| Transport | TCP uses destination port 80 for plain HTTP |
| Network | IP carries source and destination IP addresses |
| Data Link | Ethernet supplies MAC addresses for this link |
| Physical | The medium carries the bits as signals |

When a router forwards the packet, it builds a new Ethernet header for the next link. In normal routing without NAT, the destination IP remains the address of the final server. The IPv4 TTL changes, so it would be incorrect to say that the IP header is unchanged. At the server, the layers process the received data in reverse order.

OSI has seven layers. The TCP/IP model is often shown with four: Application, Transport, Internet, and Network Access. The models describe responsibilities, not two different wire formats. For example, the OSI Physical and Data Link layers usually fall under TCP/IP Network Access.

## How it works

```mermaid
flowchart LR
    H["HTTP request"] --> T["TCP segment"]
    T --> I["IP packet"]
    I --> E["Ethernet frame"]
    E --> P["Bits on the link"]
```

1. Find the HTTP exchange in Simulation. An HTTP request is application data carried inside a TCP segment, not a separate Ethernet frame that skips the transport layer. The TCP segment is the payload of the IP packet.
2. In the outbound PDU, account for each kind of address. The destination MAC identifies the receiver on this link, the destination IP identifies the final host, and the destination TCP port identifies the service at that host.
3. If you inspect the corresponding response, expect the client and server IPs and ports to reverse roles. Compare request and response rather than treating every packet with a port 80 field as a client request.

## Hands-on practice

1. Connect a PC and a server to a switch. Assign 192.168.43.10/24 and 192.168.43.20/24, respectively.
2. Enable HTTP in the server's Services tab. Switch Packet Tracer to Simulation and show ARP, TCP, and HTTP events.
3. From the PC, open `http://192.168.43.20`. Use Capture/Forward to find the ARP exchange, TCP setup, and HTTP request.
4. Open PDU Information for one HTTP request. Record the destination MAC, destination IP, destination port, and application protocol. Identify which field helps the receiving host pass data to the intended service.
5. Disable HTTP on the server without changing its IP address. Compare ping results with what happens when you try to open the page.

## Verify and troubleshoot

A successful ping confirms that ICMP works on that path. It does not confirm that an HTTP service is listening. If ping works but the page does not load, check that HTTP is enabled and inspect the address and protocol in the browser. If you cannot see TCP or ARP in Simulation, check the event filters. A missing ARP event may simply mean the host already knows the MAC address.

## Self-check

1. Does a new destination MAC after a router mean the final server has changed? No. It identifies the next hop for the current link.
2. Which layer uses TCP port numbers? Transport.
3. Why does opening a URL test more than ping? It also depends on a transport connection and an application response.

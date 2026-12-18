# 03. WAN and branch connectivity

## How it works

```mermaid
flowchart LR
  A["Router A"] --> B["Serial clocking"]
  B --> C["Matching HDLC or PPP"]
  C --> D["Router B"]
  D --> E["IP reachability check"]
```

Start with the physical link. Identify the DCE end and check whether your training model needs a configured clock rate. Then select the same data-link encapsulation at both ends. With PPP, the peers use LCP to set up the link and IPCP to negotiate IPv4 parameters. Only after the link is up can the routers exchange usable IPv4 traffic over their shared subnet.

Capture both the interface status and the displayed encapsulation before and after changing the setting. The ping is a final reachability check, not evidence by itself that a particular encapsulation is active. If the physical layer is up but the line protocol is down, check clocking and encapsulation before changing the IP addressing.

For a branch design, separate the service handoff from routing and protection. A provider may deliver Ethernet or separate customer routes. If protected traffic is a requirement, verify the security mechanism and its status independently of whether the traffic can reach the other site.

## Serial link: compare Cisco HDLC and PPP

This legacy exercise requires a simulator with suitable serial modules. Two Ethernet interfaces do not substitute for the serial link. Use two lab routers, a DCE/DTE serial connection and addresses 10.70.0.1/30 and 10.70.0.2/30. Verify serial interface names on your image. Use show controllers serial 0/0/0 to identify the DCE end. If the simulator does not support suitable modules, review the configurations and explain the expected results without claiming you ran the exercise.

On each end:

~~~text
interface serial 0/0/0
 ip address <THIS-DEVICE-IP> 255.255.255.252
 encapsulation hdlc
 no shutdown
~~~

On the DCE end, if the lab link requires local clocking:

~~~text
interface serial 0/0/0
 clock rate 64000
~~~

1. Run show interfaces serial 0/0/0 and record status, encapsulation and the result of pinging the peer from both ends.
2. Set encapsulation ppp on both ends, keeping the IP addresses and masks. Repeat the checks. PPP uses LCP to negotiate link parameters and IPCP for IPv4.
3. If the link stays down, check interfaces, cabling and clocking first, then matching encapsulation and IP settings. Simulator ping times do not establish real WAN performance.

The example compares serial encapsulations. It is not a recommendation to deploy a serial connection in a new office.

## Compare WAN service options

| Option | What the customer sees | What to verify |
| --- | --- | --- |
| Frame Relay, legacy | A PVC identified by a locally significant DLCI | Match DLCIs to each end from the diagram. Do not treat them as global IDs |
| Metro Ethernet | Ethernet service between sites | Service topology, VLAN handoff, MTU and provider/customer responsibilities |
| MPLS L3VPN | IP routing between customer edge and provider | Accepted prefixes, separation of VRFs and connectivity to the required branches |
| IPsec over the Internet | Protected traffic between configured peers | Access policy, MTU, key management and tunnel state on authorized equipment |

An MPLS L3VPN separates routes. Encryption is a separate requirement. GRE encapsulates packets but does not encrypt them. You can combine GRE with IPsec for protection. DMVPN uses mGRE and NHRP to connect multiple sites. When deployed with IPsec, protection depends on the defined policy. The word VPN alone does not guarantee encryption.

## Ten-minute design exercise

Two branches use 10.70.10.0/24 and 10.70.20.0/24. Reserve 10.70.255.0/30 for the lab transit diagram. Choose between an Ethernet service and site-to-site IPsec when both branches already have Internet access and their inter-site traffic must be encrypted.

Submit a diagram, allowed networks, the return route, expected behavior under failure and a verification plan. For a VPN, ping alone does not prove protection. On authorized equipment, IKE/IPsec status and protected-traffic counters complement the end-host test. GRE, IPsec and MPLS capabilities vary across Packet Tracer models and versions. Where features are unavailable, submit a design and expected checks rather than a fabricated status.

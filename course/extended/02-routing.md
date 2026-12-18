# 02. OSPFv2, HSRP, IPv4 ACLs and QoS

## How it works

```mermaid
flowchart LR
  A["PC-A"] --> B["R1 ingress ACL"]
  B --> C["R1 forwarding lookup"]
  C --> D["Transit link"]
  D --> E["R2 and server LAN"]
```

The PC sends traffic for the remote LAN to its default gateway. Before this can work, the routers use OSPF Hellos to discover each other and form an adjacency. They exchange routing information and install destinations that can be reached through the neighbor. In Exercise A, R1 should learn the server LAN via R2, and R2 should learn the client LAN via R1. A FULL adjacency confirms the control-plane relationship, while a route lookup and a two-way host test confirm what the routers can forward.

Exercise B uses a different topology. HSRP gives the client one virtual gateway address and moves the Active role when needed. It does not give either router a route to a remote network. Observe both the role change and the ability to reach the virtual address.

In Exercise C, the ingress ACL tests packet fields in rule order. A request allowed by the ACL still needs a matching route, a working return path and a listening server. Compare the two client results rather than relying on ping to prove TCP access. For the separate QoS test, counters can confirm classification and a capture can confirm marking. Neither guarantees improved latency.

Use separate copies where indicated. Keep the addressing and interface state of the exercises separate.

## Exercise A. OSPFv2 and route verification

| Device | G0/0 toward the other router | G0/1 toward its LAN |
| --- | --- | --- |
| R1 | 10.50.0.1/30 | 10.50.10.1/24 |
| R2 | 10.50.0.2/30 | 10.50.20.1/24 |

PC-A is 10.50.10.10/24 with gateway 10.50.10.1. The server is 10.50.20.20/24 with gateway 10.50.20.1. Set ip address and no shutdown on the router interfaces. Ping between the two G0/0 interfaces before configuring OSPF. There should be no other route between the LANs in this exercise.

On R1:

~~~text
router ospf 10
 router-id 1.1.1.1
 passive-interface default
 no passive-interface g0/0
 network 10.50.0.0 0.0.0.3 area 0
 network 10.50.10.0 0.0.0.255 area 0
~~~

On R2:

~~~text
router ospf 10
 router-id 2.2.2.2
 passive-interface default
 no passive-interface g0/0
 network 10.50.0.0 0.0.0.3 area 0
 network 10.50.20.0 0.0.0.255 area 0
~~~

1. Run show ip ospf neighbor on both routers. Expect FULL for this pair. Ethernet uses the broadcast network type by default, so the neighbors elect a DR and BDR. For comparison, if supported, configure ip ospf network point-to-point on G0/0 at both ends. The point-to-point link does not require a DR or BDR.
2. Run show ip route ospf on R1. Expect an O route for 10.50.20.0/24 via 10.50.0.2. R2 should have the corresponding return route.
3. Ping the server from PC-A. If adjacency fails, check the physical link, addressing, area, timers, network type, unique router IDs and passive interfaces. If routes are present but ping fails, check the return route and end-host gateways.

EIGRP and eBGP are optional extensions. EIGRP exchanges routes inside a routing domain. eBGP exchanges routes between autonomous systems and uses policy, not just physical path length. Neither is an explicit standalone objective in the published CCNA v1.1 and v2.0 outlines. Do not substitute either for OSPFv2 when preparing.

## Exercise B. HSRP on a single LAN

In a separate copy, connect R1, R2 and the PC to one Layer 2 switch. R1 G0/0 is 10.60.10.2/24, R2 G0/0 is 10.60.10.3/24 and the PC is 10.60.10.10/24. Set the client gateway to shared virtual IP 10.60.10.1.

On R1:

~~~text
interface g0/0
 ip address 10.60.10.2 255.255.255.0
 standby 10 ip 10.60.10.1
 standby 10 priority 110
 standby 10 preempt
 no shutdown
~~~

On R2:

~~~text
interface g0/0
 ip address 10.60.10.3 255.255.255.0
 standby 10 ip 10.60.10.1
 standby 10 priority 100
 standby 10 preempt
 no shutdown
~~~

Use show standby brief and ping 10.60.10.1. Expect R1 Active and R2 Standby. Shut down R1 G0/0, wait for the transition, check R2 and repeat the ping. Restore the port. R1 can resume the Active role because it has higher priority and preempt enabled. This verifies first-hop redundancy only. To test connectivity beyond the LAN, both routers need working upstream routes. HSRP does not create those routes.

## Exercise C. ACLs and QoS on topology A

Enable HTTP only on the lab server at 10.50.20.20. Before applying the ACL, use two clients, 10.50.10.10 and 10.50.10.11, to open http://10.50.20.20 and record the baseline. Apply this IPv4 ACL inbound on the interface facing the left LAN:

~~~text
ip access-list extended LAB-WEB
 permit tcp host 10.50.10.10 host 10.50.20.20 eq 80
 deny ip 10.50.10.0 0.0.0.255 host 10.50.20.20
 permit ip any any
interface g0/1
 ip access-group LAB-WEB in
~~~

The first match decides the outcome. The final permit ip any any leaves other traffic unchanged. Without it, the implicit deny would apply. Repeat the browser test: .10 should reach the page and .11 should not. A ping from .10 to the server does not test TCP port 80, and this policy also blocks that ping. Record show access-lists LAB-WEB before and after. Where counters are unavailable, save the two observed client results.

QoS changes how traffic is handled. It does not replace access control. Classification identifies a traffic class, marking sets a label, and queueing determines service order. Policing meters traffic and can drop or remark excess packets. Shaping queues traffic to smooth the sending rate. A DSCP marking alone does not guarantee delay.

On an image with MQC support, mark a controlled ICMP flow to demonstrate classification on R1 G0/1 inbound. Remove LAB-WEB first or ping a permitted lab host so the ACL does not block your test traffic.

~~~text
ip access-list extended DEMO-CLASS
 permit icmp 10.50.10.0 0.0.0.255 10.50.20.0 0.0.0.255
class-map match-all DEMO-PING
 match access-group name DEMO-CLASS
policy-map DEMO-MARK
 class DEMO-PING
  set dscp af21
interface g0/1
 service-policy input DEMO-MARK
~~~

Use show policy-map interface g0/1 to look for class-counter changes where supported. If you have a lab capture, compare DSCP before and after marking. The counter confirms classification, not what caused delay. If your model lacks MQC, save the plan for an authorized CML image or training device and mark the test NOT VERIFIED.

## Compare route exchange

- [**RIP** (Routing Information Protocol)](../protocols/catalog/rip.md) - Recognize hop-count routing as a historical comparison.
- [**EIGRP** (Enhanced Interior Gateway Routing Protocol)](../protocols/catalog/eigrp.md) - Compare a Cisco-origin interior routing protocol with OSPF.
- [**BGP** (Border Gateway Protocol)](../protocols/catalog/bgp.md) - Distinguish policy-based route exchange between autonomous systems from interior routing.

## Default-gateway resilience

- [**HSRP** (Hot Standby Router Protocol)](../protocols/catalog/hsrp.md) - Track a shared virtual gateway and Cisco active/standby roles.
- [**VRRP** (Virtual Router Redundancy Protocol)](../protocols/catalog/vrrp.md) - Compare the standards-based virtual router approach.

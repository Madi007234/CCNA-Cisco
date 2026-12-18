# CAPWAP (Control and Provisioning of Wireless Access Points)

**Layer and identifiers:** UDP 5246 for control and UDP 5247 for data, unless a particular deployment documents otherwise.

CAPWAP provides communication between a controller and a managed access point (AP). It is not the wireless association exchange between the client and the AP.

## Follow the AP and client separately

1. The AP discovers candidate controllers and establishes a control session with its selected controller.
2. The control channel carries management exchanges such as join and configuration requests.
3. A centrally switched WLAN can carry its client traffic to the controller on the data channel. A locally switched WLAN may send that client traffic into the AP site's wired VLAN instead.
4. First verify that the AP has joined. Next, verify the client's association, authentication, address, and actual forwarding path. A joined AP does not prove client traffic reaches the expected VLAN.

[RFC 5415](https://www.rfc-editor.org/rfc/rfc5415.html) - [SRWE WLAN concepts](../../../docs/srwe-bridge.md#12-wlan-concepts)

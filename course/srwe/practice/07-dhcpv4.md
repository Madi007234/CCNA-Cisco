# SRWE 07. DHCPv4

**Scenario.** One DHCP server is kept on a separate subnet. A classroom client must receive a lease from the correct address pool through a router relay, not from a local router pool.

**Given.** R1 G0/0 is 172.16.30.1/24 for the client LAN. R1 G0/1 is 172.16.40.1/24 for the server LAN. Server-S is 172.16.40.10/24 with gateway 172.16.40.1. Reserve 172.16.30.50 through .69 for dynamic leases. The client starts with no static address.

**Build.** Put the 172.16.30.0/24 scope on Server-S with gateway 172.16.30.1. Configure relay on the client-facing R1 interface. Do not create a second local DHCP scope on R1. Test with a fresh client or supported lease renewal. If Simulation shows the relay field, capture it, otherwise identify the client-side broadcast and the addressed relay destination separately.

**Evidence and scoring.** Correct scope and server return path (3), correct relay location and target (3), valid client lease details and successful gateway ping (3), and relay explanation (1). Completion requires a client lease within the specified range and correct gateway.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

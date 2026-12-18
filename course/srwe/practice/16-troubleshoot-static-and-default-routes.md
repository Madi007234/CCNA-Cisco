# SRWE 16. Troubleshoot Static and Default Routes

**Scenario.** Treat a failed server ping as a ticket, not a request to guess. Record whether the first failed observation is on the forward path or the return path.

**Given.** Use a copy of the working Module 15 topology and retain its address table. The trainer condition is that the preferred R1 uplink goes down, R1 installs its backup, and a required return route on the alternate path is missing. One person can prepare the fault by changing only the alternate return configuration in a copied file. Use 192.0.2.20 and 2001:db8:40::20 as your known server targets. To check default route reasoning, separately evaluate an address outside the explicit server prefix using the R1 route table.

**Build.** Make a time-ordered log from client to server and back. Check the client's gateway, R1's forwarding information, intermediate next hops, and the return route toward the client. Make the smallest corrective change, then test with the backup still selected. Finally restore the primary path and confirm that local reachability and preferred forwarding are unchanged. For the default route check, state if no matching route or default is configured rather than assuming one exists.

**Evidence and scoring.** Time-ordered evidence and correct fault location (4), minimal repair with a restored return path (3), verified backup and primary recovery (2), and correct default route reasoning (1). Completion requires recovery under the backup without concealing the fault by reconnecting the primary early.

## Submission

Use an isolated simulator or approved lab. Submit a topology or input worksheet, configuration or observations, and a log with expected and actual results. **Pass:** at least 7/10 plus the stated completion condition. Label a simulator limitation as not verified.

[Back to the curriculum](../../README.md#switching-routing-and-wireless-essentials)

# ITN 08. Network Layer

**Setup:** Compare two routes to parts of the same destination range.

1. One lab router with two reachable next hops. Prepare one general route covering 203.0.113.0/24 and one more-specific route covering part of it.
2. Pick and record one destination inside both routes and one inside only the general route.
3. Predict the outgoing next hop for both destinations. Use targeted route queries to check the actual selection.

**Submit to pass:** Remove or disable the more-specific route in the isolated topology and repeat the same lookup. Restore the baseline afterward.

## Submission

Use an isolated lab and remove credentials from submitted evidence. **10 points:** plan (2), procedure (4), verification and explanation (4). Record anything you could not reproduce.

[Back to the curriculum](../../README.md#introduction-to-networks)

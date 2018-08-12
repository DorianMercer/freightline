# Runbook

## Dispatch a run
Assign shipments to a route (capacity is checked), then `optimise_route` to
sequence stops and compute distance; set the route `dispatched`.

## A delivery fails
Log a tracking exception; `exceptions_policy.next_action` decides reattempt,
return-to-depot or claim. The shipment stays in its current state until resolved.

## Backlog of unassigned shipments
`consolidation.group_by_zone` groups pending shipments by destination to fill
routes; planners build routes per zone.

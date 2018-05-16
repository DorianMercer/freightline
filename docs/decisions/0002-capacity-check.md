# 0002 - Capacity check at dispatch

## Status
Accepted

## Decision
`services.assign_to_route` refuses to add a shipment whose weight would exceed the
route vehicle's capacity, raising `CapacityError`.

## Consequences
Prevents overloaded runs at the point of dispatch; capacity is per vehicle.

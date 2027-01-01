# Q4 independent review — ROUTE-0001 london-05c-v4
Date: 2027-01-01. Separate read-only reviewer, distinct from preparation. Existing evidence only; no rerouting, new research or live map review.
Reviewed original v4 hashes: ROUTE.json 4b33f253e91877a88ba3748d3cd2f5537b0e8af0c9df6f24f56fc38a2d47a04b; page 9fdc82206cfc645b4a3382941d6e0078a9eba2284bf3f0b03de7cdb31f869963.
## Results
- Q4-0001-GALLERY: previously verified; leave unchanged.
- Q4-0001-BRIDGE: public pedestrian access and level transitions supported for ordinary daytime, stair-capable walking by 05C-REMOTE-CLOSURE-20270101.md. No material standing access gap; no wheelchair/field verification. Map portion separately retained as Q4-0001-MOBILE.
- Q4-0001-MOBILE: open, user will handle manually; not verified or waived.
- Q4-0001-REPLAY: major, technical. measure-route requires versioned provider envelope, shortest reply/same map version, exact endpoints, and measured elevation per complex leg; raw OSRM evidence predates this contract. 05C section 4 allows risk-appropriate extended evidence, but its execution prompt requires a non-blocked replay for R3. No R3 claim until reconciled; do not downgrade complexity. Actual command returned exit 2: ERROR: recorded provider unavailable or evidence version unsupported.
- Q4-0001-PRACTICAL: minor. Show suggested Tue–Fri for normal interior visits, individual recorded visit allocations and bus 76 ride/wait; no additional research.
## Confirmed scope
Eight stations are published researched catalog entries; eight matching map location anchors and two transport anchors in static preview, no unverified walking buttons; no page images, OSM attribution present in source, live attribution not verified. 4,463.0m / 3,574.4s full walking incl. transport approaches; route JSON 3,586m / 2,872s counts rounded inter-POI legs only (schema), no discrepancy. 300 minutes visits. No >200m detour; transit options checked. No new route access blocker. Independent content/access review passes subject to targeted practical corrections; overall Q4 and publication remain blocked on map and replay. Raw OSM source snapshots retained in v4 checkpoint archive.

## Q5 independent recheck
Separate reviewer confirmed all eight visit estimates match ROUTE.json, conditional Tue–Fri guidance, bus 76 ride/wait, and Trinity closing window against existing sources. All nine map segment coordinate arrays match accepted router responses; eight station map coordinates/order, page/route hash binding and all eight listed evidence hashes match. Practical finding verified. No geometry or marker change. No live rendering or replay pass claimed. Remaining findings: Q4-0001-MOBILE (owner check) and Q4-0001-REPLAY (technical). Q5 targeted content checks pass; overall stage is blocked.

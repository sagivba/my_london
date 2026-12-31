# ROUTE-0009 — Greenwich — follow-up checkpoint, 2026-12-31

Base HEAD: 42054accf9c6e8736cba5435cd6cca4eae2a0a24. Existing revision london-05c-v2 remains draft/R1. This checkpoint is a measured replacement candidate, not a published route or R2 approval. No prior accepted measurements were rerun. Original evidence and route retained intact.

## Targeted measurement

Input: OpenStreetMap API snapshot https://api.openstreetmap.org/api/0.6/map?bbox=-0.0118,51.4791,-0.0030,51.4824 (retrieved 2026-12-31); © OpenStreetMap contributors, ODbL. Reproducible graph script measure.py, run from this directory with python 3. It uses mapped walking edges and Haversine sum along consecutive mapped OSM nodes (not aerial distance between stations); excludes private/indoor/restricted edges, area-only ways and gates except explicitly listed candidate endpoints. Distances are estimates, no new routing speed/time asserted. Exact geometries, way IDs/tags, gate/crossing tags and distances in GRAPH-RESULTS.json. Source snapshot included.

Public approach sequence (WGS84 in JSON):
- Cutty Sark DLR OSM subway entrance 1727068707 (51.4816533,-0.0108662) → Nelson Road sidewalk 9735983106: 180.00 m. Station approach via mapped Crescent Arcade footway; no Greenwich Market.
- Nelson Road → National Maritime Museum public Romney Road sidewalk point 9735983041: 267.80 m. Signal-controlled crossings along both King William Walk and Romney Road, documented by explicit OSM crossing tags. Combined from station 447.80 m.
- NMM public point → Queen's House public Romney Road sidewalk point 10028392696: 105.56 m, entirely sidewalk 1095028873; no museum compound as through-route.
- Queen's House public point → King William Walk sidewalk opposite former ST marker 2541409567: 311.93 m → actual park gate candidate 10078452544: 135.96 m.
- Park gate → interior return point 496131625 (51.4794441,-0.0057906): 73.36 m along footways 1181813750, 1180664240 and 968859072. No further gate mapped on this candidate; no Observatory/Meridian Courtyard. Return along exactly the same path to gate (73.36 m). Gate tagged access=yes with historical seasonal hours; official operator hours take precedence. If closed, stop on sidewalk at 10144946095 immediately before gate and reverse.
- Gate → sidewalk 2541409567: 135.96 m → Romney Road 9735983043: 125.58 m → Nelson Road 9735983106: 187.00 m → Cutty Sark: 180.00 m. Intentionally returns via the existing signal-controlled crossings, avoiding shortcut through marked-uncontrolled road crossings and the market.

Main walking candidate: 1776.501267 m; includes park gate and return. Visitor spurs are separately measured, conditional, each out-and-back:
- NMM: 72.53 m each way from Romney Road sidewalk via gate 10079948982 (access=yes) to former NMM station node 2541359479. Mapped gate and visitor approach. Existing RMG accessibility report supports the Romney Road entrance. 
- Queen's House: 111.12 m each way from public sidewalk via gate 8973057491 (no access tag) to customer entrance 10307215439. Gate is mapped, not independently confirmed as routine visitor access; do not claim public passage.
- Both spurs round-trip total 367.306856 m. Full measured candidate 2143.808123 m (<5 km), with visitor spurs only if open. No assumption that visitor paths serve as through-routes. No indoor walking estimate asserted.
- Existing bus 129 alternative: 396.8 m walking, 1 minute ride, max 11 minute headway, retained from earlier checkpoint, not re-fetched. If the replacement station/visitor endpoints are adopted, recompute only changed walking connectors to maintain matching endpoints; public approach 447.8 m, full station-to-visitor entrance ~520.3 m.
- Timing estimate, Google navigation and matching same-endpoint minimal public graph baseline must be finalized for approved candidate; no R2/R3 claim yet.

## New source findings

- Royal Parks official 2027 opening-times PDF (download included): https://www.royalparks.org.uk/sites/default/files/2026-12/Opening%20Times%202027_Greenwich_A4.pdf — April 06:00–20:00 for pedestrians. Supersedes rough winter hours in existing F-07.
- TfL confirmed Cutty Sark reopening March 2026 after escalator works, four escalators and a new lift. See official TfL announcement; retain recheck near visit. This resolves the historical closure ambiguity, not a future lift service guarantee.
- Existing Queen's House dated closure evidence remains: April 15, 2027 partial closure; do not assume room/toilet access. Existing Royal Greenwich Observatory closure evidence unchanged; excluded.
- The original ST point 10099200591 is a separate permissive gate north of the park entrance; do not label it St Mary's Gate. The park-gate candidate 10078452544 links directly to the actual park-side paths, with access=yes, pedestrian hours and Wikidata Q27085783. Match this to official park map before approving R2. Existing AccessAble identifies St Mary's Gate at King William Walk/Nevada Street.

## Resume only gaps

1. Verify routine Queen's House visitor access for gate 8973057491 (or choose confirmed visitor entrance and measure only the changed spur). Confirm the park gate label/entry and the short park path against official map; if uncertain, use the explicitly measured pre-gate return and label as exterior approach, not interior park walk.
2. Finalize matched-endpoint minimal walking baseline, timing and changed bus connectors if necessary. Publish no Google navigation link until checked. Apply accepted candidate to route/checkpoint/catalog/evidence hashes only after resolving access.
3. Run route-scoped R2/R3 and Q3–Q5 using prior passes where input unchanged. Owner handles interactive display checks; prior mobile title horizontal overflow at 390×844 still to be addressed/rechecked. One-time ROUTE-0007 exception does not carry forward. No publication approval for ROUTE-0009 yet.

# ROUTE-0001 — targeted bridge verification, 2027-01-01

Status: partial, R1/draft; no publish authorization. Base checkout: 0ffb790 (main). Prior reports and measurements retained.

## Evidence opened

- City of London, March 2025 St Paul's setting study, printed p.204 §§12.40–12.41: the cathedral-to-bridge high-level path is distinct from the steps connecting Paul's Walk to bridge level. Ramps and shallow steps near Queen Victoria Street. https://newsite.cityoflondon.gov.uk/assets/Services-Environment/REP-R0220-004b-St-Pauls-Setting-Study-EiP-Version-March-2025-EIP-Rev-Appendix2.pdf#page=209
- City of London, 25 March 2026 planning pack, 26/00186/MDC, submitted 5 February 2026: ramp and public-realm details; submission is not evidence of completion. https://democracy.cityoflondon.gov.uk/documents/b86522/Information%20Pack%2025th-Mar-2026%2010.00%20Planning%20Applications%20Sub-Committee%20pre%20October%202026.pdf?T=9#page=35
- Londonist reports the physical replacement of the inclinator and shows a photo; no operational confirmation. https://londonist.com/london/secret/in-memoriam-the-millennium-inclinator
- Thames Path National Trail walk notice dated 15 June 2026 reports the lift out of service. Present state unknown. https://walks.gojauntly.com/walks/globe-view-thames-path-step-free-9082490543085851121?cId=72
- City Bridge Foundation lists no major works/closures at Millennium Bridge as of access date; this does not certify approach or lift. https://www.citybridgefoundation.org.uk/what-we-do/bridges/bridge-works-and-closures
- CRY accessible walking guide p.6 explicitly documents the southern ramp towards the river and onward east with river on left, avoiding stairs. https://www.c-r-y.org.uk/wp-content/uploads/2024/06/Accessible-Route.pdf#page=6
- Thames Explorer Trust accessibility guidance supports challenging bridge gradients and a paved, flat route between south bank and Globe. https://thames-explorer.org.uk/self-guided-walks/accessibility/
- City Gyratory page updated November 2026: changed crossings and ongoing works; no direct verification of the exact Newgate crossing. https://newsite.cityoflondon.gov.uk/services/streets/projects-and-proposals/st-pauls-gyratory-transformation-project

## Decision

For stair-capable walkers, Paul's Walk lift is not on the high-level approach and is not a blocking dependency in itself. Southern descent via ramp is supported by published walking/accessibility guidance. Current exact public continuity at Peter's Hill and crossings, and exact standing space/sightline for the new Globe candidate, remain unverified. No step-free claim. No bypass through a gate or private premises is proposed.

The retained OSM graph in 08-9-10.json shows node 1779037873 on the named Bankside way 161851550 (foot=yes), before way 166455763, stair way 646784251 and permissive gate 2457359869. The route now uses that public-side candidate, not the original point inside the gate. Only legs 08 and 09 were remeasured with FOSSGIS walking router on matching new endpoint, raw responses preserved in *-public-20270101.json. All other geometry unchanged. This is a routed candidate, not confirmation of sightline, standing space, or access on visit day.

| Leg | Previous m | New m | New s |
|---|---:|---:|---:|
| Bridge → Globe public-side candidate | 342.7 | 331.9 | 265.5 |
| Globe candidate → Blackfriars | 559.6 | 548.7 | 439.3 |
| Full walking including transport anchors | 4484.7 | 4463.0 | 3574.4 |

There is 537 m headroom to the 5 km maximum; do not claim an unmeasured bypass. No additional transit alternative is recommended or verified at this stage. Existing bus 15 comparison preserved; outstanding >500 m comparisons and matched baselines stay open. No new elevation model was assumed. Existing Tower gate issue is outside targeted bridge work.

Navigation links: coordinate/location links remain available, reviewed for syntax and endpoint matching only. Walking links remain disabled until independently verified; exact Google itinerary not confirmed. Q4 bridge finding remains open, Q4/Q5 independent review not completed. No publication, no remote Git writes.

## Validation

- PASS: route schema/binding and evidence hashes; all nine stored segment geometries and nine candidate directions endpoint pairs; 4 location-link and 6 walking-link targeted automated tests.
- PASS: source/site validation, Quartz 5.4.2 release build and draft/private canaries, isolated preview build of ROUTE-0001, eight coordinate location links in preview HTML and zero walking links.
- BLOCKED: live viewport render because Chromium is missing and installation returned ECONNRESET. No fresh marker collision judgment; previous Q3_RENDER_CHECK.json retained. No live Google itinerary verification. Q3 release passed; Q3 route render, R2, R3, independent Q4/Q5 remain blocked/pending.

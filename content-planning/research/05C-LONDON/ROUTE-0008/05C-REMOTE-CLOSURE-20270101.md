# Independent Q4 review — ROUTE-0008
Checked 2027-01-01. Existing evidence reused; only contradicted/missing external access points and segments corrected.
## Selected path

- BF→37: 389.7 m / 312.1 s; comparison 389.4 m; public graph maximum sample gap 0.061 m; raw route8-01-BF-37-public.json.
- 37→38: 1276.5 m / 1021.7 s; comparison 1269.4 m; public graph maximum sample gap 0.061 m; raw route8-02-37-38-public.json.
- 38→52: 1301.8 m / 1041.4 s; comparison 1301.3 m; public graph maximum sample gap 0.056 m; raw route8-03-38-52-public.json.
- 52→40: 428.6 m / 342.7 s; comparison 428.2 m; public graph maximum sample gap 0.046 m; raw route8-04-52-40-public.json.
- 40→39: 1.8 m / 1.4 s; comparison 1.8 m; public graph maximum sample gap 0.013 m; raw route8-05-40-39-public.json.
- 39→LN: 903.1 m / 726.5 s; comparison 903.1 m; public graph maximum sample gap 4.147 m; raw 06-39-LN.json.

Full: 4301.5 m; 3445.8 s. Online public path supported, not a field survey.

## Findings and limitations
- Original 01 raw used indoor station access 945792168, in contradiction with archived public graph 1360876999/7000. Original 02 likewise. New 01/02 force explicit external covered footways, not station access, and 02 crosses Blackfriars Road via signal node 4421008556. Old raw files preserved.
- 03 changed to public street route: Theatre Avenue, Belvedere Road, York Road, Westminster Bridge Road, Lambeth Palace Road, not riverside tunnel or hospital compound. York Road waypoint 13002628719, signal nodes 9650488597 then 25472107, sidewalk waypoints 9248870263 and 5441489168; avoids old out-and-back/cycleway issues.
- 52 exterior public sidewalk 1463267997 next to library; not asserted library door or visiting appointment. Visit_minutes=0, library exterior only. Operator sources provide visitor access but no exact door coords.
- 40 moved away from private gate 7727077764 to exterior forecourt node 7727077762; 39 museum public approach node 12572850416 (only 1.8m apart: user to review marker overlap after publication). No palace admission.
- 06 accepted raw retained. Former shortest graph 785.684 used mismatched endpoint roughly 80m away. New approximate surface graph same endpoints gives 905.96m vs existing 903.1m routed foot (sub-3m difference); conservative baseline 903.1m.
- OSM geometry proximity is online corroboration only, not current field accessibility. For stop walks computed explicit connected path geometry + offset to stop coordinate, average 75m/min matching OSRM; headways from TfL weekday indicative, wait 0 to maximum headway (not guarantee), actual April 2027 schedule/closures recheck travel day.
- All affected legs max public walking graph vertex/midpoint separation below 0.1m. Baseline computed Dijkstra on approximate planar edge lengths; shortest comparison is not straight-line distance. Actual public route may include steps; not step-free guarantee.

## Transit
- 381: Blackfriars Road SL to Waterloo Road L; walk 501.4+401.1 m, wait 0–14 min, ride 4 min. https://tfl.gov.uk/bus/timetable/381?fromId=490004063SL&intervalId=0&selectedDate=mondaytothursday
- 77: Waterloo Station / York Road W to St Thomas' Hospital B; walk 563.0+104.3 m, wait 0–11 min, ride 5 min. https://tfl.gov.uk/bus/timetable/77?fromId=490000254W&intervalId=0&selectedDate=mondaytothursday
- 3: Lambeth Palace SC to Lambeth Road / Kennington Road J; walk 172.7+374.6 m, wait 0–13 min, ride 2 min. https://tfl.gov.uk/bus/timetable/3?direction=outbound&fromId=490003384SA&intervalId=0&selectedDate=mondaytothursday

## Sources
- TFL381: https://tfl.gov.uk/bus/timetable/381?fromId=490004063SL&intervalId=0&selectedDate=mondaytothursday
- TFL77: https://tfl.gov.uk/bus/timetable/77?fromId=490000254W&intervalId=0&selectedDate=mondaytothursday
- TFL3: https://tfl.gov.uk/bus/timetable/3?direction=outbound&fromId=490003384SA&intervalId=0&selectedDate=mondaytothursday
- LIBRARY-CONTACT: https://www.lambethpalacelibrary.info/contact/
- LIBRARY-USING: https://www.lambethpalacelibrary.info/using-the-library/
- LIBRARY-ACCESSIBILITY: https://www.lambethpalacelibrary.info/accessibilityinformation/
- GARDEN: https://www.gardenmuseum.org.uk/visit/
- CROSSINGS: https://love.lambeth.gov.uk/westminster-bridge-safety-2017/
- ALBERT-EMBANKMENT: https://www.accessable.co.uk/london-south-bank/london-south-bank-streets-public-spaces-and-parks/access-guides/albert-embankment-between-lambeth-bridge-and-westminster-bridge
- OSM snapshot https://api.openstreetmap.org/api/0.6/map?bbox=-0.123,51.503,-0.099,51.510; sha256 9f6a6d8bd81ffc889f6f2f2bc73c4c4d1e716f44ba0e08a05a4c4e6f012cb676
- OSM snapshot https://api.openstreetmap.org/api/0.6/map?bbox=-0.123,51.493,-0.108,51.5035; sha256 438725a95bd29c17a264a3cd997fb46c1d22ea903b1ed6e8ba2e80776c90dc4b

Q4 public access findings closed by independent reviewer. Recorded provider replay and elevation profile not verified; field, live visual map and repeat browser check deferred under owner exception. No R3 approval.

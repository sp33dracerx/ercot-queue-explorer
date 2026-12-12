# Maintenance checkpoint: 2026-12-12

## Acceptance and demonstrated failures

Fresh authoritative heads: Queue Explorer `9c770d2d0e0a1ca587942160a170f25f3d6936e5`; MCP `15167a5fdc49d9349953837f7b9842358a1c370e`. Read both AGENTS.md files and durable repository handoffs. Recent issue searches returned no issues updated since December 11.

Two regression tests failed before the patch: a zone-only or source-sheet-only difference produced an empty change detail, and the Changes tab returned early when no current project matched, hiding matching prior records. Acceptance: include zone/source field details, render absent prior records with zero current matches, retain query filtering and the existing empty Projects view. Absence must remain distinct from cancellation.

## Changes and verification

The diff now compares all project fields except the immutable INR key. The early empty-view return applies only outside the Changes tab. No source facts, population definition, milestone meanings, signed capacities, placeholder handling or history files were modified. No new capability or dependency was added.

Thirteen Queue Python tests passed, including source-field diff regressions and existing unique-INR, signed/zero/negative capacity, legacy-date, milestone, snapshot reconciliation, monthly revision and history-retention checks. `node --check app.js`, `node tests/test_changes_ui.js` and `git diff --check` passed. The JavaScript harness uses a small local DOM fixture: it proves the reported rendering regression and query behavior, not hosted-browser compatibility. MCP's 23 existing unit tests and actual stdio ten-tool protocol smoke passed. Mocked tests are not live integration evidence.

## Source freshness and access

The EMIL refresh succeeded on December 12 at 14:15 UTC: 5,916 source entries, 425 public-audience records retained, unchanged raw index SHA-256 `c817a8d2978058f8dbe768114b2461d2cce9a729247d3ba629995f7f4437df2f`. Eleven allowlisted dashboard feeds returned JSON; the excluded locational-map URL remained HTTP 404. Only check times and byte counts varied, so no catalog or ledger churn was committed.

GIS refresh failed twice with read timeouts. The separate real MCP price smoke also returned tool errors on both bounded attempts. Today's GIS and price freshness is therefore unverified; the last successful live price result remains the December 11 ledger. Do not mistake a successful website-page lookup or offline reconciliation for a successful fresh workbook/download retrieval. Published queue.json and both historical snapshots remain intact, with November/October data as last verified December 11.

Official public references opened this run:
- https://www.ercot.com/mp/data-products/data-product-details?id=PG7-200-ER
- https://www.ercot.com/gridinfo/resource
- https://www.ercot.com/api/1/services/read/common/all-emil-items-search.json
- GIS catalog attempted by refresh: https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=15933

ERCOT remains the data publisher. Code licensing does not license upstream data; applicable ERCOT terms still govern access/use. No restricted collection, account creation or paid access was performed. No API credentials were configured; authenticated calls/token renewal remain unverified. Third-party legal notices were preserved. No personal credits were added; historical identities remain in Git history without rewriting it.

## Dependency graph, lessons and handoff

Official workbook -> strict parser -> source snapshots/history -> field diff -> filtered Changes rendering. A current-only filter must not suppress evidence that exists only in the prior snapshot. Compare every exposed project field rather than maintaining a partial list.

GitHub connector publication again returned 403; CLI has no authenticated host. Use the existing signed-in browser fallback for the tested files and verify remote bytes/heads before reporting publication. Do not assume connector write access or durable unattended browser availability.

Next: fetch current heads/instructions; retry bounded GIS and live-price retrieval on the next checkpoint, without repeated attempts in this run. If a new workbook arrives, preserve both previous sources and reconcile distinct report months, unique INR values and signed MW. Rerun both full suites, the JavaScript regression harness and actual MCP protocol smoke. Hosting/browser QA remains a separate unverified task. External regulatory/plant/weather sources remain guides, not working connectors. Never restore removed personal references.

---

# Maintenance checkpoint — 2026-12-10

## Scope and acceptance

Read current repository instructions and preserve public-data provenance. Refreshes must compare distinct report months, retain superseded source snapshots, preserve signed MW, reject invalid capacity quantities and avoid fetch-time-only snapshot changes. Public documentation must omit unnecessary personal and idea-origin references.

## Verified results

- Current public GIS inputs remain November 2026 (1,745 Large Gen records; 449,262.12 signed MW) and October 2026. No substantive snapshot change.
- Latest public revision is now selected within each report month; two revisions of one month cannot occupy both comparison positions. Full and abbreviated month names are supported.
- Existing and incoming current/previous source snapshots are retained under data/history, keyed by workbook SHA-256. Initial archives preserve the two existing published inputs; there is no invented earlier history.
- A fetch-time-only refresh leaves queue.json unchanged.
- Nonfinite and boolean MW quantities are rejected; negative and zero net adjustments remain valid.
- Removed unnecessary project-origin references from the dashboard and neutralized a remaining third-party-dashboard reference in its README. Third-party legal notices and account identity were not altered.
- Twelve unit tests passed, including revision selection, abbreviated months, rollover retention and no-change writes. JavaScript syntax check passed. Modified refresh completed against current official sources.

## Sources and limitations

https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=15933
https://www.ercot.com/mp/data-products/data-product-details?id=PG7-200-ER

Source URLs and workbook hashes remain inside the published-format snapshots. No authenticated/private report data was retrieved. Missing records are not cancellation evidence; synchronization approval is not proof of commercial operation. Browser UI validation and live hosting remain unverified. Historical commits retain historical authorship and content; no history rewrite was performed.

## Lessons and next task

The official catalog mixes report families, revision dates and full/abbreviated month names. Filter public GIS records, normalize report month, then choose a revision; publication-order-only selection is insufficient. Retain regression tests for both month formats.

Next: assess bounded ZIP/CSV/XLSX report parsing against the MCP server's public file-discovery contract. Verify each new format adapter with an actual public report and format-boundary tests. Never restore removed personal references.

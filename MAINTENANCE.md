# Public hosting checkpoint: 2026-12-16 UTC

Enabled GitHub Pages branch publication from `main` and the repository root,
using the existing public static application. HTTPS is enforced by the default
GitHub Pages domain. No application code, dependency, credential, account or
repository access permission was changed.

Live site: https://sp33dracerx.github.io/ercot-queue-explorer/

Initial deployment: https://github.com/sp33dracerx/ercot-queue-explorer/actions/runs/49702312473

Initial inspected source revision: `8c4c28761c57f1ffa20f2f476354af1cef892e56`.
The served index.html, app.js, style.css and data/queue.json matched the checked
repository bytes exactly. Actual desktop Chrome checks showed 1,745 records,
449,262.12 signed MW and 192 county labels. Search for 16INR0049 returned one
203 MW record; Castro plus Solar returned four records and 1,109.77 signed MW,
matching a separate calculation from the source snapshot. An actual downloaded
filtered CSV contained its header and the expected single project row.

The Changes view displayed prior record 19INR0100 with zero current matches and
the explicit absence-not-cancellation qualification. Both source workbook hashes
and publication dates remained visible. Two exact-label automation selector
attempts failed; using the observed control IDs verified the filters. These
selector failures are not evidence of an application failure.

Both official refresh scripts completed without substantive public catalog or
GIS changes. All 24 Queue tests, JavaScript checks, 26 MCP tests, actual MCP
protocol smoke and separate live upstream price smoke passed. Prior monthly
histories and all source-data bytes were preserved. Hosting time is not source
freshness; synchronization approval is not commercial operation and projected
COD remains projected. Applicable ERCOT data terms still govern upstream use.

Primary hosting reference: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

Next: test a mobile viewport and another browser when supported, then monitor
published asset hashes on meaningful data or application changes. Hourly Actions
scheduler delivery remains a separate unresolved operational issue; a Pages
deployment is not an ERCOT refresh or an hourly engineering run.

---

# Maintenance checkpoint: 2026-12-15

## Acceptance, demonstrated failure and repair

Fresh authoritative bases: Queue Explorer `0c354a1f0507be804a5888c595a96d29d70a3a1b`; MCP `15167a5fdc49d9349953837f7b9842358a1c370e`. Read both repository instructions/handoffs and the prior private checkpoint. No recent issues were returned. No new capability or dependency added.

A new regression reproduced that fetch() consumed an entire oversized HTTP response before checking its 25,000,000-byte cap. The test consumed three chunks instead of stopping at two. Downloading now streams decoded bytes, checks before extending the buffer, and closes the response on rejection. Exact source bytes and HTTP failures remain unchanged. This limits buffered downloads; it does not bound XLSX decompression or total parser memory. Acceptance: stop consuming the oversized stream, preserve successful source bytes, refresh real sources and pass all relevant checks.

Sixteen Queue Python tests passed, including the two new streaming/status tests and source reconciliation, unique INR, signed MW, 1900 placeholders, milestone distinctions and history retention. JavaScript syntax and local Changes rendering checks passed. Both refreshes completed, including a second real GIS refresh through the modified downloader: no substantive snapshot change. November/October sources and all history files remain unchanged; current Large Gen population is 1,745 rows and 449,262.12 signed MW. Small Gen excluded. Absence is not cancellation; synchronization approval is not commercial operation; projected COD remains a projection.

MCP: 23 unit tests and actual ten-tool stdio initialize/discovery/status/error smoke passed. Separate real stdio upstream price retrieval validated all 1,155 rows and returned five: DocID 1310777098, published 2026-12-15T08:32:02-06:00, retrieved 2026-12-15T14:37:31.739100+00:00. ZIP SHA-256 `2561fdba56c6f8620889987d46fa6e5ff622c2fd3378b466289c78f0e5305ec6`. Raw strings, signed prices and delivery/DST fields are preserved. Publication/retrieval time is not delivery time. Mocked tests are not upstream validation.

## Freshness, sources and terms

EMIL index remains 5,916 records, 425 public-audience entries retained, SHA-256 `c817a8d2978058f8dbe768114b2461d2cce9a729247d3ba629995f7f4437df2f`. Eleven allowlisted dashboard JSON reads succeeded; excluded locational-map endpoint remains 404. Refresh ledger changes are only check times/byte counts, so no timestamp-only catalog/ledger churn is published. Current raw verification and price provenance are retained privately. Public-audience and Public classification gates remain intact.

- https://www.ercot.com/api/1/services/read/common/all-emil-items-search.json
- https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=15933
- https://www.ercot.com/mp/data-products/data-product-details?id=PG7-200-ER
- https://www.ercot.com/mp/data-products/data-product-details?id=NP6-905-CD
- https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1310777098
- https://developer.ercot.com/applications/pubapi/relnotes/

ERCOT retains applicable upstream rights/use terms; code licensing grants no additional data rights. No restricted collection or account creation. Credentials absent; authenticated API calls/renewal remain unverified. Primary-source research identified no need to expand format coverage before repairing this demonstrated downloader failure. Regulatory/plant/weather sources remain guides. No unnecessary personal references found in current project prose; legally required attribution preserved. Historical identity exposure remains in Git history; no history rewrite or account identity change.

## Graph, learning and exact next task

Public catalog/security gate -> bounded download -> workbook parsing -> retained source snapshots -> derived comparison -> UI. A size check after a buffered GET does not bound consumption; test how many source chunks are read, not only whether an error eventually appears. Installed existing pinned requirements; no dependency changes. MCP SDK emits a settings annotation warning but both actual protocol checks succeed.

Connector write returned 403 and CLI has no authenticated host. Signed-in browser upload is available; verify remote heads and file bytes after publication before claiming shipment. No review requirement found for this passing isolated fix. Hosted/browser UI QA remains unverified.

Next: fetch current heads/instructions, run both refreshes and relevant full suites plus real MCP smoke, retain prior snapshots on rollover. Assess XLSX expansion limits against observed workbook metadata before changing parser behavior; the present download cap is not evidence of archive safety. Attempt authenticated checks only with authorized credentials. Never restore removed personal references.

---

# Maintenance checkpoint: 2026-12-14

## Verified correction and acceptance

Fresh GitHub bases: Queue Explorer `379fbe0ed484a437650724bdf0e411f8571a7768`; MCP `15167a5fdc49d9349953837f7b9842358a1c370e`. Read both AGENTS.md files and repository handoffs, plus the prior durable private checkpoint. Recent issue searches found no issues updated since December 13.

Revalidated the pending derived-data correction from December 13. Published queue.json still omitted zone SOUTH -> NORTH for INR 30INR0111, alongside the recorded county change. Current generator code already reports the field, but the published artifact had not been regenerated. Today's official refresh again reproduced the correction. Current/previous source snapshot objects and all history files are unchanged: this is a repaired derived comparison, not a newly reported project, report month or capacity outcome.

Acceptance: saved changes must exactly equal recomputation from embedded source snapshots. Added a regression assertion to enforce that. Fourteen Queue Python tests passed, including unique-INR, signed/zero/negative MW, legacy-date, milestone, monthly revision/history and artifact reconciliation checks. JavaScript syntax and local render regression passed; this does not establish hosted-browser compatibility. MCP's 23 unit tests and actual ten-tool stdio smoke passed. No new capability or dependency added.

## Source freshness and provenance

Installed existing pinned requirements before checks. Both refresh scripts completed successfully. November/October GIS workbooks remain the returned two latest report months; November contains 1,745 Large Gen records and 449,262.12 signed MW. Small Gen remains excluded. Absence is not cancellation; synchronization approval is not commercial operation; projected COD remains a projection. Prior source hashes, publication dates and history remain intact.

EMIL: 425 public-audience entries from 5916 source records; raw index SHA-256 `c817a8d2978058f8dbe768114b2461d2cce9a729247d3ba629995f7f4437df2f` unchanged. Eleven allowlisted dashboard JSON reads succeeded. The excluded locational-map endpoint still returned HTTP 404. Only routine check times and payload sizes varied, so existing catalog/dashboard ledger files were retained; current checks were saved privately.

Real MCP upstream price check passed: document 1310364110, publication `2026-12-14T08:32:01-06:00`, retrieval `2026-12-14T14:44:44.093023+00:00`, 1155 rows validated and five returned. SHA-256 `951b7cdb655eb6d0f72948ff8353a42a7bb99ca8e8f4df2dd24d9f6f5d773ae7`. Source strings, delivery fields and signed prices remain unchanged; fetch/publication time does not establish delivery time. This is live evidence for one public file, not all ERCOT datasets.

Official sources:
- https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=15933
- https://www.ercot.com/mp/data-products/data-product-details?id=PG7-200-ER
- https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=12301
- https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1310364110
- https://www.ercot.com/api/1/services/read/common/all-emil-items-search.json

ERCOT retains applicable data rights and access/use terms; code licensing does not license upstream data. No restricted data, new accounts or paid access used. API credentials were absent; authenticated calls/token renewal remain unverified. External regulatory/plant/weather sources remain guides. Hosting/browser UI QA remains unverified. No personal credits added/restored; third-party legal attribution preserved. Historical identities remain in Git history; no history rewrite or account identity change performed.

## Dependency graph, lessons and exact next task

Official source -> saved source snapshots/history -> generator -> published derived data -> Changes view. A fixed generator does not prove the published artifact has been regenerated. Reconcile the stored artifact directly, and preserve source snapshots before revising a derived view. Keep source/data changes distinct from fetch-time churn.

GitHub connector again returned write 403 and CLI has no authenticated host. Existing signed-in browser upload is available this run. Verify uploaded files and remote head before reporting shipment; do not assume unattended publication access will persist.

Next: fetch fresh heads/instructions, install existing requirements, run both refreshes, artifact reconciliation, both Python suites, local UI check and real MCP smoke. Retain prior snapshots on monthly/revision rollover. Run a bounded live price check and preserve source timestamps/hashes. Prioritize demonstrated bugs; add at most one independently justified adapter. Never restore removed personal references.

---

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

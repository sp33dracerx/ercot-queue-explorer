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

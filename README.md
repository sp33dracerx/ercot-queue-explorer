# SP33D ERCOT Queue Explorer

An independent, open-source generation and storage queue dashboard built directly from official ERCOT GIS workbooks. Original code and design. Not affiliated with ERCOT. No third-party dashboard code, datasets or probability models are included.

## Live dashboard

Open https://sp33dracerx.github.io/ercot-queue-explorer/.

GitHub Pages serves the existing static application from `main` at the repository
root over HTTPS. The deployed HTML, JavaScript, CSS and queue snapshot were
verified byte-for-byte against the repository on 2026-12-16 UTC. Desktop Chrome
checks covered data loading, exact INR search, combined county/resource filters,
an absent-only monthly-change result, the source ledger and a real filtered CSV
download. This is bounded browser evidence, not mobile or cross-browser coverage.

Hosting does not refresh ERCOT data. The displayed report month, publication
dates and workbook hashes identify the included snapshot; the site publication
time does not establish new queue data or project completion. See MAINTENANCE.md
and `.agent/ercot-status.json` for the current verification scope and handoff.

## Run

Requires Python 3.12+. From this folder:

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m http.server 8080 --bind 127.0.0.1
```

Open http://localhost:8080. The included official-source snapshot works without API keys. Serve the folder over HTTP; opening index.html directly may block JSON loading.

## Features

- Search INR, project and interconnecting entity.
- Filter county, resource, milestone evidence and synchronization population.
- Signed capacity totals, county aggregation and expandable milestone dates.
- CSV export of filtered project rows, with spreadsheet formula neutralization.
- Compare two monthly snapshots: additions, absences and field changes.
- Source report names, publication dates, workbook SHA-256 and retrieval timestamp.
- Responsive layout, keyboard-accessible inputs, no external frontend dependencies.

## Refresh

```sh
python refresh.py
```

This discovers the latest public GIS revision for each of the two newest report months from ERCOT's public report catalog (report type 15933), downloads them directly, validates expected columns and unique INR identifiers, and atomically replaces data/queue.json. It excludes co-located battery and interconnection-cost reports that share the catalog. Failures leave the existing snapshot intact. Before replacement, existing and incoming current/previous snapshots are preserved under `data/history/<workbook-sha256>.json`. A timestamp-only refresh leaves `data/queue.json` unchanged. A refresh is on demand, not a scheduled job. Review schema changes before publishing new snapshots.

## Methodology

Population: Project Details - Large Gen only. Small Gen, inactive and cancellation sheets are excluded. Capacity sums retain zero and negative adjustments. ERCOT's workbook notes explain that repowering may be reported as net change and that project splits can lose inherited dates. Unknown 1900 milestone dates do not establish milestone completion.

Milestone priority: synchronization approval date; construction start date; both IA and FIS dates; IA date; no IA date. These are transparent evidence labels, not ERCOT certifications, construction authorizations or proof of operation. Projected COD remains a developer-reported projection. No-IA-date does not prove no agreement exists.

Monthly changes are matched by INR. Absence does not prove cancellation. Split or renumbered records require review. County labels are used verbatim, so multi-county labels remain combined. There is no project-location map, developer-success rating, probability forecast or reconstructed multi-year history in v0.1.

## Sources and rights

Official source: https://www.ercot.com/mp/data-products/data-product-details?id=PG7-200-ER
Resource adequacy: https://www.ercot.com/gridinfo/resource

MIT applies to this repository's code. ERCOT data remains subject to ERCOT's applicable terms; the code license grants no additional rights to source data. Workbook hashes identify the exact inputs used. Downloaded source workbooks are not bundled.

## Contributing

Run the tests and `node --check app.js` before a pull request. Preserve signed-MW reconciliation, source provenance and distinctions between missing records and confirmed outcomes. Do not commit credentials or private project data. Static files can be hosted on any basic HTTP server; no backend is required for browsing.

## Verification

The initial November 2026 snapshot contains 1,745 Large Gen records and 449,262.12 signed MW. The prior snapshot is October 2026. Regression tests cover legacy dates, net adjustments, status priority, duplicate rejection, missing schema, snapshot diffs and capacity reconciliation. Detailed browser verification is reported separately; tests do not establish project completion.

## Change-view regression checks

Run `python -m unittest discover -s tests -v`, `node --check app.js`, and `node tests/test_changes_ui.js`. The JavaScript regression harness exercises rendering with a small local DOM fixture; it is not hosted-browser QA. Changes include every differing project field (including zone and source sheet). The Changes tab searches prior records even when no current record matches; absence still does not establish cancellation.

## Download boundary

The refresher streams decoded HTTP bodies and aborts above 25,000,000 bytes before buffering the rest. HTTP errors remain explicit and failed downloads leave the published snapshot intact. This is a download cap, not an XLSX decompression or parser-memory limit. Tests use a simulated oversized stream; the unchanged official workbooks were also refreshed successfully through this path.

### Workbook admission limits

The refresher checks XLSX ZIP metadata before openpyxl parses XML: at most
25,000,000 compressed bytes, 512 members, 32,000,000 declared expanded bytes per
member and 64,000,000 in total. Only unencrypted stored/deflated members with
unique safe paths are admitted. Oversized, malformed or unsupported archives
fail explicitly, leaving published snapshots unchanged. No files are extracted.

These conservative admission limits allow substantial growth above the official
October/November 2026 workbooks (60/61 members and under 2.7 MB expanded). They
bound declared archive sizes, not total XML object memory or CPU, and are not a
sandbox or complete validation of XLSX contents. Review changed upstream formats
rather than silently lifting limits. Source data remains subject to ERCOT terms;
code licensing grants no additional data rights. Tests use small synthetic
boundaries; successful live workbook refreshes are separate integration evidence.

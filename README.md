# Supplier Delivery Scorecard

Compare suppliers on their ability to meet purchase-line promises. A buyer can reproduce a month-end review even when a later extract includes receipts posted after the cutoff.

## Run locally

Download the repository and open its root directory with Python 3.9+ installed. All dependencies ship with Python.

```sh
python scorecard.py examples/lines.csv --as-of 2026-11-30
python -m unittest discover -s tests -v
```

## Data and calculation

Supply a UTF-8 CSV with four columns. line_id uniquely identifies a purchase line. supplier is its case-sensitive supplier identifier. promised is the promised delivery date and received is the full receipt date or blank. Use YYYY-MM-DD dates and a consistent business calendar. Prepare one row per active line, excluding cancellations. Preserve the agreed promise date in your export.

The program validates each row, selects lines due on or before the cutoff, and groups them by supplier. An arrival on the promised date counts as on time. A receipt after the cutoff counts as open for that snapshot. The percentage is 100 times on-time lines divided by all due lines, including open lines. Suppliers without due lines are omitted.

The example gives Atlas one on-time, one late and one open line, or 33.33% on time. Birch has no lines due. Redirect stdout to save the JSON report. The CLI reads the export without updating the ERP.

## Maintenance

scorecard.py implements validation and aggregation. examples holds synthetic data and tests covers cutoff behavior and invalid records. No database or account is required. Access and backups for source exports are managed outside this offline utility. Partial deliveries and promise-date revisions require upstream consolidation. See faq.md for reporting assumptions and LICENSE for MIT terms.

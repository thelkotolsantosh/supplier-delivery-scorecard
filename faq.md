# FAQ

## 1. What is this project?

An offline procurement report for supplier delivery performance.

## 2. What problem does it solve?

It identifies suppliers whose due purchase lines arrived late or remain open.

## 3. What is its primary purpose?

Reproduce delivery metrics at a chosen reporting cutoff.

## 4. What are its key features?

It validates purchase-line identifiers, classifies full receipts and computes supplier percentages.

## 5. Which programming language is used?

Python implements both the report and CLI.

## 6. Which frameworks and technologies are used?

The csv, datetime and json standard modules handle exports, dates and reporting.

## 7. What are the system requirements?

Python 3.9+ and read access to a UTF-8 purchase-line export suffice.

## 8. How do I install it?

Download the repository and run scorecard.py from its root directory.

## 9. How do I configure it?

Choose your export and pass the required --as-of date.

## 10. How do I run it?

Run python scorecard.py examples/lines.csv --as-of 2026-11-30.

## 11. How is the project structured?

The scorer is in scorecard.py, synthetic data in examples and checks in tests.

## 12. How does the application work?

It groups due lines by supplier and classifies receipts relative to the promise and cutoff.

## 13. What inputs does it accept?

Use line_id, supplier, promised and received CSV headers. Blank received dates represent open lines.

## 14. What outputs does it produce?

JSON contains due-line totals, three status counts and an on-time percentage per supplier.

## 15. How can I customize it?

Call scorecard(lines, cutoff) with a filtered CSV stream to analyze one purchasing group.

## 16. How are errors handled?

Invalid rows produce a diagnostic on stderr and exit code 2 before any report is printed.

## 17. What are the common problems?

Duplicate IDs often mean a split receipt was exported as multiple purchase lines.

## 18. How can I troubleshoot it?

Consolidate receipt transactions to one full-receipt date per line and verify the date format.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v from the repository root.

## 20. How can I contribute?

Add a small anonymized fixture and test expectations for the proposed procurement rule.

## 21. What are its current limitations?

It weights lines equally and does not track quantities, cancellations or promise revisions.

## 22. Is it suitable for production?

Validate the export and agree on the denominator with buyers before using it for operational reviews.

## 23. What future improvements are possible?

Quantity-weighted delivery metrics could support partial fulfillment analysis.

## 24. What security considerations should users know?

Keep commercial supplier data in an access-controlled directory and limit distribution of reports.

## 25. Where can users find additional documentation?

README.md documents the input schema, cutoff semantics and example calculation.


# Assumptions — P3 Late Delivery Report

The following are my business assumptions and decisions for handling ambiguous shipment records, delivery deadlines, hub holidays, and data-quality issues.

1. **Missing deliveries (SF4001):** A shipment without a delivery timestamp is considered breached once its effective promised deadline has passed. It remains included in the total shipments due.

2. **Holiday deadline adjustment (SF4004 and SF4102):** If the promised deadline falls on a listed hub holiday, the effective deadline is extended to the next non-holiday day while retaining the original promised time.

3. **Holiday delivery exceptions (SF4009 and SF4010):** Actual delivery timestamps recorded on hub holidays are preserved and flagged as exceptions for operational review.

4. **Exact deadline delivery (SF4100):** A shipment delivered exactly at its effective promised deadline is considered on time.

5. **Date format consistency (SF4101):** Slash-separated dates are interpreted using the DD/MM/YYYY format. All timestamps are treated as timezone-naive and expressed in the same local time.

6. **Invalid chronological records (SF4103):** Shipments whose promised timestamps precede their creation timestamps are excluded from the report and flagged as data-quality exceptions.

7. **Reporting cutoff (SF4020):** The reporting cutoff is December 8, 2026, at 23:59:59. Shipments whose effective deadlines fall on or before this cutoff are included. Deliveries occurring after the cutoff are not considered completed as of the report date.

8. **Breach percentage:** The breach percentage is calculated as (breached shipments / shipments due) × 100. If a hub has no shipments due, the breach percentage is displayed as N/A.

9. **Duplicate shipment IDs:** Duplicate shipment records must be investigated before deciding which record to retain. The same shipment must not be counted multiple times.

10. **Malformed timestamps:** Records containing timestamps that cannot be reliably interpreted are excluded and reported as data-quality exceptions.

## Declaration

I have reviewed and approved these business assumptions and accept them as the basis for the implementation of my P3 Late Delivery Report.
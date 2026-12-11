# P3 Late delivery report
Python 3.10+, standard library only. No installation required.
Place the original p3_shipments.csv in this directory. Run `python app.py` and open http://localhost:8000. Run `python -m unittest -v` for synthetic edge-case tests.
The implementation follows proposed assumptions in ASSUMPTIONS.md; candidate must independently approve or change them before submission. Original CSV was not supplied, so actual report totals have not been validated.

## Verified report (proposed policies)

| Hub | Due | On time | Breached | Breach % |
|---|---:|---:|---:|---:|
| PNQ-HADP | 10 | 2 | 8 | 80.00% |
| BLR-WHFD | 12 | 4 | 8 | 66.67% |
| BLR-KORA | 11 | 5 | 6 | 54.55% |

34 input rows; 33 valid due; SF4103 excluded. SF4009 and SF4010 flagged for holiday deliveries.

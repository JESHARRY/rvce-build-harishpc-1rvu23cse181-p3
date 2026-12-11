import unittest
from datetime import date
from report import calculate

def row(sid='test', due='2026-12-06 23:59:00', delivered='', created='2026-12-01 10:00:00', hub='PNQ-HADP'):
    return dict(shipment_id=sid, hub=hub, created_at=created, promised_by=due, delivered_at=delivered)

class ReportTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(calculate([row()], {})[0][0][1:], (1,0,1,100))
    def test_holiday(self):
        self.assertEqual(calculate([row(delivered='2026-12-07 11:00:00')], {'PNQ-HADP':{date(2026,12,6)}})[0][0][1:], (1,1,0,0))
    def test_equal(self):
        self.assertEqual(calculate([row(delivered='2026-12-06 23:59:00')], {})[0][0][2], 1)
    def test_mixed(self):
        self.assertEqual(calculate([row(delivered='04/12/2026 18:30')], {})[0][0][2], 1)
    def test_invalid(self):
        result, issues = calculate([row(created='2026-12-07 00:00')], {})
        self.assertEqual(result[0][1], 0)
        self.assertEqual(len(issues), 1)
    def test_future(self):
        self.assertEqual(calculate([row(due='2026-12-09 00:00')], {})[0][0][1], 0)
    def test_holiday_delivery(self):
        result, issues = calculate([row(delivered='2026-12-06 12:00')], {'PNQ-HADP':{date(2026,12,6)}})
        self.assertEqual(result[0][2], 1)
        self.assertEqual(len(issues), 1)
    def test_other_hub(self):
        self.assertEqual(calculate([row(hub='BLR-WHFD', delivered='2026-12-07 11:00')], {'PNQ-HADP':{date(2026,12,6)}})[0][0][3], 1)
    def test_after_cutoff(self):
        self.assertEqual(calculate([row(delivered='2026-12-09 01:00')], {})[0][0][3], 1)
    def test_duplicate(self):
        self.assertEqual(calculate([row(),row()], {})[0][0][1], 1)
    def test_actual_dataset(self):
        from report import load_report
        result, issues = load_report()
        self.assertEqual([(h,n,g,b) for h,n,g,b,p in result], [('PNQ-HADP',10,2,8),('BLR-WHFD',12,4,8),('BLR-KORA',11,5,6)])
        self.assertEqual({sid for sid,msg in issues}, {'SF4009','SF4010','SF4103'})
if __name__ == '__main__': unittest.main()

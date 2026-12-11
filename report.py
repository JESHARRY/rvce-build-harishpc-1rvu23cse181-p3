import csv
from datetime import datetime, date, timedelta
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CUTOFF = datetime(2026, 12, 9)  # exclusive end of report day

def parse(value):
    value = value.strip()
    if not value:
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        for fmt in ('%d/%m/%Y %H:%M:%S', '%d/%m/%Y %H:%M'):
            try:
                return datetime.strptime(value, fmt)
            except ValueError:
                pass
        raise ValueError('Unrecognized timestamp: ' + value)

def holidays(path):
    result = defaultdict(set)
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith('#'):
            hub, day = line.split()
            result[hub].add(date.fromisoformat(day))
    return result

def calculate(rows, closed):
    totals = defaultdict(lambda: [0, 0, 0])
    issues = []
    seen = set()
    for row in rows:
        sid, hub = row['shipment_id'].strip(), row['hub'].strip()
        if not sid or not hub:
            issues.append((sid, 'Missing shipment ID or hub; excluded'))
            continue
        totals[hub]
        if sid in seen:
            issues.append((sid, 'Duplicate ID; later row excluded'))
            continue
        seen.add(sid)
        try:
            created, due, delivered = (parse(row[k]) for k in ('created_at', 'promised_by', 'delivered_at'))
            if created is None or due is None or due < created or (delivered is not None and delivered < created):
                raise ValueError('Invalid chronological order or missing required timestamp')
            if any(t is not None and t.tzinfo is not None for t in (created, due, delivered)):
                raise ValueError('Timezone-aware timestamp unsupported')
        except (ValueError, TypeError) as exc:
            issues.append((sid, str(exc) + '; excluded'))
            continue
        days = closed.get(hub, set())
        if delivered is not None and delivered.date() in days:
            issues.append((sid, 'Delivery on hub holiday; retained'))
        while due.date() in days:
            due += timedelta(days=1)
        if due >= CUTOFF or created >= CUTOFF:
            continue
        on_time = delivered is not None and delivered < CUTOFF and delivered <= due
        totals[hub][0] += 1
        totals[hub][1 if on_time else 2] += 1
    result = [(hub, n, good, bad, 100*bad/n if n else None) for hub, (n, good, bad) in totals.items()]
    return sorted(result, key=lambda r: (-(r[4] if r[4] is not None else -1), r[0])), issues

def load_report():
    with (ROOT / 'p3_shipments.csv').open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        required = {'shipment_id','hub','created_at','promised_by','delivered_at'}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError('CSV is missing required columns')
        return calculate(reader, holidays(ROOT / 'p3_holidays.txt'))

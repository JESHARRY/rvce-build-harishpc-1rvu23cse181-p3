from http.server import BaseHTTPRequestHandler, HTTPServer
from html import escape
from report import load_report

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            rows, issues = load_report()
            body = '<table><tr><th>Hub</th><th>Shipments due</th><th>Delivered on time</th><th>Shipments breached</th><th>Breach percentage</th></tr>'
            for hub, n, good, bad, pct in rows:
                rate = 'N/A' if pct is None else f'{pct:.2f}%'
                body += f'<tr><td>{escape(hub)}</td><td>{n}</td><td>{good}</td><td>{bad}</td><td>{rate}</td></tr>'
            body += '</table><h2>Data quality notes</h2><ul>' + ''.join(f'<li>{escape(sid)}: {escape(msg)}</li>' for sid,msg in issues) + '</ul>'
            status = 200
        except (OSError, ValueError, KeyError) as exc:
            status = 500
            body = '<p>Unable to generate report: ' + escape(str(exc)) + '</p><p>Place the original p3_shipments.csv beside app.py.</p>'
        page = '<!doctype html><html lang="en"><meta charset="utf-8"><title>Late delivery report</title><style>body{font:16px system-ui;margin:40px}table{border-collapse:collapse}td,th{border:1px solid #aaa;padding:12px;text-align:left}th{background:#eee}</style><h1>Late delivery report</h1><p>Report date: 2026-12-08 | Highest breach rate first</p>' + body + '</html>'
        data = page.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == '__main__':
    print('Open http://localhost:8000', flush=True)
    HTTPServer(('127.0.0.1',8000), Handler).serve_forever()

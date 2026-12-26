# python objava/pregled.py [port] : otvara paket kao na serveru (početna na /, 404 stranica)
import http.server, os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paket')
class S(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a): super().__init__(*a, directory=P)
    def send_error(s, k, *a):
        if k != 404: return super().send_error(k, *a)
        b = open(os.path.join(P, '404.html'), 'rb').read(); s.send_response(404); s.send_header('Content-Type', 'text/html; charset=utf-8'); s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b)
    def log_message(s, *a): pass
http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1]) if len(sys.argv) > 1 else 4632), S).serve_forever()

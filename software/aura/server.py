"""Loopback-only prototype API. Browser requests require same origin and per-run CSRF token."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import json,pathlib,secrets,threading,math
from .assistant import Assistant
from .sim import World
ROOT=pathlib.Path(__file__).resolve().parents[1]
TOKEN=secrets.token_urlsafe(32);ASSISTANT=Assistant();WORLD=World();LOCK=threading.Lock()
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass # never log conversation or image
    def send(self,status,body,kind='application/json'):
        if isinstance(body,dict):body=json.dumps(body,allow_nan=False).encode()
        self.send_response(status);self.send_header('Content-Type',kind);self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self' blob:; frame-ancestors 'none'");self.end_headers();self.wfile.write(body)
    def valid_host(self):return self.headers.get('Host') in ('127.0.0.1:8765','localhost:8765')
    def do_GET(self):
        if not self.valid_host():return self.send(403,{'error':'Invalid host'})
        files={'/':('index.html','text/html; charset=utf-8'),'/app.js':('app.js','text/javascript; charset=utf-8'),'/style.css':('style.css','text/css; charset=utf-8')}
        if self.path=='/token':return self.send(200,{'token':TOKEN})
        if self.path in files:
            fn,kind=files[self.path];return self.send(200,(ROOT/'web'/fn).read_bytes(),kind)
        return self.send(404,{'error':'Not found'})
    def do_POST(self):
        if not self.valid_host() or self.headers.get('Origin') not in ('http://127.0.0.1:8765','http://localhost:8765') or not secrets.compare_digest(self.headers.get('X-Aura-Token',''),TOKEN):return self.send(403,{'error':'Origin or token rejected'})
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=2_100_000:raise ValueError('Invalid payload length')
            d=json.loads(self.rfile.read(n));
            if not isinstance(d,dict):raise ValueError('Expected JSON object')
            if self.path=='/ask':return self.send(200,ASSISTANT.ask(d.get('text'),d.get('image')))
            if self.path=='/sim':
                with LOCK:
                    if d.get('reset') is True:WORLD.__dict__.update(World().__dict__)
                    for k in ('enabled','visible','link','estimator'):
                        if k in d and type(d[k]) is bool:setattr(WORLD,k,d[k])
                    for k,lo,hi in [('tx',-5,5),('ty',-5,5),('obstacle',0,10),('battery',0,100)]:
                        if k in d:
                            v=float(d[k]);
                            if not math.isfinite(v):raise ValueError('Invalid number')
                            setattr(WORLD,k,max(lo,min(hi,v)))
                    return self.send(200,WORLD.step())
            return self.send(404,{'error':'Not found'})
        except (ValueError,TypeError,KeyError,ArithmeticError,SyntaxError) as e:return self.send(400,{'error':str(e)})
        except Exception:return self.send(503,{'error':'Service unavailable; check local model and configuration.'})
if __name__=='__main__':
    print('AURA local prototype: http://127.0.0.1:8765 (Ctrl+C to stop)')
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()

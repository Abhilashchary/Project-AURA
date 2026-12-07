"""Optional Pi snapshot service; isolated bench network ONLY."""
import os,secrets,io,threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer

def main():
    from picamera2 import Picamera2
    token=os.environ.get('AURA_CAMERA_TOKEN','')
    if len(token)<32:raise SystemExit('Set AURA_CAMERA_TOKEN to a random 32+ character secret')
    camera=Picamera2();camera.configure(camera.create_still_configuration(main={'size':(640,480)}));camera.start();lock=threading.Lock()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def do_GET(self):
            if not secrets.compare_digest(self.headers.get('Authorization',''),'Bearer '+token):self.send_error(403);return
            if self.path!='/frame.jpg':self.send_error(404);return
            with lock:
                buf=io.BytesIO();camera.capture_file(buf,format='jpeg');body=buf.getvalue()
            self.send_response(200);self.send_header('Content-Type','image/jpeg');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
    try:ThreadingHTTPServer(('0.0.0.0',8787),Handler).serve_forever()
    finally:camera.stop()
if __name__=='__main__':main()

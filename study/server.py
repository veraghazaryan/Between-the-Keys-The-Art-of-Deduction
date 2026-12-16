"""Local-only demo. Only explicitly listed assets are served."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json, joblib, numpy as np, pandas as pd
from rhythm import features
root = Path(__file__).resolve().parent
model, cols = joblib.load(root/'private/model.joblib')
assets = {'/':'index.html','/summary.json':'private/summary.json',
          **{'/'+name+'.png':'private/'+name+'.png' for name in ['errors','compare','explore']}}
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def reply(self,data,mime):
        self.send_response(200)
        self.send_header('Content-Type',mime)
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path not in assets:
            return self.send_error(404)
        file = root/assets[self.path]
        self.reply(file.read_bytes(),{'.html':'text/html; charset=utf-8','.json':'application/json','.png':'image/png'}[file.suffix])
    def do_POST(self):
        if self.path!='/guess' or self.headers.get('Origin')!='http://127.0.0.1:8765':
            return self.send_error(403)
        try:
            size=int(self.headers['Content-Length'])
            if not 0<size<=80000:
                raise ValueError
            pairs=np.asarray(json.loads(self.rfile.read(size)),dtype=float)
            if pairs.ndim!=2 or pairs.shape[1]!=2 or not 40<=len(pairs)<=800 or not np.isfinite(pairs).all():
                raise ValueError
            pairs=pairs[pairs[:,0].argsort()]
            holds=pairs[:,1]-pairs[:,0]
            if min(holds)<5 or max(holds)>1000:
                raise ValueError
        except (TypeError,ValueError,OverflowError):
            return self.send_error(400)
        starts=list(range(0,len(pairs)-39,40))
        if len(pairs)%40:
            starts[-1]=len(pairs)-40
        frame=pd.DataFrame([features(pairs[i:i+40]) for i in starts])
        scores=model.predict_proba(frame[cols]).mean(axis=0)
        ranked=sorted(zip(model.classes_,scores),key=lambda x:-x[1])[:3]
        self.reply(json.dumps(ranked).encode(),'application/json')
if __name__=='__main__':
    print('Open http://127.0.0.1:8765',flush=True)
    HTTPServer(('127.0.0.1',8765),Handler).serve_forever()

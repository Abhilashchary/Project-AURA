"""Local-first assistant. No access to flight APIs, shell, arbitrary files or payments."""
import ast,operator,math,os,urllib.request,json,base64,threading,pathlib
OPS={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.Mod:operator.mod}
def calc(text):
    if len(text)>100:raise ValueError('Expression too long')
    def ev(n):
        if isinstance(n,ast.Constant) and type(n.value) in (int,float) and abs(n.value)<=1e12:return n.value
        if isinstance(n,ast.UnaryOp) and type(n.op) in (ast.USub,ast.UAdd):return -ev(n.operand) if isinstance(n.op,ast.USub) else ev(n.operand)
        if isinstance(n,ast.BinOp) and type(n.op) in OPS:
            v=OPS[type(n.op)](ev(n.left),ev(n.right))
            if not math.isfinite(v) or abs(v)>1e12:raise ValueError('Result outside limits')
            return v
        raise ValueError('Only basic arithmetic is supported')
    return ev(ast.parse(text,mode='eval').body)
class Assistant:
    def __init__(self,path=None):
        self.path=pathlib.Path(path or 'aura-notes.json');self.lock=threading.Lock()
    def notes(self):
        try:return json.loads(self.path.read_text())
        except FileNotFoundError:return []
    def ask(self,text,image=None):
        if not isinstance(text,str) or not text.strip() or len(text)>4000:raise ValueError('Enter 1–4000 characters')
        text=text.strip(); lower=text.lower()
        if lower.startswith('calculate '):return {'reply':str(calc(text[10:])),'backend':'deterministic'}
        if lower.startswith('note '):
            with self.lock:
                notes=self.notes();notes.append(text[5:]);notes=notes[-100:];tmp=self.path.with_suffix('.tmp');tmp.write_text(json.dumps(notes,ensure_ascii=False));tmp.replace(self.path)
            return {'reply':'Saved locally.','backend':'deterministic'}
        if lower=='show notes':
            with self.lock:reply='\n'.join(self.notes()) or 'No notes saved.'
            return {'reply':reply,'backend':'deterministic'}
        if lower=='clear notes':
            with self.lock:self.path.unlink(missing_ok=True)
            return {'reply':'Local notes cleared.','backend':'deterministic'}
        model=os.environ.get('AURA_MODEL')
        if not model:return {'reply':'Local demo: no AI model configured. Try “calculate 12*7”, “note buy parts”, or “show notes”. To explain images or answer general questions, install a compatible local vision model and set AURA_MODEL.','backend':'demo'}
        msg={'role':'user','content':text}
        if image:
            if not isinstance(image,str) or len(image)>2_000_000:raise ValueError('Image too large')
            raw=base64.b64decode(image,validate=True)
            if not (raw.startswith(b'\xff\xd8') or raw.startswith(b'\x89PNG')):raise ValueError('JPEG or PNG required')
            msg['images']=[image]
        req=urllib.request.Request('http://127.0.0.1:11434/api/chat',data=json.dumps({'model':model,'stream':False,'messages':[{'role':'system','content':'You are AURA, a local assistant. Explain visible evidence; state uncertainty. You have no physical flight controls or external tools. Never claim to have performed actions.'},msg]}).encode(),headers={'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=90) as response:data=json.load(response)
        return {'reply':data['message']['content'],'backend':'local Ollama'}

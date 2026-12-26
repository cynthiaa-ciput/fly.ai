import sys,types
def stub(name,**kw):
    m=types.ModuleType(name)
    for k,v in kw.items(): setattr(m,k,v)
    sys.modules[name]=m; return m
def bad(*fns):
    for fn in fns:
        try: fn()
        except ValueError: continue
        raise AssertionError("no ValueError")
def load_pkg(modname,filename,pkg="pkg"):
    import importlib.util
    parts=pkg.split(".")
    for i in range(len(parts)):
        q=".".join(parts[:i+1])
        if q not in sys.modules:
            p=types.ModuleType(q); p.__path__=[]; sys.modules[q]=p
    import os; spec=importlib.util.spec_from_file_location(f"{pkg}.{modname}",os.path.join(os.path.dirname(os.path.abspath(__file__)),filename))
    m=importlib.util.module_from_spec(spec); sys.modules[f"{pkg}.{modname}"]=m; spec.loader.exec_module(m); return m

import os, tempfile, random
import numpy as np
from types import SimpleNamespace as NS
stub("flybrain",FlyBrain=object); stub("flybrain.reservoir",Trace=object,run=lambda brain,steps,encode,trace:np.ones((steps,2)))
stub("env",COMPAT_MAX=10,NUM_CANDIDATES=5,random_problem=lambda rng:[1,2,3,4,5],score_proposal=lambda c,p:(0.0,p==4))
stub("encode",Encoder=object)
import season as m
d=tempfile.mkdtemp(); tpl=os.path.join(d,"t.html"); out=os.path.join(d,"o.html")
open(tpl,"w").write("x __SEASONS_JSON__ y"); m.render_site([{"a":1}],out,tpl); assert '"a":1' in open(out).read()
brain=NS(reset=lambda seed:None); trace=NS(reset=lambda:None); encoder=NS(stimulate=lambda seat,s:([seat],s))
ep=m.run_episode(brain,trace,encoder,random.Random(0)); assert ep["proposed"]==0
bad(lambda:m.render_site([],out,tpl),lambda:m.render_site([{"a":float("nan")}],out,tpl),
 lambda:m.render_site("x",out,tpl),lambda:m.render_site([1],out,tpl),lambda:m.render_site([{}],"",tpl),
 lambda:m.render_site([{}],out,""),lambda:m.run_episode(None,trace,encoder,random.Random(0)),
 lambda:m.run_episode(brain,None,encoder,random.Random(0)),lambda:m.run_episode(brain,trace,None,random.Random(0)),
 lambda:m.run_episode(brain,trace,encoder,None))
open(tpl,"w").write("no placeholder"); bad(lambda:m.render_site([{}],out,tpl))
m.run=lambda brain,steps,encode,trace:np.full((steps,2),np.nan)
bad(lambda:m.run_episode(brain,trace,encoder,random.Random(0)))
print("ok")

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

import numpy as np
stub("flybrain"); stub("flybrain.reservoir",Readout=object)
stub("flytalk",BIN_S=0.1,CONTEXTS={},NAMES=["a","b"],sound_of=lambda *a:None,speak=lambda *a,**k:None,windows=lambda dt:(1,1))
import decode as m
assert np.all(m.bin_envelope(np.ones((2,10)),0.02)==5)
class R:
    def predict(self,feats): return np.array([[0.25,0.75]])
assert m.caption(R(),np.ones(10),0.02)==("b",0.75)
class Bad:
    def __init__(self,p): self.p=p
    def predict(self,feats): return np.array([self.p])
bad(lambda:m.bin_envelope(np.ones((2,7)),0.02),lambda:m.bin_envelope(np.ones(10),0.02),
 lambda:m.bin_envelope(np.array([[float("nan")]*10]),0.02),lambda:m.bin_envelope(-np.ones((1,10)),0.02),
 lambda:m.bin_envelope(np.ones((1,10),bool),0.02),lambda:m.bin_envelope([[1]*10],0.02),
 lambda:m.bin_envelope(np.ones((1,10)),0),lambda:m.bin_envelope(np.ones((1,10)),float("nan")),
 lambda:m.bin_envelope(np.ones((1,10)),0.02,bin_s=-1),lambda:m.bin_envelope(np.ones((0,10)),0.02),
 lambda:m.caption(Bad([float("nan"),0.5]),np.ones(10),0.02),
 lambda:m.caption(Bad([-1.0,2.0]),np.ones(10),0.02),
 lambda:m.caption(Bad([0.5]),np.ones(10),0.02),
 lambda:m.caption(Bad([True,False]),np.ones(10),0.02),
 lambda:m.caption(R(),np.ones((2,10)),0.02),lambda:m.caption(R(),np.array([float("nan")]*10),0.02),
 lambda:m.caption(None,np.ones(10),0.02))
print("ok")

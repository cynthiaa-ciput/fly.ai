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
import stats as m
assert m.sign_flip([1,2,3]).p==0.25
assert np.allclose(m.holm([0.01,0.04]),[0.02,0.04])
assert np.allclose(m.bh([0.01,0.04]),[0.02,0.04])
assert np.isnan(m.holm([float("nan"),0.01])[0])
bad(lambda:m.sign_flip([True,False]),lambda:m.sign_flip(["1","2"]),lambda:m.sign_flip([[1,2],[3,4]]),
 lambda:m.sign_flip("12"),lambda:m.sign_flip(None),lambda:m.sign_flip([1+0j,2]),
 lambda:m.sign_flip([1]*20,n_perm=1.5),lambda:m.sign_flip([1]*20,n_perm=True),
 lambda:m.sign_flip([1]*20,seed=-1),lambda:m.sign_flip([1]*20,seed="x"),lambda:m.sign_flip([1,2],seed=1.5),
 lambda:m.holm(np.array([True,False])),lambda:m.bh(["0.1",0.5]),lambda:m.holm([0.1+0j]),lambda:m.bh("ab"),
 lambda:m.holm(None))
print("ok")

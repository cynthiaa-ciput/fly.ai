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
lo,hi=m.wilson(0,10); assert lo==0 and 0<hi<1
lo,hi=m.wilson(5,10); assert lo<0.5<hi
assert np.isnan(m.wilson(0,0)[0])
assert bool(m.settled(1.0,1.1,1.0)) and not bool(m.settled(1.0,2.0,1.0))
bad(lambda:m.wilson(True,10),lambda:m.wilson(1.5,10),lambda:m.wilson("1",10),lambda:m.wilson(float("nan"),10),
 lambda:m.wilson(1,float("inf")),lambda:m.wilson(1,10,z=float("inf")),lambda:m.wilson(1,10,z="2"),
 lambda:m.wilson(1,10,z=True),lambda:m.wilson(np.array([True,False]),np.array([10,10])),lambda:m.wilson(None,10),
 lambda:m.settled(float("nan"),1,1),lambda:m.settled(1,1,-1),lambda:m.settled("1",1,1),
 lambda:m.settled(1,1,1,tol=(float("nan"),0.2)),lambda:m.settled(1,1,1,tol=(0.25,)),
 lambda:m.settled(1,1,1,tol="ab"),lambda:m.settled(1,1,1,tol=(-0.1,0.2)),lambda:m.settled(True,1,1))
print("ok")

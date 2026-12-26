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

import env as m
assert m.score_proposal([1,9,3],1)==(0.0,True)
r,ok=m.score_proposal([1,9,3],0); assert not ok and r==-13.0
bad(lambda:m.score_proposal([1,9,3],-1),lambda:m.score_proposal([1,9,3],True),
 lambda:m.score_proposal([1,9,3],1.0),lambda:m.score_proposal([1,9,3],3),
 lambda:m.score_proposal([],0),lambda:m.score_proposal([1,True,3],1),
 lambda:m.score_proposal([1,float("nan"),3],1),lambda:m.score_proposal([1,11,3],1),
 lambda:m.score_proposal([1,-1,3],1),lambda:m.score_proposal("193",1),lambda:m.score_proposal(None,0))
print("ok")

import sys, types, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _n in ("requests",):
    if _n not in sys.modules:
        _m=types.ModuleType(_n); _m.Session=object; _m.RequestException=Exception; _m.HTTPError=Exception; sys.modules[_n]=_m
import chain
chain._post=lambda payload,timeout=None: {"result":"0x1"}
assert chain.rpc("eth_call",[])=="0x1"
for body in ("error",["error"],{"error":"boom"},{}):
    chain._post=lambda payload,timeout=None,b=body: b
    try:
        chain.rpc("eth_call",[]); raise AssertionError(body)
    except RuntimeError:
        pass
print("ok")

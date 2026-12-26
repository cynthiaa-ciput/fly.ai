import sys, types, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _n in ("requests",):
    if _n not in sys.modules:
        _m=types.ModuleType(_n); _m.Session=object; _m.RequestException=Exception; _m.HTTPError=Exception; sys.modules[_n]=_m
import minds
assert minds.situation({"target":{"move":0.5},"threat":{"move":-0.2},"wind":{"chop":0.1}},0.25)==[0.5,-0.2,0.1,0.25]
assert minds.situation(None,float("nan"))==[0.0,0.0,0.0,0.0]
assert minds.situation({"target":"x","wind":{}},0.5)==[0.0,0.0,0.0,0.5]
print("ok")

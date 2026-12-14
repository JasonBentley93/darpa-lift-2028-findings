"""Run the stand-rotor FEA for one geometry version and material.
usage: python3 fea_run.py <tag> <material> <keys> [macro overrides as KEY=VALUE ...]
  tag: output prefix (e.g. v6chk, v7)      material: PETG_HF | PAHT_CF      keys: AB, A or B
Writes fea_<tag>_<material>.json with hover / 10 kW / proof (1.2 x 10 kW) metrics for each rotor (FEA_CASES=hover,...
selects). Needs DLC_6in_Rotors_v7.FCMacro, coax_duct_model.py, stand.py and fea7.py in the same folder.
Dec 13 runs:  FEA_CASES=hover python3 fea_run.py v6chk PETG_HF AB TE_FRAC=0.035 TE_MARGIN=0.0 TE_BLEND_X0=None SAND_ALLOWANCE_MM=0.0
              (v6 rebuild; the run itself used the macro before its bead-edge and sanding parameters, with TE_MIN_MM=0)
              FEA_CASES=hover python3 fea_run.py v7 PAHT_CF A   and   ... v7b PAHT_CF B   (v7 without the sanding allowance)"""
import os, sys, json, math, pickle, ast
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import fea7, stand as st

HERE = os.path.dirname(os.path.abspath(__file__))
tag, matname, keys = sys.argv[1], sys.argv[2], sys.argv[3]
over = {}
for kv in sys.argv[4:]:
    k, v = kv.split("=", 1); over[k] = ast.literal_eval(v)
mat = fea7.MATERIALS[matname]
# BEMT spanwise loads at the stand loaded-hover trim
s, t, b, d = st.hover(st.S)
secA, secB = st.sections(s, t, b, d)
bemt = {"A": dict(r=secA["r"].tolist(), dT=secA["dT"].tolist(), dQ=secA["dQ"].tolist()),
        "B": dict(r=secB["r"].tolist(), dT=secB["dT"].tolist(), dQ=secB["dQ"].tolist())}
M = fea7.load_macro(os.path.join(HERE, "DLC_6in_Rotors_v7.FCMacro"), **over)
run = os.path.join(HERE, "fea_" + tag); os.makedirs(run, exist_ok=True)
out_path = os.path.join(HERE, "fea_%s_%s.json" % (tag, matname))
res = json.load(open(out_path)) if os.path.exists(out_path) else []
done = {r["job"] for r in res}
RPM = {"A": (15230.0, 16780.0), "B": (15016.8, 16545.0)}
for key in keys:
    pk = os.path.join(run, "mesh_%s.pkl" % key)
    if os.path.exists(pk):
        m = pickle.load(open(pk, "rb"))
    else:
        m = fea7.build_sector(M, key)
        pickle.dump(m, open(pk, "wb"))
    print(key, "mesh: %d nodes, %d tets, %.0f s; rotor volume %.0f mm3 -> %.2f g PETG(1.27) / %.2f g PAHT-CF(1.06)"
          % (len(m["X"]), len(m["tets"]), m["mesh_s"], m["rotor_vol"], m["rotor_vol"] * 1.27e-3,
             m["rotor_vol"] * 1.06e-3), flush=True)
    CASES = os.environ.get("FEA_CASES", "hover,10kW,proof").split(",")
    for case, rpm in [c for c in (("hover", RPM[key][0]), ("10kW", RPM[key][1]), ("proof", 1.2 * RPM[key][1])) if c[0] in CASES]:
        job = "%s_%s_%s_%s" % (tag, key, case, matname)
        if job in done:
            continue
        r = fea7.solve(m, run, job, rpm, mat, bemt[key])
        r.update(key=key, case=case, material=matname, sf_xy=mat["sxy"] / r["junc_p1"], sf_z=mat["sz"] / max(r["szz"], 1e-9),
                 rotor_volume_mm3=m["rotor_vol"])
        res.append(r); json.dump(res, open(out_path, "w"), indent=1)
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
print("done", out_path)

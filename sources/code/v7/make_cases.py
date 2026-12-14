"""Build the 2D section case list (stand rotors A, B and the flight blades at 0.75 R, hover operating point).
Writes cases_<set>.json for cfd2d.py. Run inside the project environment (needs shapely)."""
import sys, json, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sections as sx

HERE = os.path.dirname(os.path.abspath(__file__))
op = json.load(open(os.path.join(HERE, "op_points.json")))


def opx(kind, rot, x):
    sec = op["stand" if kind == "stand" else "full"][rot]; xs = np.array(sec["x"])
    return float(np.interp(x, xs, sec["W"])), float(np.interp(x, xs, sec["alpha_deg"]))


def case(name, rot, kind, x, poly, smooth, model="SST", **kw):
    st = sx.station(rot, x, sx.STAND_S if kind == "stand" else 1.0)
    W, a = opx(kind, rot, x)
    d = dict(name=name, rotor=rot, kind=kind, x=x, chord=st["c"], tc=st["tc"], theta=st["theta"], W=W, alpha=a,
             poly=np.asarray(poly).round(6).tolist(), smooth=smooth, model=model,
             s0=0.004 if kind == "stand" else 0.005, g=0.18 if kind == "stand" else 0.22, niter=1600)
    d.update(kw)
    return d


def build(rot, x=0.75, x0=0.6, te_abs=0.40):
    """The Dec 13 Spalart-Allmaras set (the SST-LM design runs used the same geometry with model "SSTLM", niter 2000)."""
    out = []
    S = sx.station(rot, x, sx.STAND_S); F = sx.station(rot, x, 1.0)
    dS, _ = sx.section(S["tc"], S["c"], "flight")
    dF, _ = sx.section(F["tc"], F["c"], "flight")
    v6, _ = sx.section(S["tc"], S["c"], "v6")
    aft, _ = sx.section(S["tc"], S["c"], "aft", te_abs=te_abs, x0=x0)          # first v7 trial: 0.40 mm edge
    bS = sx.build_beta(rot, x, "stand"); bF = sx.build_beta(rot, x, "flight")
    bead, _ = sx.section(S["tc"], S["c"], "bead", beta=bS, x0=x0)             # v7 final: bead-limited edge
    tag = "%s%02d" % (rot, round(100 * x))
    SA = dict(niter=1800)
    out += [case(tag + "_S_designSA", rot, "stand", x, dS, True, "SA", **SA),
            case(tag + "_S_te40aftSA", rot, "stand", x, aft, True, "SA", **SA),
            case(tag + "_S_tebeadSA", rot, "stand", x, bead, True, "SA", **SA),
            case(tag + "_S_print08beadSA", rot, "stand", x, sx.printed(bead, bS, 0.08, S["c"]), False, "SA", **SA),
            case(tag + "_F_designSA", rot, "flight", x, dF, True, "SA", **SA),
            case(tag + "_F_print08SA", rot, "flight", x, sx.printed(dF, bF, 0.08, F["c"]), False, "SA", **SA),
            case(tag + "_S_print16beadSA", rot, "stand", x, sx.printed(bead, bS, 0.16, S["c"]), False, "SA", **SA),
            case(tag + "_S_v6SA", rot, "stand", x, v6, True, "SA", **SA)]
    if rot == "A":   # 0.40 mm edge printed at 0.08 mm (run for A only, before the bead-limited edge)
        out.append(case(tag + "_S_print08SA", rot, "stand", x, sx.printed(aft, bS, 0.08, S["c"]), False, "SA", **SA))
    return out


if __name__ == "__main__":
    # one queue per rotor (run two workers: python3 cfd2d.py cases_sa_A.json results2d_sa_A.jsonl, and B)
    for rot in "AB":
        c = build(rot)
        json.dump(c, open(os.path.join(HERE, "cases_sa_%s.json" % rot), "w"))
        print(rot, [x["name"] for x in c])

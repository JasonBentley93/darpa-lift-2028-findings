"""Rotor-level effect of the as-printed sections (BEMT, coax_duct_model.py unchanged).
The 2D CFD at 0.75 R gives, for each variant, Cl and Cd at the hover operating angle. Relative to the same rotor's smooth
design section at the same Reynolds number:
    cd_factor = Cd_variant / Cd_design,   dalpha0 = -(Cl_variant - Cl_design) / (dCl/dalpha of the model polar)
applied along the whole span of that rotor (an approximation: 0.75 R stands for the span). Stand and full size are each
compared with their own smooth design, so the Reynolds-number difference between them is in both references and cancels.
Outputs per combination: loaded-hover shaft power, thrust at the 10 kW-equivalent power, trimmed k = rpm_bot/rpm_top,
duct share, all as changes from the smooth design at the same scale."""
import json, math, sys, os, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coax_duct_model as m
import stand as st

HERE = os.path.dirname(os.path.abspath(__file__))


def load(files):
    R = {}
    for f in files:
        for L in open(os.path.join(HERE, f)):
            if L.strip():
                r = json.loads(L); R[r["name"]] = r
    return R


def cla_eff(M=0.29):
    return m.Airfoil().cl_alpha / math.sqrt(1 - M * M)


def corr(R, name, ref):
    a, b = R[name], R[ref]
    return dict(cd_factor=a["Cd"] / b["Cd"], dalpha0_deg=-math.degrees((a["Cl"] - b["Cl"]) / cla_eff()))


def perf(scale, ca=None, cb=None):
    afa = st.PrintedAirfoil(**ca) if ca else None
    afb = st.PrintedAirfoil(**cb) if cb else None
    h, *_ = st.hover(scale, afa, afb)
    p, *_ = st.at_power(scale, afa, afb)
    return dict(P_hover=h["P"], k=h["k"], T_P0=p["T"], duct=h["Td"] / h["T"], Qt=h["Qt"], rpm_t=h["Om_t"] * 30 / math.pi)


def table(R, combos):
    """combos: (label, scale 'stand'|'flight', A variant suffix or None, B variant suffix or None); variant names are
    '<rot>75_<S|F>_<suffix>', compared with '<rot>75_<S|F>_designSA'."""
    out = {}
    base = {"stand": perf(st.S), "flight": perf(1.0)}
    for label, scale_kind, va, vb in combos:
        sc = st.S if scale_kind == "stand" else 1.0
        t = "S" if scale_kind == "stand" else "F"
        ca = corr(R, "A75_%s_%s" % (t, va), "A75_%s_designSA" % t) if va else None
        cb = corr(R, "B75_%s_%s" % (t, vb), "B75_%s_designSA" % t) if vb else None
        p = perf(sc, ca, cb); b0 = base[scale_kind]
        out[label] = dict(scale=scale_kind, A=va, B=vb, corrA=ca, corrB=cb,
                          dP_hover_pct=100 * (p["P_hover"] / b0["P_hover"] - 1), dT_P0_pct=100 * (p["T_P0"] / b0["T_P0"] - 1),
                          k=p["k"], dk=p["k"] - b0["k"], duct=p["duct"], P_hover_W=p["P_hover"], T_P0_N=p["T_P0"],
                          rpm_top=p["rpm_t"], Q_top=p["Qt"])
    return base, out


if __name__ == "__main__":
    R = load([f for f in os.listdir(HERE) if f.startswith("results2d_sa") and f.endswith(".jsonl")])
    want = [("stand v6 (3.5% c edge, smooth)", "stand", "v6SA", "v6SA"),
            ("stand v7 trial 0.40 mm edge, smooth", "stand", "te40aftSA", "te40aftSA"),
            ("stand v7 bead edge, smooth (sanded)", "stand", "tebeadSA", "tebeadSA"),
            ("stand v7 as printed, 0.08 mm layers", "stand", "print08beadSA", "print08beadSA"),
            ("stand v7 as printed, 0.16 mm layers", "stand", "print16beadSA", "print16beadSA"),
            ("flight as printed flat, 0.08 mm layers", "flight", "print08SA", "print08SA")]
    have = {k for k in R if "error" not in R[k]}
    combos = [w for w in want if {"A75_%s_%s" % ("S" if w[1] == "stand" else "F", w[2]),
                                  "B75_%s_%s" % ("S" if w[1] == "stand" else "F", w[3])} <= have]
    base, out = table(R, combos)
    print("base", {k: {kk: round(vv, 4) for kk, vv in v.items()} for k, v in base.items()})
    for k, v in out.items():
        print("%-42s dP_hover %+6.2f%%  dT@P0 %+6.2f%%  k %.4f (dk %+.4f)  duct %.3f  corrA %s  corrB %s" %
              (k, v["dP_hover_pct"], v["dT_P0_pct"], v["k"], v["dk"], v["duct"],
               {a: round(b, 3) for a, b in (v["corrA"] or {}).items()}, {a: round(b, 3) for a, b in (v["corrB"] or {}).items()}))
    json.dump(dict(base=base, combos=out), open(os.path.join(HERE, "bemt_printed.json"), "w"), indent=1)

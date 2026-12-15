"""Force analysis of the 6 in stand rotor-variant CFD (design log section 13, "3D CFD of the v7 and v6 rotors", Dec 14, 2026).

Compares D0 (v4 rotors), V6 (v6 rotors, root fillets) and V7 (v7 rotors, bead-limited trailing edge), all in the D0 duct
at 15,230 / 15,016.78 rpm. Reads postProcessing/forces_*/0/forces.dat of each case, averages the last 150 iterations,
and writes:
  cfd_rotor_variants_summary.csv   thrust, torque, power, duct share and a rough balanced speed ratio per case
  cfd_rotor_variants_changes.csv   percent changes V6 vs D0, V7 vs V6, V7 vs D0
  images/cfd_rotor_variants_D0_V6_V7.png   convergence (a, b) and component changes (c)

Usage: python cfd_rotor_variants.py [cfd_folder]
The cfd folder defaults to the parent of this script's folder (DLC_6in_stand/cfd, with the script in cfd/scripts).
Needs numpy, pandas and matplotlib.
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

CFD = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
CASES = {"D0": "cases", "V6": "cases_V6", "V7": "cases_V7"}
PARTS = ["rotorTop", "rotorBot", "duct", "centrebody"]
RPM_T, RPM_B = 15230.0, 15016.78
OM_T, OM_B = RPM_T * 2 * np.pi / 60, RPM_B * 2 * np.pi / 60
K0 = RPM_B / RPM_T
NAVG = 150

NUM = r"[-+0-9.eE]+"
PAT = re.compile(r"^\s*(%s)\s+\(\((%s) (%s) (%s)\) \((%s) (%s) (%s)\)\)\s+\(\((%s) (%s) (%s)\) \((%s) (%s) (%s)\)\)" % ((NUM,) * 13))
COLS = ["it", "Fpx", "Fpy", "Fpz", "Fvx", "Fvy", "Fvz", "Mpx", "Mpy", "Mpz", "Mvx", "Mvy", "Mvz"]


def read_forces(case, part):
    f = CFD / case / "case" / "postProcessing" / ("forces_" + part) / "0" / "forces.dat"
    rows = [[float(x) for x in m.groups()] for m in (PAT.match(l) for l in open(f, encoding="utf-8", errors="replace")) if m]
    d = pd.DataFrame(rows, columns=COLS).set_index("it")
    d["Fz"] = d.Fpz + d.Fvz
    d["Mz"] = d.Mpz + d.Mvz
    return d


def summary(F, v, a, b):
    g = lambda p, c: F[v][p].loc[a:b, c].mean()
    r = dict(Ttop=g("rotorTop", "Fz"), Tbot=g("rotorBot", "Fz"), Tduct=g("duct", "Fz"), Tcb=g("centrebody", "Fz"),
             Qtop=abs(g("rotorTop", "Mz")), Qbot=abs(g("rotorBot", "Mz")))
    r["T"] = r["Ttop"] + r["Tbot"] + r["Tduct"] + r["Tcb"]
    r["Ptop"], r["Pbot"] = r["Qtop"] * OM_T, r["Qbot"] * OM_B
    r["P"] = r["Ptop"] + r["Pbot"]
    r["share"] = r["Tduct"] / r["T"]
    r["Qratio"] = r["Qtop"] / r["Qbot"]
    r["k_bal"] = K0 * np.sqrt(r["Qratio"])  # rough: torque ~ rpm^2 per rotor, interaction ignored
    return r


def rel(S, a, b):
    A, B = S.loc[a], S.loc[b]
    return {"T fixed rpm %": 100 * (A["T"] / B["T"] - 1), "P fixed rpm %": 100 * (A["P"] / B["P"] - 1),
            "P at equal T %": 100 * (A["P"] * (B["T"] / A["T"]) ** 1.5 / B["P"] - 1),
            "T at equal P %": 100 * (A["T"] * (B["P"] / A["P"]) ** (2 / 3) / B["T"] - 1),
            "Ttop %": 100 * (A["Ttop"] / B["Ttop"] - 1), "Tbot %": 100 * (A["Tbot"] / B["Tbot"] - 1),
            "Tduct %": 100 * (A["Tduct"] / B["Tduct"] - 1), "Qtop %": 100 * (A["Qtop"] / B["Qtop"] - 1),
            "Qbot %": 100 * (A["Qbot"] / B["Qbot"] - 1), "k_bal diff": A["k_bal"] - B["k_bal"]}


def main():
    F = {v: {p: read_forces(c, p) for p in PARTS} for v, c in CASES.items()}
    last = {v: (int(F[v]["rotorTop"].index.max()) - NAVG + 1, int(F[v]["rotorTop"].index.max())) for v in F}
    S = pd.DataFrame({v: summary(F, v, *last[v]) for v in F}).T
    R = pd.DataFrame({"V6 vs D0": rel(S, "V6", "D0"), "V7 vs V6": rel(S, "V7", "V6"), "V7 vs D0": rel(S, "V7", "D0")})
    for v in F:
        n = last[v][1]
        prev = summary(F, v, n - 2 * NAVG + 1, n - NAVG)
        print(v, "window", last[v], "drift vs previous window (%):",
              {k: round(100 * (S.loc[v, k] / prev[k] - 1), 3) for k in ["T", "Qtop", "Qbot", "P"]})

    tab = S[["T", "Ttop", "Tbot", "Tduct", "Tcb", "share", "Qtop", "Qbot", "Qratio", "Ptop", "Pbot", "P", "k_bal"]].copy()
    tab.columns = ["thrust_total_N", "thrust_top_N", "thrust_bottom_N", "thrust_duct_N", "thrust_centrebody_N", "duct_share",
                   "torque_top_Nm", "torque_bottom_Nm", "torque_ratio_top_bottom", "power_top_W", "power_bottom_W",
                   "shaft_power_W", "balanced_k_estimate"]
    tab.index.name = "case"
    tab.round(5).to_csv(CFD / "cfd_rotor_variants_summary.csv")
    R.round(4).to_csv(CFD / "cfd_rotor_variants_changes.csv")
    print(tab.round(4).to_string())
    print(R.round(3).to_string())

    # Figure (one page width, 7.2 in; smallest text 7 pt)
    # Methods:
    # 1. Steady 3D CFD (OpenFOAM 12, frozen-rotor MRF, k-omega SST) of the 6 in stand nacelle with the D0 duct at 15,230 / 15,017 rpm, one run per rotor set: D0 = v4 rotors, V6 = v6 rotors (root fillets), V7 = v7 rotors (one-bead trailing edge).
    # 2. Thrust is the axial force (pressure plus viscous) on each rotor, the duct (with struts, lip and diffuser) and the centre body; torque is the axial moment on each rotor.
    # 3. Shaft power = top torque x top speed + bottom torque x bottom speed.
    # 4. Every value is the mean of the last 150 solver iterations of each run.
    # 5. Panel c gives each change in percent: root fillets = V6 against D0, trailing edge = V7 against V6; power at equal thrust = P x (T_ref / T)^1.5, thrust at equal power = T x (P_ref / P)^(2/3).
    # 6. Open diamonds: the rotor-level model's prediction for the trailing-edge change (BEMT with 2D section CFD, v7 study); the model has no root fillets.
    plt.rcParams.update({"font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "xtick.labelsize": 7, "ytick.labelsize": 7,
                         "legend.fontsize": 7, "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 400,
                         "savefig.bbox": "tight", "axes.titlelocation": "left", "legend.frameon": False,
                         "xtick.direction": "out", "ytick.direction": "out"})
    C = {"D0": "#7F7F7F", "V6": "#4C72B0", "V7": "#C44E52"}
    LS = {"D0": "-", "V6": "--", "V7": "-"}
    fig = plt.figure(figsize=(7.2, 3.9))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.0, 1.55], hspace=0.5, wspace=0.62)
    axa, axb, axc = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[:, 1])
    it0 = 300
    label_dy = {"D0": -0.07, "V6": 0.02, "V7": 0.02}
    for v in ("D0", "V6", "V7"):
        tot = sum(F[v][p]["Fz"] for p in PARTS).loc[it0:]
        pw = (F[v]["rotorTop"]["Mz"].abs() * OM_T + F[v]["rotorBot"]["Mz"].abs() * OM_B).loc[it0:]
        axa.plot(tot.index, tot.values, color=C[v], ls=LS[v], lw=1.0)
        axb.plot(pw.index, pw.values, color=C[v], ls=LS[v], lw=1.0)
        axa.text(1525, S.loc[v, "T"] + label_dy[v], v, color=C[v], fontsize=8, va="center")
        axb.text(1525, S.loc[v, "P"], v, color=C[v], fontsize=8, va="center")
    for ax in (axa, axb):
        ax.axvspan(1351, 1500, color="0.9", lw=0, zorder=0)
        ax.axvspan(1151, 1300, color="0.95", lw=0, zorder=0)
        ax.set_xlim(it0, 1640)
    axa.set_ylim(25.3, 26.2)
    axb.set_ylim(615, 660)
    axa.set_ylabel("Total thrust (N)")
    axb.set_ylabel("Shaft power (W)")
    axb.set_xlabel("Solver iteration")
    axa.set_title("Runs settled", fontsize=9)
    axa.tick_params(labelbottom=False)

    rows = [("Power at equal thrust", "P at equal T %"), ("Thrust at equal power", "T at equal P %"),
            ("Shaft power, fixed rpm", "P fixed rpm %"), ("Total thrust, fixed rpm", "T fixed rpm %"),
            ("Top rotor torque", "Qtop %"), ("Bottom rotor torque", "Qbot %"), ("Top rotor thrust", "Ttop %"),
            ("Bottom rotor thrust", "Tbot %"), ("Duct thrust", "Tduct %")]
    y = np.arange(len(rows))[::-1]
    h = 0.36
    fil = [R.loc[k, "V6 vs D0"] for _, k in rows]
    te = [R.loc[k, "V7 vs V6"] for _, k in rows]
    axc.barh(y + h / 2, fil, h, color="white", edgecolor=C["V6"], hatch="////", lw=0.8, label="Root fillets (V6 vs D0)")
    axc.barh(y - h / 2, te, h, color=C["V7"], edgecolor=C["V7"], lw=0.8, label="Thinner trailing edge (V7 vs V6)")
    # model prediction for the trailing edge (v7 study, rotor-level table): v7 sanded minus v6
    pred = {"P at equal T %": 0.2 - 1.8, "T at equal P %": -0.1 - (-1.2)}
    for i, (_, k) in enumerate(rows):
        if k in pred:
            axc.plot(pred[k], y[i] - h / 2, marker="D", ms=5, mfc="white", mec="black", mew=0.9, ls="none", zorder=4,
                     label="Model prediction, trailing edge" if k == "P at equal T %" else None)
    axc.axvline(0, color="black", lw=0.6)
    axc.set_yticks(y)
    axc.set_yticklabels([r for r, _ in rows])
    axc.set_xlabel("Change (%)")
    axc.set_xlim(-6.5, 5.5)
    axc.text(te[0] - 0.15, y[0] - h / 2, "%.1f%%" % te[0], ha="right", va="center", fontsize=7, color=C["V7"])
    axc.set_title("Trailing edge saves %.1f%% power at equal thrust" % -te[0], fontsize=9)
    axc.legend(loc="upper left", bbox_to_anchor=(-0.02, -0.15), ncol=1, fontsize=7, handlelength=1.6)
    for ax, letter, dx in ((axa, "a", -0.34), (axb, "b", -0.34), (axc, "c", -0.6)):
        ax.text(dx, 1.02, letter, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom", ha="left")
    out = CFD / "images" / "cfd_rotor_variants_D0_V6_V7.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out)
    plt.close(fig)
    print("wrote", out.name, "and the two CSVs")


if __name__ == "__main__":
    main()

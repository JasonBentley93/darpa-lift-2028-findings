"""Roughness calibration for the laptop 3D CFD (CfdOF, k-omega SST, wall functions, about 0.31 mm cells on the blades):
the same 0.75 R stand sections (v7 bead-limited trailing edge, smooth geometry) on a 2D mesh with 0.31 mm wall
cells, SST with wall functions, smooth (nutkWallFunction, Ks = 0) and rough (nutkRoughWallFunction, Cs 0.5) for a range of
equivalent sand-grain heights Ks, to find the Ks whose drag increase matches the resolved as-printed section
(Spalart-Allmaras, 0.08 mm layers). Result (Dec 13): none does; Ks up to 150 um adds 11-24% against about 56% resolved."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sections as sx
from make_cases import case

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
for rot in "AB":
    S = sx.station(rot, 0.75, sx.STAND_S)
    aft, _ = sx.section(S["tc"], S["c"], "bead", beta=sx.build_beta(rot, 0.75, "stand"), x0=0.6)
    for ks_um in (0, 20, 40, 70, 100, 150):
        out.append(case("%s75_WF_ks%03d" % (rot, ks_um), rot, "stand", 0.75, aft, True, "SST",
                        ks=ks_um * 1e-6, s0=0.31, g=0.15, niter=1500))
json.dump(out, open(os.path.join(HERE, "cases_calib.json"), "w"))
print(len(out), [c["name"] for c in out])

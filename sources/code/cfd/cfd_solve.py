# Write the CfdOF solver case, then add what CfdOF's menus don't offer: two MRF zones (counter-rotating),
# MRFnoSlip on the rotor walls, and force/torque logging per patch. Then start Allrun.bat in the background.
# Dec 13, 2026: VARIANT "V7R" also sets rough-wall turbulence boundary conditions on both rotors: nut ->
# nutkRoughWallFunction with equivalent sand-grain height KS_M. The 2D calibration (design log section 13, "Rotors v7") found
# that this model reaches only about 20-40% of the resolved layer-step drag increase, so V7R is a lower bound and is not queued by default.
# All other variants keep CfdOF's smooth wall functions.
import os, re, json, math, FreeCAD as App
from CfdOF import CfdTools
from CfdOF.Solve import CfdCaseWriterFoam
CFD = os.path.join(os.path.expanduser("~"), "Documents", "DLC_6in_stand", "cfd")
VARIANT = App.ParamGet("User parameter:BaseApp/DLC").GetString("VARIANT", "D0") or "D0"
KS_M = {"A": 150e-6, "B": 150e-6}   # V7R only (not queued by default): equivalent sand-grain roughness (m). A lower bound:
                                    # in 2D this adds 11-24% section drag against about 56% for the resolved 0.08 mm
                                    # layer steps (design log section 13, "Rotors v7")
CS = 0.5                         # roughness constant (OpenFOAM default)
doc = App.getDocument("DLC_6in_CFD_%s_AB" % VARIANT)
an = [o for o in doc.Objects if o.Name.startswith("CfdAnalysis")][0]
CfdTools.setActiveAnalysis(an)
w = CfdCaseWriterFoam.CfdCaseWriterFoam(an)
w.writeCase()
case = w.case_folder
# Operating point: A/B trimmed at the loaded-hover equivalent in the BEMT model (duct_variants_6in.py, D0):
RPM_TOP, RPM_BOT = 15230.0, 15230.0 * 0.986      # top CCW seen from +Z, bottom CW
ZR_T, ZR_B, HZB, HZT, RZONE = 0.0278, -0.0208, -0.0123, 0.0053, 0.0759   # m
top = (ZR_T + HZB - 0.0002, ZR_T + HZT + 0.0014)   # 15.3 .. 34.5 mm
bot = (ZR_B + HZB - 0.0014, ZR_B + HZT + 0.0002)   # -34.5 .. -15.3 mm
hdr = 'FoamFile\n{\n    format      ascii;\n    class       dictionary;\n    object      %s;\n}\n\n'
open(os.path.join(case, "constant", "MRFProperties"), "w").write(hdr % "MRFProperties" + """
MRF_top
{
    cellZone    rotorTopZone;
    origin      (0 0 0);
    axis        (0 0 1);
    omega       %.1f [rpm];
}

MRF_bot
{
    cellZone    rotorBotZone;
    origin      (0 0 0);
    axis        (0 0 -1);
    omega       %.1f [rpm];
}
""" % (RPM_TOP, RPM_BOT))
open(os.path.join(case, "system", "topoSetDict.MRF"), "w").write(hdr % "topoSetDict" + """
actions
(
    { name rotorTopSet; type cellSet; action new; source cylinderToCell; point1 (0 0 %.5f); point2 (0 0 %.5f); radius %.5f; }
    { name rotorTopZone; type cellZoneSet; action new; source setToCellZone; set rotorTopSet; }
    { name rotorBotSet; type cellSet; action new; source cylinderToCell; point1 (0 0 %.5f); point2 (0 0 %.5f); radius %.5f; }
    { name rotorBotZone; type cellZoneSet; action new; source setToCellZone; set rotorBotSet; }
);
""" % (top[0], top[1], RZONE, bot[0], bot[1], RZONE))
fo = ""
for p in ("rotorTop", "rotorBot", "duct", "centrebody"):
    fo += """
forces_%s
{
    type            forces;
    libs            ("libforces.so");
    writeControl    timeStep;
    writeInterval   1;
    log             false;
    patches         (%s);
    rho             rhoInf;
    rhoInf          1.225;
    CofR            (0 0 0);
}
""" % (p, p)
fo += """
yPlusDLC
{
    type            yPlus;
    libs            ("libfieldFunctionObjects.so");
    writeControl    writeTime;
}
"""
open(os.path.join(case, "system", "functionsDLC"), "w").write(fo)
cd = os.path.join(case, "system", "controlDict"); s = open(cd).read()
if "functionsDLC" not in s:
    s = re.sub(r"(\nfunctions\s*\{)", r'\1\n    #include "functionsDLC"\n', s, count=1)
    open(cd, "w").write(s)
uf = os.path.join(case, "0", "U"); s = open(uf).read()
for p, zn in (("rotorTop", "MRF_top"), ("rotorBot", "MRF_bot")):
    s, n = re.subn(r"(\n\s*%s\s*\n\s*\{)[^{}]*(\})" % p, r"\1\n        type            MRFnoSlip;\n        MRFZoneName     %s;\n    \2" % zn, s, count=1)
    if n != 1:
        raise RuntimeError("could not set MRFnoSlip on " + p)
open(uf, "w").write(s)
if VARIANT == "V7R":
    nf = os.path.join(case, "0", "nut"); s = open(nf).read()
    for p, key in (("rotorTop", "A"), ("rotorBot", "B")):
        s, n = re.subn(r"(\n\s*%s\s*\n\s*\{)[^{}]*(\})" % p,
                       r"\1\n        type            nutkRoughWallFunction;\n        Ks              uniform %.3e;\n"
                       r"        Cs              uniform %.2f;\n        value           uniform 0;\n    \2" % (KS_M[key], CS), s, count=1)
        if n != 1:
            raise RuntimeError("could not set the rough wall on " + p)
    open(nf, "w").write(s)
    print("rough rotor walls: Ks A %.1f um, B %.1f um, Cs %.2f" % (1e6 * KS_M["A"], 1e6 * KS_M["B"], CS))
ar = os.path.join(case, "Allrun.ps1"); s = open(ar).read()
if "topoSetDict.MRF" not in s:
    s = s.replace("runCommand createPatch -overwrite", "runCommand createPatch -overwrite\n\n# MRF cell zones (added for the DLC rotor case)\nrunCommand topoSet -dict system/topoSetDict.MRF", 1)
    s = s.replace("""if( !(Test-Path -PathType Container processor0) )
{
    runCommand decomposePar -force
}""", "runCommand decomposePar -force")
    open(ar, "w").write(s)
json.dump({"case": case, "rpm_top": RPM_TOP, "rpm_bot": RPM_BOT, "zone_top_m": top, "zone_bot_m": bot, "zone_r_m": RZONE,
           "variant": VARIANT, "rough_Ks_m": KS_M if VARIANT == "V7R" else None},
          open(os.path.join(CFD, "solve_setup_%s.json" % VARIANT), "w"), indent=1)
fs = os.path.join(case, "system", "fvSolution"); t = open(fs).read()
open(fs, "w").write(t.replace("nNonOrthogonalCorrectors 5;", "nNonOrthogonalCorrectors 1;", 1))
P = App.ParamGet("User parameter:BaseApp/DLC"); P.SetString("BG_DIR", case); P.SetString("BG_BAT", "Allrun.bat")
print("solver case written:", case)

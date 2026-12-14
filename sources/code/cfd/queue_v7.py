# Dec 13, 2026: set up and queue the rotor-variant 3D CFD runs (design log section 13, "Rotors v7").
# V7  = v7 rotors (PAHT-CF / bead-limited trailing edge), smooth walls (= sanded blades) -> trailing-edge effect against V6
# V6  = v6 rotors (root fillets, 0.2 mm-nozzle trailing edge), smooth -> also closes the open "CFD with flared roots" item
# V7R (v7 with rough rotor walls) is available but not queued: the 2D calibration showed that the sand-grain rough-wall
# model cannot represent the printed layer steps (Ks 150 um adds 11-24% section drag, the resolved steps add about 56%,
# mostly pressure drag); a V7R result would understate the as-printed penalty.
# All in the D0 duct at the Dec 7 operating point (15,230 / 15,017 rpm). Run from the FreeCAD Python console with CfdOF:
#   exec(open(r"C:\Users\<you>\Documents\DLC_6in_stand\cfd\scripts\queue_v7.py").read())
# It builds each variant's geometry and cases in FreeCAD (a few minutes each), then starts one background PowerShell job
# that meshes and solves them one after the other (several hours each on 12 cores). Progress: cfd\queue_v7_log.txt.
# Needs rotors_v6\ and rotors_v7\ (A_top_CCW.step, B_bottom_CW.step) from the v6 and v7 rotor macros.
import os, json, subprocess, FreeCAD as App
from CfdOF import CfdTools
CFD = os.path.join(os.path.expanduser("~"), "Documents", "DLC_6in_stand", "cfd")
S = os.path.join(CFD, "scripts")
VARIANTS = ["V7", "V6"]
def X(n):
    exec(compile(open(os.path.join(S, n), encoding="utf-8").read(), n, "exec"), {"__name__": "__main__"})
P = App.ParamGet("User parameter:BaseApp/DLC")
for v in VARIANTS:
    P.SetString("VARIANT", v)
    X("variant_setup.py")
P.SetString("VARIANT", "D0")
log = os.path.join(CFD, "queue_v7_log.txt")
lines = ['$ErrorActionPreference = "Continue"', '"queue start $(Get-Date)" | Out-File -Append "%s"' % log,
         'while (Get-Process foamRun -ErrorAction SilentlyContinue) { Start-Sleep 30 }']
for v in VARIANTS:
    base = os.path.join(CFD, "cases_" + v)
    for sub, bat in (("meshCase", "Allmesh.bat"), ("case", "Allrun.bat")):
        dd = os.path.join(base, sub)
        lines += ['"%s %s start $(Get-Date)" | Out-File -Append "%s"' % (v, bat, log),
                  'Set-Location "%s"' % dd,
                  '[Environment]::CurrentDirectory = "%s"' % dd,
                  '& cmd.exe /V:ON /C "cd /d `"%s`" && call `"%s`"" *> "%s"' % (dd, os.path.join(dd, bat), os.path.join(dd, "log.%s_console" % bat.split(".")[0])),
                  '"%s %s done $(Get-Date) exit $LASTEXITCODE" | Out-File -Append "%s"' % (v, bat, log)]
lines.append('"queue done $(Get-Date)" | Out-File -Append "%s"' % log)
ps = os.path.join(CFD, "queue_v7.ps1")
open(ps, "w").write("\r\n".join(lines) + "\r\n")
env = dict(os.environ); env.update(CfdTools.getRunEnvironment()); env.pop("NoDefaultCurrentDirectoryInExePath", None)
p = subprocess.Popen(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps], cwd=CFD, env=env,
                     stdout=open(os.path.join(CFD, "queue_v7_console.txt"), "w"), stderr=subprocess.STDOUT, creationflags=0x00000200 | 0x08000000)
json.dump({"pid": p.pid, "script": ps, "variants": VARIANTS}, open(os.path.join(CFD, "queue_v7.json"), "w"))
print("queue started", p.pid, VARIANTS)

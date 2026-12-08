# Queue: after the D0 solve exits, mesh + solve G2, then mesh + solve L1. Runs as one background PowerShell job.
import os, json, subprocess, FreeCAD as App
from CfdOF import CfdTools
CFD = os.path.join(os.path.expanduser("~"), "Documents", "DLC_6in_stand", "cfd")
d0 = json.load(open(os.path.join(CFD, "cases", "case", "bg_Allrun.json")))
try:
    old = json.load(open(os.path.join(CFD, "queue.json")))
    subprocess.run(["taskkill", "/T", "/F", "/PID", str(old["pid"])], capture_output=True, creationflags=0x08000000)
except Exception:
    pass
lines = ['$ErrorActionPreference = "Continue"',
         '"queue start $(Get-Date)" | Out-File -Append "%s"' % os.path.join(CFD, "queue_log.txt"),
         'try { Wait-Process -Id %d -ErrorAction Stop } catch {}' % d0["pid"],
         'while (Get-Process foamRun -ErrorAction SilentlyContinue) { Start-Sleep 30 }']
for v in ("G2", "L1"):
    base = os.path.join(CFD, "cases_" + v)
    for sub, bat in (("meshCase", "Allmesh.bat"), ("case", "Allrun.bat")):
        dd = os.path.join(base, sub)
        lines += ['"%s %s start $(Get-Date)" | Out-File -Append "%s"' % (v, bat, os.path.join(CFD, "queue_log.txt")),
                  'Set-Location "%s"' % dd,
                  '[Environment]::CurrentDirectory = "%s"' % dd,
                  '& cmd.exe /V:ON /C "cd /d `"%s`" && call `"%s`"" *> "%s"' % (dd, os.path.join(dd, bat), os.path.join(dd, "log.%s_console" % bat.split(".")[0])),
                  '"%s %s done $(Get-Date) exit $LASTEXITCODE" | Out-File -Append "%s"' % (v, bat, os.path.join(CFD, "queue_log.txt"))]
lines.append('"queue done $(Get-Date)" | Out-File -Append "%s"' % os.path.join(CFD, "queue_log.txt"))
ps = os.path.join(CFD, "queue_G2_L1.ps1")
open(ps, "w").write("\r\n".join(lines) + "\r\n")
env = dict(os.environ); env.update(CfdTools.getRunEnvironment()); env.pop("NoDefaultCurrentDirectoryInExePath", None)
p = subprocess.Popen(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps], cwd=CFD, env=env,
                     stdout=open(os.path.join(CFD, "queue_console.txt"), "w"), stderr=subprocess.STDOUT, creationflags=0x00000200 | 0x08000000)
json.dump({"pid": p.pid, "script": ps}, open(os.path.join(CFD, "queue.json"), "w"))
print("queue started", p.pid)

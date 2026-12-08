# Background launcher for CfdOF .bat run scripts (Allmesh.bat / Allrun.bat). Usage: set BG_DIR, BG_BAT then X('bg.py')
import os, json, subprocess, FreeCAD as App
from CfdOF import CfdTools
d, bat = App.ParamGet("User parameter:BaseApp/DLC").GetString("BG_DIR"), App.ParamGet("User parameter:BaseApp/DLC").GetString("BG_BAT")
env = dict(os.environ); env.update(CfdTools.getRunEnvironment()); env.pop("NoDefaultCurrentDirectoryInExePath", None)
log = open(os.path.join(d, "log.%s_console" % bat.split(".")[0]), "w")
cmd = '%s /V:ON /C "cd /d "%s" && call "%s""' % (os.environ["COMSPEC"], d, os.path.join(d, bat))
p = subprocess.Popen(cmd, cwd=d, env=env, stdout=log, stderr=subprocess.STDOUT, creationflags=0x00000200 | 0x08000000)
json.dump({"dir": d, "bat": bat, "pid": p.pid, "cmd": cmd}, open(os.path.join(d, "bg_%s.json" % bat.split(".")[0]), "w"), indent=1)
print("started", bat, p.pid)

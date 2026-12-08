import subprocess, os
r = subprocess.run(["tasklist", "/FO", "CSV", "/NH"], capture_output=True, text=True, creationflags=0x08000000)
keep = [l for l in r.stdout.splitlines() if any(k in l.lower() for k in ("powershell", "foamrun", "snappy", "mpiexec", "smpd"))]
open(os.path.join(os.path.expanduser("~"), "Documents", "DLC_6in_stand", "cfd", "ps.txt"), "w").write("\n".join(keep))
print(len(keep), "processes listed")

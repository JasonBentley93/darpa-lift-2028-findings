# Build geometry, CfdOF case, mesh case and solver case for one variant (no runs). Set VARIANT first.
import FreeCAD as App, os
S = os.path.join(os.path.expanduser("~"), "Documents", "DLC_6in_stand", "cfd", "scripts")
def X(n): exec(compile(open(os.path.join(S, n), encoding="utf-8").read(), n, "exec"), {"__name__": "__main__"})
for n in ("cfd_geometry.py", "cfd_case.py", "cfd_mesh.py", "cfd_solve.py"):
    X(n)
print("variant ready:", App.ParamGet("User parameter:BaseApp/DLC").GetString("VARIANT"))

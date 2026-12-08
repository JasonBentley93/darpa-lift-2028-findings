# Write the snappyHexMesh case with CfdOF and start Allmesh.bat in the background (FreeCAD stays responsive).
import os, json, subprocess, FreeCAD as App
from CfdOF import CfdTools
from CfdOF.Mesh import CfdMeshTools
CFD = os.path.join(os.path.expanduser("~"), "Documents", "DLC_6in_stand", "cfd")
VARIANT = App.ParamGet("User parameter:BaseApp/DLC").GetString("VARIANT", "D0") or "D0"
doc = App.getDocument("DLC_6in_CFD_%s_AB" % VARIANT)
m = [o for o in doc.Objects if o.Name.startswith("cfd_domain_Mesh")][0]
cm = CfdMeshTools.CfdMeshTools(m)
cm.writeMesh()
d = cm.mesh_case_dir
P = App.ParamGet("User parameter:BaseApp/DLC"); P.SetString("BG_DIR", d); P.SetString("BG_BAT", "Allmesh.bat")
print("mesh case written", d)

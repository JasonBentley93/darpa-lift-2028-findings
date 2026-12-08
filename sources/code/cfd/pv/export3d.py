# Re-export the D0 interactive scene smaller (run after view3d.py in the same ParaView session).
from paraview.simple import *
import os
IMG = os.path.join(os.path.expanduser('~'), 'Documents', 'DLC_6in_stand', 'cfd', 'images', '3d')
v = GetActiveView()
rotp = FindSource('D0 rotors Pa')
Hide(rotp, v)
keep = PassArrays(Input=rotp); keep.PointDataArrays = ['p_Pa']; keep.CellDataArrays = []
rdec = Decimate(Input=Triangulate(Input=ExtractSurface(Input=keep)))
rdec.TargetReduction = 0.6; rdec.PreserveTopology = 1
rd = Show(rdec, v); ColorBy(rd, ('POINTS', 'p_Pa')); rd.LookupTable = GetColorTransferFunction('p_Pa')
st = FindSource('D0 streamlines')
for s in list(GetSources().values()):
    pass
fix_luts(); Render(v)
out = IMG + r'\D0_scene.vtkjs'
ExportView(out, view=v)
print('exported', os.path.getsize(out), 'rotor points', rdec.GetDataInformation().GetNumberOfPoints())

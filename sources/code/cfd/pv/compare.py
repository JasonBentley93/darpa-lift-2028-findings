# Side-by-side meridional sections of the 6 in nacelle CFD: D0, G2, L1 (iteration 1000).
import os
from paraview.simple import *
ROOT = os.path.join(os.path.expanduser('~'), 'Documents', 'DLC_6in_stand', 'cfd')
CASES = [('D0 baseline (lip 0.07 D, gap 0.75% R)', r'\cases\case'),
         ('G2 tip gap 2% R', r'\cases_G2\case'),
         ('L1 lip 0.03 D', r'\cases_L1\case')]
REG = ['internalMesh', 'patch/duct', 'patch/centrebody', 'patch/rotorTop', 'patch/rotorBot']
for s in list(GetSources().values()):
    try: Delete(s)
    except Exception: pass
layout = CreateLayout('CFD sections: D0 | G2 | L1')
layout.SplitHorizontal(0, 1.0 / 3)
layout.SplitHorizontal(2, 0.5)
cells = [1, 5, 6]
lut = GetColorTransferFunction('U')
lut.ApplyPreset('Turbo', True)
lut.RescaleTransferFunction(0.0, 45.0)
lut.AutomaticRescaleRangeMode = 'Never'
views = []
for (name, sub), cell in zip(CASES, cells):
    r = OpenFOAMReader(registrationName=name.split()[0] + ' case', FileName=ROOT + sub + r'\pv.foam')
    r.CaseType = 'Decomposed Case'
    r.MeshRegions = REG
    r.CellArrays = ['U', 'p']
    r.UpdatePipelineInformation()
    v = CreateView('RenderView')
    AssignViewToLayout(view=v, layout=layout, hint=cell)
    v.ViewTime = 1000.0
    v.OrientationAxesVisibility = 0
    v.Background = [1, 1, 1]
    try: v.UseColorPaletteForBackground = 0
    except Exception: pass
    sl = Slice(registrationName=name.split()[0] + ' section x=0', Input=r)
    sl.SliceType = 'Plane'
    sl.SliceType.Origin = [0, 0, 0]
    sl.SliceType.Normal = [1, 0, 0]
    d = Show(sl, v)
    ColorBy(d, ('POINTS', 'U', 'Magnitude'))
    d.LookupTable = lut
    d.SetScalarBarVisibility(v, cell == 6)
    t = Text(registrationName=name.split()[0] + ' label', Text=name)
    td = Show(t, v); td.FontSize = 14; td.Color = [0, 0, 0]; td.WindowLocation = 'Upper Center'
    v.CameraPosition = [1.0, 0, -0.03]
    v.CameraFocalPoint = [0, 0, -0.03]
    v.CameraViewUp = [0, 0, 1]
    v.CameraParallelProjection = 1
    v.CameraParallelScale = 0.16
    views.append(v)
for i, v in enumerate(views[1:]):
    AddCameraLink(views[0], v, 'cam%d' % i)
bar = GetScalarBar(lut, views[2])
bar.Title = '|U| m/s'; bar.ComponentTitle = ''
bar.TitleColor = [0, 0, 0]; bar.LabelColor = [0, 0, 0]
scene = GetAnimationScene(); scene.UpdateAnimationUsingDataTimeSteps(); scene.AnimationTime = 1000.0
for v in views: Render(v)
print('done')

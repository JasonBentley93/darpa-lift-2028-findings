# 3D views of the 6 in nacelle CFD (iteration 1000): cutaway and streamlines, D0 and L1;
# interactive 3D scene export of D0. Run from ParaView 5.11: View > Python Shell, then
#   exec(open(r'<project folder>\cfd\scripts\pv\view3d.py').read())
from paraview.simple import *
import os, time
ROOT = os.path.join(os.path.expanduser('~'), 'Documents', 'DLC_6in_stand', 'cfd')
IMG = os.path.join(ROOT, 'images', '3d')
os.makedirs(IMG, exist_ok=True)
CASES = [('L1', r'\cases_L1\case', 'L1: inlet lip 0.03 D'),
         ('D0', r'\cases\case', 'D0 baseline: inlet lip 0.07 D, tip gap 0.75% R')]
RES = [1600, 1200]
GREY = [0.78, 0.79, 0.82]
log = []
def say(*a):
    s = ' '.join(str(x) for x in a); log.append(s); print(s)

def clear():
    for s in list(GetSources().values()):
        try: Delete(s)
        except Exception: pass

def reader(name, fn, regions, arrays):
    r = OpenFOAMReader(registrationName=name, FileName=fn)
    r.CaseType = 'Decomposed Case'
    r.MeshRegions = regions
    r.CellArrays = arrays
    r.UpdatePipelineInformation()
    r.UpdatePipeline(1000.0)
    return MergeBlocks(registrationName=name + ' merged', Input=r)

def clip(src, normal, origin, invert=1, name=None):
    c = Clip(registrationName=name, Input=src) if name else Clip(Input=src)
    c.ClipType = 'Plane'; c.ClipType.Normal = normal; c.ClipType.Origin = origin
    c.Invert = invert
    try: c.Crinkleclip = 0
    except Exception: pass
    return c

def white(v):
    v.OrientationAxesVisibility = 0
    try: v.UseColorPaletteForBackground = 0
    except Exception: pass
    v.Background = [1, 1, 1]
    try: v.BackgroundColorMode = 'Single Color'
    except Exception: pass

def bar(lut, v, title, loc):
    b = GetScalarBar(lut, v)
    b.Title = title; b.ComponentTitle = ''
    b.TitleColor = [0, 0, 0]; b.LabelColor = [0, 0, 0]
    b.TitleFontSize = 22; b.LabelFontSize = 20
    b.Orientation = 'Horizontal'; b.WindowLocation = loc; b.ScalarBarLength = 0.42
    b.RangeLabelFormat = '%-#.0f'
    b.Visibility = 1
    return b

ULIM = 50.0      # m/s, fixed for every case
PLIM = 8000.0    # Pa, blade surface pressure colour limit (peaks run to about -26 kPa at the leading edges)
def fix_luts():
    u = GetColorTransferFunction('U'); u.VectorMode = 'Magnitude'
    u.AutomaticRescaleRangeMode = 'Never'; u.RescaleTransferFunction(0.0, ULIM)
    p = GetColorTransferFunction('p_Pa'); p.AutomaticRescaleRangeMode = 'Never'; p.RescaleTransferFunction(-PLIM, PLIM)
    z = GetColorTransferFunction('Uz'); z.AutomaticRescaleRangeMode = 'Never'; z.RescaleTransferFunction(-30.0, 30.0)

SEED = '''
import numpy as np, vtk
pts = vtk.vtkPoints(); verts = vtk.vtkCellArray()
for z in (0.036, 0.044, 0.052):
    for r in (0.068, 0.072, 0.0748):
        for a in np.linspace(np.radians(125), np.radians(235), 9):
            i = pts.InsertNextPoint(r * np.cos(a), r * np.sin(a), z)
            verts.InsertNextCell(1); verts.InsertCellPoint(i)
out = self.GetPolyDataOutput(); out.SetPoints(pts); out.SetVerts(verts)
'''

def label(text, v):
    t = Text(Text=text); d = Show(t, v)
    d.FontSize = 26; d.Color = [0, 0, 0]; d.WindowLocation = 'Upper Center'
    return t

def run(tag, sub, title):
    t0 = time.time()
    clear()
    fn = ROOT + sub + r'\pv.foam'
    mesh = reader(tag + ' internal', fn, ['internalMesh'], ['U', 'p'])
    wall = reader(tag + ' walls', fn, ['patch/duct', 'patch/centrebody'], ['p'])
    rot = reader(tag + ' rotors', fn, ['patch/rotorTop', 'patch/rotorBot'], ['p'])
    say(tag, 'read', round(time.time() - t0), 's')
    # surface pressure in Pa (solver p is kinematic, p/rho)
    rotp = Calculator(registrationName=tag + ' rotors Pa', Input=rot)
    rotp.AttributeType = 'Point Data'; rotp.ResultArrayName = 'p_Pa'; rotp.Function = '1.225*p'
    rotp.UpdatePipeline(1000.0)
    pr = rotp.PointData['p_Pa'].GetRange()
    pmax = PLIM
    say(tag, 'blade p range Pa', [round(x) for x in pr])
    plut = GetColorTransferFunction('p_Pa'); plut.ApplyPreset('Cool to Warm', True)
    plut.AutomaticRescaleRangeMode = 'Never'; plut.RescaleTransferFunction(-pmax, pmax)
    ulut = GetColorTransferFunction('U'); ulut.ApplyPreset('Turbo', True)
    ulut.AutomaticRescaleRangeMode = 'Never'; ulut.RescaleTransferFunction(0.0, ULIM)
    zlut = GetColorTransferFunction('Uz'); zlut.ApplyPreset('Cool to Warm', True)

    lay = CreateLayout(tag + ' 3D')
    lay.SplitHorizontal(0, 1.0 / 3)
    lay.SplitHorizontal(2, 0.5)
    # ---- view 1: cutaway (back half kept, cut at x = 0)
    v1 = CreateView('RenderView'); AssignViewToLayout(view=v1, layout=lay, hint=1); white(v1)
    v1.ViewTime = 1000.0
    sl = Slice(registrationName=tag + ' cut face', Input=mesh)
    sl.SliceType = 'Plane'; sl.SliceType.Origin = [-0.0004, 0, 0]; sl.SliceType.Normal = [1, 0, 0]
    face = clip(clip(clip(clip(sl, [0, 1, 0], [0, 0.12, 0]), [0, -1, 0], [0, -0.12, 0]),
                     [0, 0, 1], [0, 0, 0.13]), [0, 0, -1], [0, 0, -0.20], name=tag + ' cut face trimmed')
    fd = Show(face, v1); ColorBy(fd, ('POINTS', 'U', 'Magnitude')); fd.LookupTable = ulut
    wd = Show(clip(wall, [1, 0, 0], [0, 0, 0], name=tag + ' walls half'), v1)
    ColorBy(wd, None); wd.AmbientColor = GREY; wd.DiffuseColor = GREY; wd.Specular = 0.3
    rd = Show(rotp, v1)
    ColorBy(rd, ('POINTS', 'p_Pa')); rd.LookupTable = plut; rd.Specular = 0.3
    label(title + ' - cutaway', v1)
    fix_luts()
    bar(ulut, v1, 'Flow speed |U| on the cut (m/s)', 'Lower Left Corner')
    bar(plut, v1, 'Blade surface pressure (Pa)', 'Lower Right Corner')
    v1.CameraFocalPoint = [0.0, 0.0, -0.03]
    v1.CameraPosition = [0.42, -0.30, 0.20]
    v1.CameraViewUp = [0, 0, 1]; v1.CameraViewAngle = 30
    # ---- view 2: streamlines through a see-through duct
    v2 = CreateView('RenderView'); AssignViewToLayout(view=v2, layout=lay, hint=5); white(v2)
    v2.ViewTime = 1000.0
    disk = Disk(InnerRadius=0.024, OuterRadius=0.070, RadialResolution=3, CircumferentialResolution=40)
    seed = Transform(Input=disk); seed.Transform = 'Transform'; seed.Transform.Translate = [0, 0, 0.10]
    st = StreamTracerWithCustomSource(registrationName=tag + ' streamlines', Input=mesh, SeedSource=seed)
    st.Vectors = ['POINTS', 'U']; st.IntegrationDirection = 'FORWARD'
    st.MaximumStreamlineLength = 0.6
    tube = Tube(Input=st); tube.Radius = 0.0005; tube.NumberofSides = 8
    sd = Show(tube, v2); ColorBy(sd, ('POINTS', 'U', 'Magnitude')); sd.LookupTable = ulut
    wd2 = Show(wall, v2); ColorBy(wd2, None); wd2.DiffuseColor = GREY; wd2.AmbientColor = GREY; wd2.Opacity = 0.22
    rd2 = Show(rotp, v2); ColorBy(rd2, ('POINTS', 'p_Pa')); rd2.LookupTable = plut
    label(title + ' - streamlines', v2)
    bar(ulut, v2, 'Flow speed |U| (m/s)', 'Lower Left Corner')
    v2.CameraFocalPoint = [0.0, 0.0, -0.06]
    v2.CameraPosition = [0.48, -0.34, 0.26]
    v2.CameraViewUp = [0, 0, 1]; v2.CameraViewAngle = 30
    # ---- view 3: inlet lip close-up, near-wall streamlines coloured by axial speed
    v3 = CreateView('RenderView'); AssignViewToLayout(view=v3, layout=lay, hint=6); white(v3)
    v3.ViewTime = 1000.0
    ps = ProgrammableSource(registrationName=tag + ' lip seeds'); ps.OutputDataSetType = 'vtkPolyData'; ps.Script = SEED
    st3 = StreamTracerWithCustomSource(registrationName=tag + ' lip streamlines', Input=mesh, SeedSource=ps)
    st3.Vectors = ['POINTS', 'U']; st3.IntegrationDirection = 'BOTH'
    st3.MaximumStreamlineLength = 0.25
    try: st3.MaximumSteps = 4000
    except Exception: pass
    uz = Calculator(Input=st3); uz.AttributeType = 'Point Data'; uz.ResultArrayName = 'Uz'; uz.Function = 'U_Z'
    tb3 = Tube(Input=uz); tb3.Radius = 0.00025; tb3.NumberofSides = 8
    d3 = Show(tb3, v3); ColorBy(d3, ('POINTS', 'Uz')); d3.LookupTable = zlut
    w3 = Show(FindSource(tag + ' walls half'), v3); ColorBy(w3, None); w3.DiffuseColor = GREY; w3.AmbientColor = GREY
    r3 = Show(rotp, v3); ColorBy(r3, ('POINTS', 'p_Pa')); r3.LookupTable = plut
    label(title + ' - inlet lip, near-wall flow', v3)
    bar(zlut, v3, 'Axial speed Uz (m/s): blue = into the duct, red = reversed', 'Lower Center')
    GetScalarBar(zlut, v3).ScalarBarLength = 0.7
    v3.CameraFocalPoint = [-0.070, 0.0, 0.040]
    v3.CameraPosition = [0.085, -0.045, 0.085]
    v3.CameraViewUp = [0, 0, 1]; v3.CameraViewAngle = 30
    fix_luts()
    for v in (v1, v2, v3): Render(v)
    SaveScreenshot(IMG + '\\%s_lip_closeup.png' % tag, v3, ImageResolution=RES, FontScaling='Do not scale fonts')
    SaveScreenshot(IMG + '\\%s_cutaway.png' % tag, v1, ImageResolution=RES, FontScaling='Do not scale fonts')
    SaveScreenshot(IMG + '\\%s_streamlines.png' % tag, v2, ImageResolution=RES, FontScaling='Do not scale fonts')
    say(tag, 'saved', round(time.time() - t0), 's', 'streamline points', st.GetDataInformation().GetNumberOfPoints())
    return lay, v1, v2, st, wall, rotp, tube

for tag, sub, title in CASES:
    lay, v1, v2, st, wall, rotp, tube = run(tag, sub, title)
    if tag != CASES[-1][0]:
        clear()
        for v in GetViewsInLayout(lay): Delete(v)
        RemoveLayout(lay)

# interactive scene of the last case (D0): decimated walls, rotors, streamlines as lines (smaller file)
Hide(tube, v2)
ld = Show(st, v2); ColorBy(ld, ('POINTS', 'U', 'Magnitude')); ld.LineWidth = 2.0
Hide(wall, v2)
dec = Decimate(Input=Triangulate(Input=ExtractSurface(Input=wall))); dec.TargetReduction = 0.8
dd = Show(dec, v2); ColorBy(dd, None); dd.DiffuseColor = GREY; dd.Opacity = 0.25
fix_luts(); Render(v2)
out = IMG + r'\D0_scene.vtkjs'
try:
    ExportView(out, view=v2)
    say('exported', out, os.path.getsize(out))
except Exception as e:
    say('export failed:', e)
open(IMG + r'\view3d_log.txt', 'w').write('\n'.join(log))
SetActiveView(v2)
say('view3d done')

# v6 rotor FEA (PETG HF, D0 stand) in ParaView, next to v5: max principal stress, same colour scale (0-34 MPa = PETG HF X-Y strength).
# Run from ParaView's Python Shell:  exec(open(r'<stand folder>\cfd\scripts\pv\fea_view_v6.py').read())
# Layout "FEA v6 vs v5": top row rotor A hub close-up (v5 | v6), bottom row rotor B hub close-up (v5 | v6).
from paraview.simple import *
import os
FEA = os.path.join(os.path.expanduser('~'), 'Documents', 'DLC_6in_stand', 'cfd', 'fea')
IMG = os.path.join(FEA, 'images')
CASE = '10kW'          # hover, 10kW or proof (v5 and v6 proof: 1.2 x 10 kW speed, A 20,136 rpm, B 19,854 rpm)
for (n, _i), s in list(GetSources().items()):
    if n.startswith('FEAv6') or n.startswith('Text'):
        try: Delete(s)
        except Exception: pass
for nm in ('FEA v6 vs v5',):
    try:
        l = GetLayoutByName(nm)
        if l is not None:
            for v in list(GetViewsInLayout(l)): Delete(v)
            RemoveLayout(l)
    except Exception: pass
rA5 = XMLUnstructuredGridReader(registrationName='FEAv6 rotor A v5', FileName=[os.path.join(FEA, r'rotor_A_top_v5_surface.vtu')])
rA6 = XMLUnstructuredGridReader(registrationName='FEAv6 rotor A v6', FileName=[os.path.join(FEA, r'rotor_A_top_v6_surface.vtu')])
rB5 = XMLUnstructuredGridReader(registrationName='FEAv6 rotor B v5', FileName=[os.path.join(FEA, r'rotor_B_bottom_v5_surface.vtu')])
rB6 = XMLUnstructuredGridReader(registrationName='FEAv6 rotor B v6', FileName=[os.path.join(FEA, r'rotor_B_bottom_v6_surface.vtu')])
lut = GetColorTransferFunction('maxPrincipal_' + CASE); lut.ApplyPreset('Turbo', True)
lut.AutomaticRescaleRangeMode = 'Never'; lut.RescaleTransferFunction(0.0, 34.0)
lay = CreateLayout('FEA v6 vs v5')
lay.SplitVertical(0, 0.5); lay.SplitHorizontal(1, 0.5); lay.SplitHorizontal(2, 0.5)
def view(hint):
    v = CreateView('RenderView'); AssignViewToLayout(view=v, layout=lay, hint=hint)
    v.OrientationAxesVisibility = 0
    try: v.UseColorPaletteForBackground = 0
    except Exception: pass
    v.Background = [1, 1, 1]; return v
def label(text, v):
    t = Text(Text=text); d = Show(t, v); d.FontSize = 15; d.Color = [0, 0, 0]; d.WindowLocation = 'Upper Center'
def bar(v):
    b = GetScalarBar(lut, v); b.Title = 'Max principal stress (MPa); 34 = PETG HF X-Y strength'; b.ComponentTitle = ''
    b.TitleColor = [0, 0, 0]; b.LabelColor = [0, 0, 0]; b.TitleFontSize = 13; b.LabelFontSize = 12
    b.Orientation = 'Horizontal'; b.WindowLocation = 'Lower Center'; b.ScalarBarLength = 0.6; b.RangeLabelFormat = '%-#.0f'; b.Visibility = 1
def cam(v, fp, pos, up=(0, 0, 1)):
    v.CameraFocalPoint = list(fp); v.CameraPosition = list(pos); v.CameraViewUp = list(up); v.CameraViewAngle = 30
views = []; cams = []
for hint, src, title, fp, pos in (
        (3, rA5, 'v5 rotor A hub at %s: fold at the trailing-edge root' % CASE, (2, 20, -3), (34, 58, 16)),
        (4, rA6, 'v6 rotor A hub at %s: smooth trailing-edge root' % CASE, (2, 20, -3), (34, 58, 16)),
        (5, rB5, 'v5 rotor B hub at %s' % CASE, (0, 20, 1), (26, 52, 20)),
        (6, rB6, 'v6 rotor B hub at %s' % CASE, (0, 20, 1), (26, 52, 20))):
    v = view(hint); d = Show(src, v); ColorBy(d, ('POINTS', 'maxPrincipal_' + CASE)); d.LookupTable = lut
    label(title, v); bar(v); cam(v, fp, pos); views.append(v); cams.append((fp, pos))
lut.RescaleTransferFunction(0.0, 34.0)
for v in views: Render(v)
for v, (fp, pos) in zip(views, cams): cam(v, fp, pos); Render(v)   # the first render can reset a camera
os.makedirs(IMG, exist_ok=True)
for v, nm in zip(views, ('v5_rotorA_hub', 'v6_rotorA_hub', 'v5_rotorB_hub2', 'v6_rotorB_hub')):
    SaveScreenshot(os.path.join(IMG, '%s_%s.png' % (nm, CASE)), v, ImageResolution=[1400, 1050], FontScaling='Do not scale fonts')
lay.PreviewMode = [2400, 1800]
for v in views: Render(v)
print('fea_view_v6 done')

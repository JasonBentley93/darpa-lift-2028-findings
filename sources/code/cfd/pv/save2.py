import os
from paraview.simple import *
IMG = os.path.join(os.path.expanduser('~'), 'Documents', 'DLC_6in_stand', 'cfd', 'images')
NAMES = ['D0', 'G2', 'L1']
LBL = {'D0': 'D0 baseline: lip 0.07 D, gap 0.75% R', 'G2': 'G2: tip gap 2% R', 'L1': 'L1: lip 0.03 D'}
lay = GetLayout(views[0])
def cam(fp, scale):
    for v in views:
        v.CameraFocalPoint = fp; v.CameraPosition = [1.0, fp[1], fp[2]]; v.CameraViewUp = [0, 0, 1]
        v.CameraParallelProjection = 1; v.CameraParallelScale = scale
def colour(mode):
    for n, v in zip(NAMES, views):
        d = GetDisplayProperties(FindSource(n + ' section x=0'), v)
        ColorBy(d, ('POINTS', 'U', 'Z' if mode == 'axial' else 'Magnitude'))
    lut = GetColorTransferFunction('U')
    lut.AutomaticRescaleRangeMode = 'Never'
    if mode == 'axial':
        lut.ApplyPreset('Cool to Warm (Extended)', True); lut.RescaleTransferFunction(-40.0, 40.0); title = 'Uz (m/s): blue = down through duct, red = reversed'
    else:
        lut.ApplyPreset('Turbo', True); lut.RescaleTransferFunction(0.0, 45.0); title = '|U| (m/s), absolute'
    for i, v in enumerate(views):
        d = GetDisplayProperties(FindSource(NAMES[i] + ' section x=0'), v)
        d.SetScalarBarVisibility(v, i == 2)
    bar = GetScalarBar(lut, views[2])
    bar.Title = title; bar.ComponentTitle = ''; bar.TitleFontSize = 26; bar.LabelFontSize = 26
    bar.TitleColor = [0, 0, 0]; bar.LabelColor = [0, 0, 0]; bar.Orientation = 'Horizontal'
    bar.WindowLocation = 'Lower Center'; bar.ScalarBarLength = 0.8; bar.RangeLabelFormat = '%-#.0f'
for n, v in zip(NAMES, views):
    t = FindSource(n + ' label'); t.Text = LBL[n]
    td = GetDisplayProperties(t, v); td.FontSize = 30; td.Color = [0, 0, 0]; td.WindowLocation = 'Upper Center'
def save(fn):
    for v in views: Render(v)
    SaveScreenshot(IMG + '\\' + fn, lay, ImageResolution=[2400, 1000], FontScaling='Do not scale fonts')
colour('magnitude'); cam([0, 0, -0.04], 0.15); save('duct_velocity_magnitude_D0_G2_L1.png')
colour('axial'); save('duct_axial_velocity_D0_G2_L1.png')
cam([0, 0.082, 0.040], 0.032); save('lip_axial_velocity_D0_G2_L1.png')
for n, v in zip(NAMES, views):
    GetDisplayProperties(FindSource(n + ' label'), v).FontSize = 12
b = GetScalarBar(GetColorTransferFunction('U'), views[2]); b.TitleFontSize = 11; b.LabelFontSize = 11
for v in views: Render(v)
print('saved2')

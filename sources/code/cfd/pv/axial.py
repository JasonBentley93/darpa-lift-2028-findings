# Colour the three sections by axial velocity Uz (flow through the duct is -z; red = flow going back up = separation/recirculation)
from paraview.simple import *
for name, v in zip(['D0', 'G2', 'L1'], views):
    sl = FindSource(name + ' section x=0')
    d = GetDisplayProperties(sl, v)
    ColorBy(d, ('POINTS', 'U', 'Z'))
uz = GetColorTransferFunction('U')
uz.ApplyPreset('Cool to Warm (Extended)', True)
uz.AutomaticRescaleRangeMode = 'Never'
uz.RescaleTransferFunction(-40.0, 40.0)
bar = GetScalarBar(uz, views[2]); bar.Title = 'Uz m/s (−: down through duct)'; bar.ComponentTitle = ''
for v in views: Render(v)
print('axial set')

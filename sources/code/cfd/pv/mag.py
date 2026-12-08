from paraview.simple import *
for name, v in zip(['D0', 'G2', 'L1'], views):
    d = GetDisplayProperties(FindSource(name + ' section x=0'), v)
    ColorBy(d, ('POINTS', 'U', 'Magnitude'))
u = GetColorTransferFunction('U'); u.ApplyPreset('Turbo', True); u.AutomaticRescaleRangeMode = 'Never'; u.RescaleTransferFunction(0.0, 45.0)
bar = GetScalarBar(u, views[2]); bar.Title = '|U| m/s'
for v in views: Render(v)
print('magnitude set')

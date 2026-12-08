# Zoom all three views onto the right-hand inlet lip
from paraview.simple import *
for v in views:
    v.CameraFocalPoint = [0, 0.082, 0.045]; v.CameraPosition = [1.0, 0.082, 0.045]; v.CameraViewUp = [0, 0, 1]
    v.CameraParallelScale = 0.035; Render(v)
print('lip view')

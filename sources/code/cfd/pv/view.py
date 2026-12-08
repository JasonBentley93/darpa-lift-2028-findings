from paraview.simple import *
lut = GetColorTransferFunction('U')
lut.AutomaticRescaleRangeMode = 'Never'
lut.RescaleTransferFunction(0.0, 45.0)

for v in views:
    v.CameraPosition = [1.0, 0, -0.04]
    v.CameraFocalPoint = [0, 0, -0.04]
    v.CameraViewUp = [0, 0, 1]
    v.CameraParallelProjection = 1
    v.CameraParallelScale = 0.15
    Render(v)
print('view set')

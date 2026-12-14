# Render the v7 stand rotors A and B (run in FreeCAD's Python console after DLC_6in_Rotors_v7.FCMacro):
#   exec(open(r'DLC_6in_stand\rotors_v7\render_v7.py').read())
# Saves PNGs and renders.json (orthographic view height in mm per picture, for scale bars) to
# Documents\DLC_6in_stand\rotors_v7\renders\. Temporary objects for the close-ups are removed at the end;
# the document is not saved.
import os, math, json
import FreeCAD as App, FreeCADGui as Gui, Part
from pivy import coin

OUT = os.path.join(os.path.expanduser("~"), "Documents", "DLC_6in_stand", "rotors_v7", "renders")
os.makedirs(OUT, exist_ok=True)
doc = App.getDocument("DLC_6in_Rotors_v7")
gd = Gui.getDocument("DLC_6in_Rotors_v7")
Gui.setActiveDocument("DLC_6in_Rotors_v7")
v = gd.activeView()
ROT = {"A": doc.getObject("A_top_CCW"), "B": doc.getObject("B_bottom_CW")}
R_TIP = 75.633
COL = (0.52, 0.54, 0.58)          # mid grey for legible shading (the printed part is black)
info = {}


def paint(o, col=COL):
    vo = o.ViewObject
    vo.DisplayMode = "Shaded"
    try:
        vo.Deviation = 0.02            # finer display tessellation (percent of size)
        vo.AngularDeflection = 4.0
    except Exception:
        pass
    try:
        m = App.Material()
        m.DiffuseColor = col
        m.AmbientColor = (0.22, 0.22, 0.24)
        m.SpecularColor = (0.30, 0.30, 0.30)
        m.Shininess = 0.25
        vo.ShapeAppearance = (m,)
    except Exception:
        vo.ShapeColor = col


def show(objs):
    for o in doc.Objects:
        if getattr(o, "ViewObject", None) is not None:
            o.ViewObject.Visibility = o in objs


def look(center, d, up=(0, 0, 1), height=None, fit=False, zoom=1.0):
    """orthographic view of `center` from direction d (scene -> camera), set on the camera node directly;
    explicit clipping planes, because saveImage renders off screen with the planes the camera node holds"""
    c = App.Vector(*center)
    d = App.Vector(*d)
    d.normalize()
    p = c + d * 800.0

    def place(cam):
        cam.position.setValue(p.x, p.y, p.z)
        cam.pointAt(coin.SbVec3f(c.x, c.y, c.z), coin.SbVec3f(*up))
        cam.focalDistance.setValue(800.0)
        cam.nearDistance.setValue(500.0)
        cam.farDistance.setValue(1100.0)

    place(v.getCameraNode())
    if fit:
        v.fitAll()
        place(v.getCameraNode())
    cam = v.getCameraNode()
    if height:
        cam.height.setValue(height)
    cam.height.setValue(cam.height.getValue() * zoom)


def shot(name, w=2600, h=1600):
    from PySide import QtGui
    fn = os.path.join(OUT, name)
    for attempt in range(3):
        Gui.updateGui()
        v.redraw()
        v.saveImage(fn, w, h, "White")
        img = QtGui.QImage(fn)
        dark = sum(1 for i in range(0, img.width(), 23) for j in range(0, img.height(), 23)
                   if QtGui.QColor(img.pixel(i, j)).lightness() < 235)
        if dark > 20:
            break
    info[name] = dict(view_height_mm=float(v.getCameraNode().height.getValue()), w=w, h=h, dark_samples=dark,
                      attempts=attempt + 1)


def dirn(az_deg, el_deg):
    a, e = math.radians(az_deg), math.radians(el_deg)
    return (math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))


def first_blade_piece(o, r0, r1):
    """the part of the first blade between radii r0 and r1, and the blade's azimuth"""
    b = o.Placement.Base
    ring = Part.makeCylinder(r1, 80, App.Vector(b.x, b.y, -40)).cut(Part.makeCylinder(r0, 80, App.Vector(b.x, b.y, -40)))
    piece = o.Shape.common(ring)
    sol = sorted(piece.Solids, key=lambda q: math.atan2(q.CenterOfMass.y - b.y, q.CenterOfMass.x - b.x) % (2 * math.pi))[0]
    cm = sol.CenterOfMass
    return sol, math.atan2(cm.y - b.y, cm.x - b.x)


for o in ROT.values():
    paint(o)
v.setAxisCross(False)
v.setCameraType("Orthographic")

# 1. both rotors, from above and to the side
show(list(ROT.values()))
look((90, 0, 0), dirn(-62, 32), fit=True, zoom=0.52)
shot("v7_rotors_A_B_overview.png", 3000, 1500)

# 2. each rotor alone, from above and from below
for k, o in ROT.items():
    show([o])
    c = o.Placement.Base
    look((c.x, c.y, 0), dirn(-62, 35), fit=True, zoom=0.66)
    shot("v7_rotor_%s_above.png" % k, 2200, 1800)
    # underside: a copy turned over about the x axis, seen from the same camera
    fl = doc.addObject("Part::Feature", "tmp_flip_%s" % k)
    sh = o.Shape.copy()
    sh.rotate(App.Vector(c.x, c.y, 0), App.Vector(1, 0, 0), 180)
    fl.Shape = sh
    paint(fl)
    show([fl])
    look((c.x, c.y, 0), dirn(-62, 35), fit=True, zoom=0.66)
    shot("v7_rotor_%s_below.png" % k, 2200, 1800)
    doc.removeObject(fl.Name)

tmp = []
for k, o in ROT.items():
    s = 1.0 if k == "A" else -1.0      # A turns CCW, B CW (seen from +Z); the trailing edge is the trailing, low side
    # 3. tip section, looking radially inward at the trimmed tip face
    sol, phi = first_blade_piece(o, R_TIP - 2.5, R_TIP + 1.0)
    f = doc.addObject("Part::Feature", "tmp_tip_%s" % k)
    f.Shape = sol
    paint(f)
    tmp.append(f)
    show([f])
    bb = sol.BoundBox
    tang = App.Vector(-math.sin(phi), math.cos(phi), 0)
    cmv = sol.CenterOfMass
    ext = max(abs((App.Vector(x, y, 0) - App.Vector(cmv.x, cmv.y, 0)).dot(tang))
              for x in (bb.XMin, bb.XMax) for y in (bb.YMin, bb.YMax))
    look((cmv.x, cmv.y, cmv.z), (math.cos(phi), math.sin(phi), 0.0), height=max(bb.ZLength * 1.6, 1.1 * ext))
    shot("v7_rotor_%s_tip_section.png" % k, 2600, 1300)
    # 4. outer 40% of the blade seen from behind and below the trailing edge
    sol2, phi2 = first_blade_piece(o, 0.60 * R_TIP, R_TIP + 1.0)
    g = doc.addObject("Part::Feature", "tmp_outer_%s" % k)
    g.Shape = sol2
    paint(g)
    tmp.append(g)
    show([g])
    c2 = sol2.CenterOfMass
    t2 = App.Vector(-math.sin(phi2), math.cos(phi2), 0)
    look((c2.x, c2.y, c2.z), (0.25 * math.cos(phi2) - 0.85 * s * t2.x, 0.25 * math.sin(phi2) - 0.85 * s * t2.y, -0.45),
         fit=True, zoom=0.80)
    shot("v7_rotor_%s_tip_trailing_edge.png" % k, 2600, 1600)
    # 5. blade root and hub junction (fillet), from above and behind
    show([o])
    b = o.Placement.Base
    rc = App.Vector(b.x + 24.0 * math.cos(phi2), b.y + 24.0 * math.sin(phi2), 0.0)
    look((rc.x, rc.y, rc.z), (0.55 * math.cos(phi2) - 0.6 * s * t2.x, 0.55 * math.sin(phi2) - 0.6 * s * t2.y, 0.6),
         height=24.0)
    shot("v7_rotor_%s_blade_root.png" % k, 2200, 1600)

for f in tmp:
    doc.removeObject(f.Name)
show(list(ROT.values()))
look((90, 0, 0), dirn(-62, 32), fit=True, zoom=0.62)
json.dump(info, open(os.path.join(OUT, "renders.json"), "w"), indent=1)
App.Console.PrintMessage("renders saved to %s: %s\n" % (OUT, ", ".join(sorted(info))))

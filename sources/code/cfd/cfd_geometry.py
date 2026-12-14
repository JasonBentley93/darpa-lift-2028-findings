# Baseline D0 duct + rotors A (top, CCW) / B (bottom, CW) as CFD bodies, simplified for meshing:
# no fastener holes, wire channels or windows; centre body solid; rotor hubs filled (pocket, bore, nut seat).
# Coordinates as installed: z = 0 at the motor mid-plane, thrust +Z (flow towards -Z), mm.
# Dec 13, 2026: rotor variants added. VARIANT "V6" = v6 rotors (root fillets, PETG/0.2 mm trailing edge), "V7" = v7 rotors
# (PAHT-CF / 0.4 mm trailing edge), "V7R" = v7 rotors with rough rotor walls (set in cfd_solve.py). All three use the D0 duct.
# The duct variants D0, G2, L1 still use the v4 rotors, as in the Dec 6-7 runs.
import os, math, json, FreeCAD as App, Part
from FreeCAD import Vector
HOME = os.path.expanduser("~")
STAND = os.path.join(HOME, "Documents", "DLC_6in_stand")
CFD = os.path.join(STAND, "cfd")
os.environ["DLC_GEOM_TEST"] = "1"
ns = {"__name__": "nacelle_params"}
exec(open(os.path.join(App.getUserMacroDir(True), "DLC_6in_Nacelle.FCMacro"), encoding="utf-8").read(), ns)
del os.environ["DLC_GEOM_TEST"]
RI, HUB_R, R_TIP = ns["RI"], ns["HUB_R"], ns["R_TIP"]
ZR_TOP, ZR_BOT = ns["ZR_TOP"], ns["ZR_BOT"]
HUB_ZB, HUB_ZT = ns["HUB_ZB"], ns["HUB_ZT"]
O, Z = Vector(0, 0, 0), Vector(0, 0, 1)
# Duct variant (design log section 13): D0 baseline, G2 = 2% R tip gap core, L1 = 0.03 D lip
VARIANT = App.ParamGet("User parameter:BaseApp/DLC").GetString("VARIANT", "D0") or "D0"
G2 = VARIANT == "G2"
LIP = 0.03 if VARIANT == "L1" else 0.07
RW = ns["RI_G2"] if G2 else RI      # duct wall radius at the rotor tips
ROTOR_DIR = {"V6": "rotors_v6", "V7": "rotors_v7", "V7R": "rotors_v7"}.get(VARIANT, "rotors_v4")

def P(rz):
    return Vector(rz[0], 0, rz[1])

def rev_poly(pts):
    return Part.Face(Part.makePolygon([P(p) for p in pts] + [P(pts[0])])).revolve(O, Z, 360)

def cyl(r, z0, z1):
    return Part.makeCylinder(r, z1 - z0, Vector(0, 0, z0))

Lt, Lb = ns["core_len"](True), ns["core_len"](False)
core_t = rev_poly(ns["core_profile"](True, G2))
core_b = rev_poly(ns["core_profile"](False, G2)).mirror(O, Z)
pts, arc, tail, r = ns["lip_profile"](LIP)
seq = pts + [arc[0]] if pts[-1] != arc[0] else pts
edges = [Part.LineSegment(P(seq[i]), P(seq[i + 1])).toShape() for i in range(len(seq) - 1)]
edges.append(Part.Arc(P(arc[0]), P(arc[1]), P(arc[2])).toShape())
seq2 = [arc[2]] + tail + [pts[0]]
edges += [Part.LineSegment(P(seq2[i]), P(seq2[i + 1])).toShape() for i in range(len(seq2) - 1)]
lip = Part.Face(Part.Wire(edges)).revolve(O, Z, 360)
lip.translate(Vector(0, 0, Lt))
dif = rev_poly(ns["diffuser_profile"](1.10)[0]).mirror(O, Z)
dif.translate(Vector(0, 0, -Lb))
e = Part.Ellipse(O, ns["STRUT_CHORD"] / 2, ns["STRUT_T"] / 2)
sf = Part.Face(Part.Wire(e.toShape()))
sf.rotate(O, Vector(0, 1, 0), 90)
sf.translate(Vector(HUB_R - 1.0, 0, 0))
strut = sf.extrude(Vector((ns["RO"] - 0.5) - (HUB_R - 1.0), 0, 0))
struts = []
for a in ns["STRUT_ANG"]:
    s = strut.copy(); s.rotate(O, Z, a); struts.append(s)
duct = core_t.multiFuse([core_b, lip, dif] + struts).removeSplitter()

centre = cyl(HUB_R, -15.5, 15.5)            # static centre body, ends flush with the rotor hubs
rot = {}
for key, fn, zr, sign in (("rotorTop", "A_top_CCW.step", ZR_TOP, 1), ("rotorBot", "B_bottom_CW.step", -ZR_BOT, -1)):
    s = Part.read(os.path.join(STAND, ROTOR_DIR, fn))
    s.translate(Vector(0, 0, zr))
    hub = cyl(HUB_R, zr + HUB_ZB, zr + HUB_ZT)  # fills motor pocket, bore and nut seat
    f = s.fuse(hub)
    rot[key] = f.removeSplitter() if f.removeSplitter().isValid() else f

R_FF, Z_FF0, Z_FF1 = 600.0, -1000.0, 600.0   # farfield: 4 D radius, 4 D upstream, 6.6 D downstream
far = cyl(R_FF, Z_FF0, Z_FF1)

doc_name = "DLC_6in_CFD_%s_AB" % VARIANT
for dn in list(App.listDocuments()):
    if dn == doc_name:
        App.closeDocument(dn)
doc = App.newDocument(doc_name)
objs = {}
for name, shp in (("farfield", far), ("duct", duct), ("centrebody", centre), ("rotorTop", rot["rotorTop"]), ("rotorBot", rot["rotorBot"])):
    o = doc.addObject("Part::Feature", name); o.Shape = shp; objs[name] = o
comp = doc.addObject("Part::Compound", "cfd_domain")
comp.Links = [objs[k] for k in ("farfield", "duct", "centrebody", "rotorTop", "rotorBot")]
# refinement regions (closed solids)
reg = {   # mesh refinement regions (coarse set used for the D0 run, Dec 6)
    "ref_ductflow": cyl(80.0, -100.0, 62.0),
    "ref_wake": cyl(86.0, -350.0, -100.0),
    "ref_zoneTop": cyl(RI, ZR_TOP + HUB_ZB - 1.0, ZR_TOP + HUB_ZT + 2.0),
    "ref_zoneBot": cyl(RI, -ZR_BOT + HUB_ZB - 2.0, -ZR_BOT + HUB_ZT + 1.0),
    "ref_tipTop": cyl(RW + 0.3, ZR_TOP - 5, ZR_TOP + 5).cut(cyl(R_TIP - 0.3, ZR_TOP - 6, ZR_TOP + 6)),
    "ref_tipBot": cyl(RW + 0.3, -ZR_BOT - 5, -ZR_BOT + 5).cut(cyl(R_TIP - 0.3, -ZR_BOT - 6, -ZR_BOT + 6)),
}
for name, shp in reg.items():
    o = doc.addObject("Part::Feature", name); o.Shape = shp
    if App.GuiUp:
        o.ViewObject.Visibility = False
doc.recompute()
if App.GuiUp:
    objs["farfield"].ViewObject.Visibility = False
    for k in ("farfield", "duct", "centrebody", "rotorTop", "rotorBot"):
        objs[k].ViewObject.Visibility = k != "farfield"
    comp.ViewObject.Visibility = False
    objs["duct"].ViewObject.Transparency = 60
info = {k: dict(valid=o.Shape.isValid(), solids=len(o.Shape.Solids), faces=len(o.Shape.Faces),
                 zmin=round(o.Shape.BoundBox.ZMin, 2), zmax=round(o.Shape.BoundBox.ZMax, 2),
                 rmax=round(max(abs(o.Shape.BoundBox.XMax), abs(o.Shape.BoundBox.YMax)), 2), vol=round(o.Shape.Volume))
        for k, o in objs.items()}
info["clearance_tip_to_duct_mm"] = round(rot["rotorTop"].distToShape(duct)[0], 3), round(rot["rotorBot"].distToShape(duct)[0], 3)
info["clearance_rotor_to_centre_mm"] = round(rot["rotorTop"].common(centre).Volume, 1), round(rot["rotorBot"].common(centre).Volume, 1)
info["ZR"] = (ZR_TOP, -ZR_BOT)
info["rotor_dir"] = ROTOR_DIR
doc.saveAs(os.path.join(CFD, doc_name + ".FCStd"))
info["variant"] = VARIANT
open(os.path.join(CFD, "geometry_%s.json" % VARIANT), "w").write(json.dumps(info, indent=1))
print("CFD geometry done", VARIANT, ROTOR_DIR, info["clearance_tip_to_duct_mm"])

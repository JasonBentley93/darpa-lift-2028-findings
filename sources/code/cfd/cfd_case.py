# CfdOF case for D0 + A/B, steady incompressible RANS (k-omega SST), MRF added afterwards by cfd_mrf.py.
# Needs the CfdOF workbench (restart FreeCAD after installing it) and DLC_6in_CFD_D0_AB.FCStd from cfd_geometry.py.
import os, json, FreeCAD as App, FreeCADGui as Gui
HOME = os.path.expanduser("~")
CFD = os.path.join(HOME, "Documents", "DLC_6in_stand", "cfd")
VARIANT = App.ParamGet("User parameter:BaseApp/DLC").GetString("VARIANT", "D0") or "D0"
CASES = os.path.join(CFD, "cases" if VARIANT == "D0" else "cases_" + VARIANT)
os.makedirs(CASES, exist_ok=True)
from CfdOF import CfdTools, CfdAnalysis
from CfdOF.Solve import CfdPhysicsSelection, CfdFluidMaterial, CfdInitialiseFlowField, CfdSolverFoam, CfdFluidBoundary
from CfdOF.Mesh import CfdMesh, CfdMeshRefinement
prefs = CfdTools.getPreferencesLocation()
App.ParamGet(prefs).SetString("DefaultOutputPath", CASES)
App.ParamGet(prefs).SetBool("AppendDocNameToOutputPath", False)
if not CfdTools.getFoamDir():
    CfdTools.setFoamDir(r"C:\blueCFD-Core-2024")

docname = "DLC_6in_CFD_%s_AB" % VARIANT
doc = App.getDocument(docname) if docname in App.listDocuments() else App.openDocument(os.path.join(CFD, docname + ".FCStd"))
App.setActiveDocument(docname)
def _rm(o):
    for c in list(getattr(o, "Group", []) or []):
        _rm(c)
    try:
        doc.removeObject(o.Name)
    except Exception:
        pass
for nm in [o.Name for o in doc.Objects if o.Name.startswith("CfdAnalysis")]:   # rebuild cleanly if run again
    if doc.getObject(nm) is not None:
        _rm(doc.getObject(nm))
for nm in [o.Name for o in doc.Objects]:
    o = doc.getObject(nm)
    if o is not None and o.TypeId not in ("Part::Feature", "Part::Compound"):
        try:
            doc.removeObject(nm)
        except Exception:
            pass
doc.recompute()
for k in ("farfield", "duct", "centrebody", "rotorTop", "rotorBot"):
    doc.getObject(k).Label = "geom_" + k      # keeps the boundary labels (= OpenFOAM patch names) free
Gui.activateWorkbench("CfdOFWorkbench")
an = CfdAnalysis.makeCfdAnalysis("CfdAnalysis")
CfdTools.setActiveAnalysis(an)
an.OutputPath = CASES
ph = CfdPhysicsSelection.makeCfdPhysicsSelection(); an.addObject(ph)
ph.Time = "Steady"; ph.Flow = "Isothermal"; ph.Phase = "Single"; ph.Turbulence = "RANS"; ph.TurbulenceModel = "kOmegaSST"
ph.gx = "0 mm/s^2"; ph.gy = "0 mm/s^2"; ph.gz = "0 mm/s^2"
fl = CfdFluidMaterial.makeCfdFluidMaterial("FluidProperties"); an.addObject(fl)
fl.Material = {"Name": "Air ISA SL", "Description": "ISA sea level, 15 C", "Type": "Isothermal",
               "Density": "1.225 kg/m^3", "DynamicViscosity": "1.789e-5 kg/m/s", "KinematicViscosity": "1.461e-5 m^2/s"}
ini = CfdInitialiseFlowField.makeCfdInitialFlowField(); an.addObject(ini)
ini.PotentialFlow = False; ini.UseInletUValues = False; ini.UseOutletPValue = False
ini.Ux = "0 mm/s"; ini.Uy = "0 mm/s"; ini.Uz = "-1000 mm/s"; ini.Pressure = "0 kg/(mm*s^2)"
ini.UseInletTurbulenceValues = False; ini.k = "0.01 m^2/s^2"; ini.omega = "100 1/s"
so = CfdSolverFoam.makeCfdSolverFoam(); an.addObject(so)
so.MaxIterations = 2000 if VARIANT == "D0" else 1500; so.SteadyWriteInterval = 500; so.Parallel = True; so.ParallelCores = 12; so.ConvergenceTol = 1e-6

m = CfdMesh.makeCfdMesh("cfd_domain_Mesh"); m.Part = doc.cfd_domain; an.addObject(m)
m.MeshUtility = "snappyHexMesh"; m.CharacteristicLengthMax = "40 mm"; m.CellsBetweenLevels = 2
m.EdgeRefinement = 1.0; m.PointInMesh = {"x": "300 mm", "y": "0 mm", "z": "300 mm"}
m.NumberOfProcesses = 12
m.STLRelativeLinearDeflection = 0.002
REF = [  # name, target object, internal?, relative length (x 40 mm), edge relative length  (coarse set, as the D0 run)
    ("ref_rotorTop_s", "rotorTop", False, 1 / 128, 1 / 128),    # 0.31 mm
    ("ref_rotorBot_s", "rotorBot", False, 1 / 128, 1 / 128),
    ("ref_centre_s", "centrebody", False, 1 / 64, 1 / 64),        # 0.63 mm
    ("ref_duct_s", "duct", False, 1 / 32, 1 / 32),                # 1.25 mm
    ("ref_tipTop_v", "ref_tipTop", True, 1 / 128, 1.0),           # tip-gap band 0.31 mm
    ("ref_tipBot_v", "ref_tipBot", True, 1 / 128, 1.0),
    ("ref_zoneTop_v", "ref_zoneTop", True, 1 / 16, 1.0),          # 2.5 mm
    ("ref_zoneBot_v", "ref_zoneBot", True, 1 / 16, 1.0),
    ("ref_ductflow_v", "ref_ductflow", True, 1 / 16, 1.0),        # 2.5 mm
    ("ref_wake_v", "ref_wake", True, 1 / 8, 1.0),                 # 5 mm
]
for name, target, internal, rl, erl in REF:
    r = CfdMeshRefinement.makeCfdMeshRefinement(m, name)
    r.ShapeRefs = [(doc.getObject(target), ("",))]
    r.Internal = internal; r.RelativeLength = rl; r.RegionEdgeRefinement = erl
    r.NumberLayers = 0; r.RefinementThickness = "0 mm"

def bc(label, objname, btype, sub):
    b = CfdFluidBoundary.makeCfdFluidBoundary("bc_" + label); an.addObject(b)
    b.BoundaryType = btype; b.BoundarySubType = sub; b.Label = label
    b.ShapeRefs = [(doc.getObject(objname), ("",))]
    return b
far = bc("farfield", "farfield", "open", "totalPressureOpening")
far.Pressure = "0 kg/(mm*s^2)"; far.TurbulenceInletSpecification = "intensityAndLengthScale"
far.TurbulenceIntensityPercentage = "1"; far.TurbulenceLengthScale = "10 mm"
for lab in ("duct", "centrebody", "rotorTop", "rotorBot"):
    bc(lab, lab, "wall", "fixedWall")
ini.BoundaryP = far
doc.recompute()
doc.save()
print("CfdOF analysis set up:", [o.Label for o in an.Group])

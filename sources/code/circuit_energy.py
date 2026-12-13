"""circuit_energy.py: first-order check of a closed-loop (circuit) course at a 15 degree bank limit.

Dec 13, 2026. DARPA's DLC-2 course update (Nov 2026 video) describes a circuit-style, closed-loop
course whose curvature supports no more than about 15 degrees of bank, left and right.
Run: python3 circuit_energy.py

Same first-order model and constants as lane_energy.py (ISA sea level; four 20.5 in ducted pods;
FM 0.80 open-rotor referenced on induced power; cruise propulsive efficiency 0.65; drivetrain 0.88;
2.0 m2 wing, AR 9, e 0.8, usable CL 1.1; drag areas from the verified-findings doc).
Steady level coordinated turn: the wing must lift n*W with n = 1/cos(bank); any shortfall is
carried by duct thrust. Not modelled: takeoff, transition, climb, wind, the circuit's real shape
(not published), speed changes between straights and turns.
Units are SI inside; prints use the units shown.
"""
import math
RHO=1.225; G=9.80665; LB=0.45359237; MPH=0.44704; FT=0.3048; NM=1852.0
D=20.5*0.0254; A_POD=math.pi*D*D/4; NPOD=4
FM=0.80; ETA_P=0.65; ETA_D=0.88
S=2.0; AR=9.0; E=0.8; CL_USE=1.1
def f_area(loaded, faired=True):
    f=0.010*S+0.025+0.035
    if loaded: f+=0.03 if faired else 0.08
    return f
def power_bank(m,V,phi_deg,loaded):
    """Electrical power (W) and wing CL in a steady level coordinated turn at bank phi_deg."""
    n=1/math.cos(math.radians(phi_deg)); W=m*G; q=0.5*RHO*V*V
    L=min(n*W,q*S*CL_USE); CL=L/(q*S)
    Dg=q*(f_area(loaded)+S*CL*CL/(math.pi*AR*E))
    Fx=Dg; Fz=n*W-L
    T=math.hypot(Fx,Fz); Tp=T/NPOD
    Vpar=V*Fx/T; Vperp=math.sqrt(max(V*V-Vpar*Vpar,0))
    vi=math.sqrt(Tp/(2*RHO*A_POD))
    for _ in range(300):
        vi=0.5*vi+0.5*Tp/(2*RHO*A_POD*math.sqrt(Vperp**2+(Vpar+vi)**2))
    return NPOD*(Tp*max(Vpar,0)/ETA_P+Tp*vi/FM)/ETA_D, CL
if __name__=="__main__":
    phi=15.0
    print("15 deg bank: load factor %.4f, lateral accel %.3f g"%(1/math.cos(math.radians(phi)),math.tan(math.radians(phi))))
    print("mph  radius_m radius_ft  lap(2 semicircles only)_ft")
    for mph in (25,40,50,60,65,70,75,80,90):
        V=mph*MPH; r=V*V/(G*math.tan(math.radians(phi)))
        print("%3d %8.0f %8.0f %10.0f"%(mph,r,r/FT,2*math.pi*r/FT))
    print("check: straight 275 lb 80 mph %.2f kW (doc 8.1-8.3)"%(power_bank(275*LB,80*MPH,0,True)[0]/1e3))
    for lab,m,loaded,dist in (("loaded 280 lb, 8 nm",280*LB,True,8*NM),("loaded 275 lb, 8 nm",275*LB,True,8*NM),("unloaded 55 lb, 2 nm",55*LB,False,2*NM)):
        print(lab)
        for mph in (60,65,70,75,80):
            V=mph*MPH; t=dist/V
            p0,cl0=power_bank(m,V,0,loaded); p15,cl15=power_bank(m,V,15,loaded)
            print("  %d mph: %.1f min; straight %.2f kW (CL %.2f) -> %.2f kWh; all at 15 deg bank %.2f kW (CL %.2f) -> %.2f kWh (+%.1f%%)"%(mph,t/60,p0/1e3,cl0,p0*t/3.6e6,p15/1e3,cl15,p15*t/3.6e6,100*(p15/p0-1)))

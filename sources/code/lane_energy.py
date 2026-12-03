"""lane_energy.py: rough speed-profile check of the lane-course mission energy.

Dec 2, 2026. Quasi-steady point-mass estimate, not a mission simulation.
Run: python3 lane_energy.py

Same first-order assumptions as the verified-findings doc:
- ISA sea level; four 20.5 in ducted pods; FM 0.80 (open-rotor referenced) on induced power;
  cruise propulsive efficiency 0.65; drivetrain efficiency 0.88.
- 2.0 m2 wing, aspect ratio 9, e 0.8, usable CL 1.1; drag areas from the doc
  (wing CD0 0.010 x S, fuselage and booms 0.025 m2, ducts 0.035 m2, faired payload 0.03 m2).
- Each one-way leg: accelerate from the turn speed to the peak speed, decelerate, then a
  180 degree turn at constant speed flown on duct thrust.
Not modelled: tilt and transition dynamics, edgewise duct losses, wind, climb and descent.
Units are SI inside; prints use the units shown.
"""
import math
RHO=1.225; G=9.80665; LB=0.45359237; MPH=0.44704; FT=0.3048
D=20.5*0.0254; A_POD=math.pi*D*D/4; NPOD=4
FM=0.80; ETA_P=0.65; ETA_D=0.88
S=2.0; AR=9.0; E=0.8; CL_USE=1.1
def f_area(loaded, faired=True):
    f=0.010*S+0.025+0.035
    if loaded: f+=0.03 if faired else 0.08
    return f
def power(m,V,a_long,a_lat,loaded,wing=True):
    """Electrical power (W) at speed V with longitudinal accel a_long and lateral accel a_lat."""
    W=m*G; q=0.5*RHO*V*V
    # wing carries what it can (no wing lift used for the lateral force: turn flown on duct thrust)
    L=min(W,q*S*CL_USE) if wing else 0.0
    CL=L/(q*S) if q>0 and wing else 0.0
    Dg=q*(f_area(loaded)+ (S*CL*CL/(math.pi*AR*E) if wing else 0.0)) if wing else q*(f_area(loaded)-0.010*S)
    Fx=Dg+m*a_long            # along flight path
    Fy=m*a_lat                # centripetal
    Fz=W-L
    T=math.sqrt(Fx*Fx+Fy*Fy+Fz*Fz)
    if T<1e-6: return 0.0
    Tp=T/NPOD
    # speed component along the thrust axis (positive = through the disk from the front)
    Vpar=V*Fx/T; Vperp=math.sqrt(max(V*V-Vpar*Vpar,0))
    # Glauert induced velocity: Tp = 2 rho A vi sqrt(Vperp^2 + (Vpar+vi)^2)
    vi=math.sqrt(Tp/(2*RHO*A_POD))
    for _ in range(200):
        vi_new=Tp/(2*RHO*A_POD*math.sqrt(Vperp**2+(Vpar+vi)**2))
        vi=0.5*vi+0.5*vi_new
    P_shaft=NPOD*(Tp*max(Vpar,0.0)/ETA_P + Tp*vi/FM)
    return P_shaft/ETA_D
def leg(m,loaded,L_leg,v_turn,v_peak,acc,r_turn,wing=True,dt=0.02):
    """One one-way leg: half-turn at v_turn, accelerate, (cruise), decelerate. Returns time s, energy J, peak speed."""
    straight=L_leg  # straight length between turn ends (turn arcs not counted toward scored distance: conservative-neutral)
    d_acc=(v_peak**2-v_turn**2)/(2*acc)
    if 2*d_acc>straight:
        v_peak=math.sqrt(v_turn**2+acc*straight); d_acc=straight/2
    t=0;Eg=0
    # accelerate
    v=v_turn
    while v<v_peak-1e-9:
        Eg+=power(m,v,acc,0,loaded,wing)*dt; v+=acc*dt; t+=dt
    # cruise
    d_c=straight-2*d_acc
    if d_c>0:
        tc=d_c/v_peak; Eg+=power(m,v_peak,0,0,loaded,wing)*tc; t+=tc
    # decelerate
    v=v_peak
    while v>v_turn+1e-9:
        Eg+=power(m,v,-acc,0,loaded,wing)*dt; v-=acc*dt; t+=dt
    # 180 deg turn
    tt=math.pi*r_turn/v_turn
    Eg+=power(m,v_turn,0,v_turn**2/r_turn,loaded,wing)*tt; t+=tt
    return t,Eg,v_peak
if __name__=="__main__":
    print("checks: hover 275 lb %.1f kW, 280 lb %.1f kW, 55 lb %.2f kW"%tuple(power(w*LB,0.0,0,0,True)/1e3 for w in (275,280,55)))
    for mph in (15,30,45,60,80):
        print("  steady level 275 lb at %d mph: %.1f kW"%(mph,power(275*LB,mph*MPH,0,0,True)/1e3))
    print("  steady 80 mph 55 lb unloaded: %.2f kW; 65 mph: %.2f kW"%(power(55*LB,80*MPH,0,0,False)/1e3,power(55*LB,65*MPH,0,0,False)/1e3))
    for name,L_leg,nl,nu in (("2026 lane reused (1,013 ft legs)",1012.7*FT,48,12),("1,000 ft corridor (brief)",1000*FT,49,12)):
        print(name)
        for label,m,loaded,n in (("loaded 280 lb",280*LB,True,nl),("loaded 275 lb",275*LB,True,nl),("unloaded 55 lb",55*LB,False,nu),("unloaded 57.5 lb (tracker)",57.5*LB,False,nu)):
            for wing in (True,False):
                t,Eg,vp=leg(m,loaded,L_leg,25*MPH,72*MPH,0.33*G,15.0,wing)
                print("  %-28s wing=%-5s leg %.1f s, peak %.0f mph, total %.1f min, avg %.1f kW, energy %.2f kWh"%(label,wing,t,vp/MPH,n*t/60,Eg/t/1e3,n*Eg/3.6e6))
    # sensitivity, loaded 280 lb, lane
    print("sensitivity (loaded 280 lb, lane, wing): accel g / peak mph / turn mph -> min, avg kW, kWh")
    for acc in (0.2,0.33,0.5):
        for vp in (40,55,72):
            for vt in (15,25):
                r=15.0 if vt==25 else 9.0
                t,Eg,v=leg(280*LB,True,1012.7*FT,vt*MPH,vp*MPH,acc*G,r)
                print("  %.2f g %2d mph turn %2d mph r=%2.0f m: %5.1f min, %5.1f kW, %5.2f kWh"%(acc,v/MPH,vt,r,48*t/60,Eg/t/1e3,48*Eg/3.6e6))
    print("sensitivity unloaded 55 lb:")
    for acc in (0.2,0.33,0.5):
        for vp in (40,72):
            t,Eg,v=leg(55*LB,False,1012.7*FT,25*MPH,vp*MPH,acc*G,15.0)
            print("  %.2f g %2d mph: %5.1f min, %5.1f kW, %5.2f kWh"%(acc,v/MPH,12*t/60,Eg/t/1e3,12*Eg/3.6e6))
    print("turn thrust check (loaded 280 lb):")
    m=280*LB
    for vt,r in ((25,15.0),(21,15.0),(16,15.0),(15,9.0)):
        v=vt*MPH; alat=v*v/r; W=m*G; L=min(W,0.5*RHO*v*v*S*CL_USE)
        T=math.sqrt((W-L)**2+(m*alat)**2+(0.5*RHO*v*v*f_area(True))**2)
        print("  %d mph, r=%.0f m: lateral %.2f g, thrust %.2f x weight, %.1f kW, %.1f s per turn"%(vt,r,alat/G,T/W,power(m,v,0,alat,True)/1e3,math.pi*r/v))
    print("takeoff and landing adders: loaded 18.5 s at hover %.2f kWh; unloaded 45 s at hover %.2f kWh"%(power(m,0,0,0,True)*18.5/3.6e6,power(55*LB,0,0,0,False)*45/3.6e6))

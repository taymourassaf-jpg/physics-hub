from math import *
def N(x,s=3):
    v=float(f"{x:.{s}g}")
    return ('%g'%v) if (1e-3<=abs(v)<1e6 or v==0) else '%.*e'%(s-1,v)
T=lambda t,a,u,ex:(t,'num',a,u,ex)
X=lambda t,ex:(t,'text','','',ex)
g=9.8; k=8.99e9
MR='Mathematical routines'; TBR='Translation between representations'; LAB='Experimental design and analysis'; QQT='Qualitative and quantitative translation'
def tb(rows): return ' Data: '+'; '.join(rows)+'.'
G={}
# ---- AP 1 / C Mech
G['kinematics']=(LAB,"A cart is released from rest at different distances d up a long, straight, low-friction track. A stopwatch measures the time t for the cart to roll down to the bottom."+tb([f"d = {d:.2f} m, t = {sqrt(2*d/0.8):.2f} s" for d in (0.2,0.4,0.6,0.8,1.0)]),[
 X("Which two quantities should be plotted to give a straight-line graph from which the cart's acceleration can be found? Say which goes on each axis.","Plot d on the vertical axis and t² on the horizontal axis. From d = vᵢt + ½at² with vᵢ = 0, d = ½a·t², so the graph is a straight line through the origin with slope ½a."),
 T("What is the slope of your d against t² graph?","0.4","m/s²","Each row gives d/t² ≈ 0.40 m/s² (for example 1.00 / 1.58² = 0.40), so the slope is 0.40 m/s²."),
 T("Use the slope to find the cart's acceleration.","0.8","m/s²","slope = ½a, so a = 2 × 0.40 = 0.80 m/s²."),
 X("Describe one way to reduce the uncertainty in the measured times.","Repeat each timing several times and average, or use a photogate instead of a hand stopwatch to remove reaction-time error. Using larger distances also makes timing errors a smaller fraction of t.")])
G['forces']=(QQT,"Block A (2.0 kg) and block B (3.0 kg) sit side by side, touching, on a frictionless floor. A horizontal 10 N push is applied to A, so both blocks accelerate together.",[
 T("What is the acceleration of the blocks?","2","m/s²","Treat both blocks as one system: F_net = (2.0 + 3.0)a, so a = 10/5.0 = 2.0 m/s²."),
 T("What is the size of the contact force A exerts on B?","6","N","The only horizontal force on B is the contact force: F = m_B a = 3.0 × 2.0 = 6.0 N."),
 X("The same 10 N push is now applied to B from the other side instead. Indicate whether the contact force between the blocks is greater than, less than, or equal to before, and justify.","Less than (it becomes 4.0 N). The acceleration is still 2.0 m/s², but now the contact force only has to accelerate A, which has the smaller mass: F = m_A a = 2.0 × 2.0 = 4.0 N.")])
h=1.0/(0.5*g)
G['ap-u3']=(MR,"A 0.50 kg block is pushed against a spring (k = 200 N/m), compressing it 0.10 m, and released. It slides along a frictionless floor and up a frictionless ramp.",[
 T("Starting from conservation of energy, find the block's speed after it leaves the spring.","2","m/s","½kx² = ½mv²: ½ × 200 × 0.10² = 1.0 J = ½ × 0.50 × v², so v = 2.0 m/s."),
 T("What maximum height does the block reach on the ramp?",N(h),"m",f"All 1.0 J becomes gravitational energy: mgh = 1.0, h = 1.0 / (0.50 × 9.8) ≈ {N(h)} m."),
 X("The spring is now compressed 0.20 m instead. Indicate whether the new height is greater than, less than, or equal to twice the original height, and justify.","Greater than twice: it is four times the height. The spring energy ½kx² depends on x², so doubling x quadruples the energy, and all of it becomes mgh.")])
G['ap-u4']=(TBR,"Cart A (1.0 kg) moves right at 3.0 m/s on a level track and collides with cart B (2.0 kg), which is at rest. The carts stick together.",[
 T("What is the speed of the carts just after the collision?","1","m/s","Momentum is conserved: 1.0 × 3.0 = (1.0 + 2.0)v, so v = 1.0 m/s."),
 T("How much kinetic energy is lost in the collision?","3","J","Before: ½ × 1.0 × 3.0² = 4.5 J. After: ½ × 3.0 × 1.0² = 1.5 J. Lost: 3.0 J."),
 X("Describe the position–time graph of the two-cart system's centre of mass before and after the collision.","One straight line with the same slope throughout (1.0 m/s). No external horizontal force acts, so the centre of mass keeps a constant velocity; the collision does not change it.")])
d=[(0.10,2.0),(0.20,4.0),(0.30,6.0),(0.40,8.0)]
G['ap-u5']=(LAB,"Students wrap a string around a turntable and pull with different forces to apply different torques τ. A sensor measures the angular acceleration α each time."+tb([f"τ = {a:.2f} N·m, α = {b:.1f} rad/s²" for a,b in d]),[
 X("Which quantities should be plotted to find the turntable's rotational inertia from a straight-line graph?","Plot α (vertical) against τ (horizontal). From τ = Iα, α = (1/I)τ, so the slope is 1/I."),
 T("What is the slope of the α against τ graph?","20","1/(kg·m²)","Slope = 8.0 / 0.40 = 20 rad/s² per N·m, i.e. 20 kg⁻¹·m⁻²."),
 T("What is the rotational inertia of the turntable?","0.05","kg·m²","I = 1/slope = 1/20 = 0.050 kg·m²."),
 X("In a repeat experiment the best-fit line crosses the τ axis at a small positive value instead of the origin. What does this suggest?","There is a friction torque at the axle: some applied torque is needed just to overcome friction before the turntable speeds up, so α is zero until τ exceeds the friction torque.")])
v=sqrt(4*g*0.9/3); vh=sqrt(g*0.9)
G['ap-u6']=(QQT,"Two solid cylinders (I = ½MR²) have the same mass, but cylinder 2 has twice the radius of cylinder 1. Both are released from rest at the same height on the same ramp and roll without slipping.",[
 X("Indicate whether cylinder 1 reaches the bottom before, after, or at the same time as cylinder 2, and justify.","At the same time. Mgh = ½Mv² + ½(½MR²)(v/R)² gives v = √(4gh/3): M and R cancel, so both have the same speed at every height."),
 T("The ramp is 0.90 m high. How fast are the cylinders moving at the bottom?",N(v),"m/s",f"v = √(4gh/3) = √(4 × 9.8 × 0.90 / 3) ≈ {N(v)} m/s."),
 T("A thin hoop (I = MR²) is rolled down the same ramp. How fast is it moving at the bottom?",N(vh),"m/s",f"Mgh = ½Mv² + ½Mv², so v = √(gh) = √(9.8 × 0.90) ≈ {N(vh)} m/s: slower, because more of its energy goes into rotation.")])
Ls=(0.2,0.4,0.6,0.8,1.0)
G['ap-u7']=(LAB,"Students measure the period T of a simple pendulum for several lengths L by timing 10 swings and dividing by 10."+tb([f"L = {L:.2f} m, T = {2*pi*sqrt(L/g):.3f} s" for L in Ls]),[
 X("Which quantities should be graphed to determine g from the slope of a straight line?","Plot T² (vertical) against L (horizontal). From T = 2π√(L/g), T² = (4π²/g)L, a straight line through the origin with slope 4π²/g."),
 T("What is the slope of the T² against L graph?",N(4*pi**2/g),"s²/m",f"For example 2.007² / 1.00 = 4.03 s²/m; every row gives about {N(4*pi**2/g)} s²/m."),
 T("Use the slope to find g.",N(g),"m/s²","g = 4π² / slope = 39.48 / 4.03 ≈ 9.8 m/s²."),
 X("Why did the students time 10 swings instead of one?","The reaction-time error in starting and stopping the stopwatch is the same for 10 swings as for one, so dividing by 10 makes the error in each period ten times smaller.")])
vv=sqrt(2*g*0.8)
G['ap-u8']=(MR,"An open water tank has a small hole in its side, 0.80 m below the water surface. The hole's area is 2.0 cm², much smaller than the tank's.",[
 T("Starting from Bernoulli's equation, find the speed of the water leaving the hole.",N(vv),"m/s",f"Both surfaces are at atmospheric pressure and the top surface is nearly still: ρgh = ½ρv², so v = √(2gh) = √(2 × 9.8 × 0.80) ≈ {N(vv)} m/s."),
 T("What is the volume flow rate out of the hole?",N(vv*2e-4),"m³/s",f"Q = Av = 2.0×10⁻⁴ × {N(vv)} ≈ {N(vv*2e-4)} m³/s."),
 X("As the tank drains, does the speed of the water leaving the hole increase, decrease, or stay the same? Justify.","It decreases. The depth h of water above the hole gets smaller, so the pressure difference driving the flow (ρgh) gets smaller, and v = √(2gh) falls.")])
# ---- AP 2 / C E&M
G['ap2-u9']=(TBR,"An ideal gas goes round a rectangular cycle on a PV diagram: 1→2 expansion at 2.0×10⁵ Pa from 1.0×10⁻³ m³ to 3.0×10⁻³ m³; 2→3 pressure drops to 1.0×10⁵ Pa at constant volume; 3→4 compression at 1.0×10⁵ Pa back to 1.0×10⁻³ m³; 4→1 pressure rises at constant volume.",[
 T("How much work does the gas do during 1→2?","400","J","W_by gas = PΔV = 2.0×10⁵ × 2.0×10⁻³ = 400 J."),
 T("What is the net work done by the gas in one full cycle?","200","J","Net work = enclosed area = (2.0×10⁵ − 1.0×10⁵) × 2.0×10⁻³ = 200 J (400 J by the gas, 200 J on it during 3→4)."),
 X("Over one full cycle, is the net heat into the gas positive, negative or zero? Justify using the first law.","Positive (+200 J). The gas returns to its starting state, so ΔU = 0. Then Q = ΔU + W_by gas = 0 + 200 J: the gas takes in 200 J more heat than it gives out.")])
G['ap2-u10']=(QQT,"A +2.0 nC charge sits at x = 0 and a +8.0 nC charge sits at x = 0.30 m.",[
 T("At what position between them is the electric field zero?","0.1","m","kq/x² = k(4q)/(0.30 − x)², so (0.30 − x) = 2x and x = 0.10 m."),
 X("Is the electric potential also zero at that point? Justify.","No. Both charges are positive, so each contributes positive potential (V = kq/r is a scalar and they add). A zero field only means the potential is not changing there, not that it is zero."),
 T("What is the electric potential at that point?",N(k*(2e-9/0.1+8e-9/0.2)),"V",f"V = k(q₁/r₁ + q₂/r₂) = 8.99×10⁹ × (2.0×10⁻⁹/0.10 + 8.0×10⁻⁹/0.20) ≈ {N(k*(2e-9/0.1+8e-9/0.2))} V.")])
G['ap2-u11']=(LAB,"To find a battery's emf ε and internal resistance r, students connect different resistors across it and measure the current I and the terminal voltage V each time."+tb([f"I = {i:.1f} A, V = {9-0.5*i:.2f} V" for i in (0.5,1.0,1.5,2.0)]),[
 X("What graph should the students make, and how do the slope and intercept relate to ε and r?","Plot V (vertical) against I (horizontal). V = ε − Ir is a straight line: the vertical intercept is ε and the slope is −r."),
 T("What is the battery's emf?","9","V","Extending the line to I = 0: each 0.5 A raises V by 0.25 V, so V at I = 0 is 8.75 + 0.25 = 9.0 V."),
 T("What is its internal resistance?","0.5","Ω","Slope = (8.00 − 8.75)/(2.0 − 0.5) = −0.50 V/A, so r = 0.50 Ω.")])
vi=sqrt(2*1.6e-19*500/1.67e-27); r=1.67e-27*vi/(1.6e-19*0.25)
G['ap2-u12']=(MR,"In a mass spectrometer, protons (m = 1.67×10⁻²⁷ kg, q = 1.6×10⁻¹⁹ C) start at rest, are accelerated through 500 V, and then enter a 0.25 T magnetic field at right angles.",[
 T("What speed do the protons reach?",N(vi),"m/s",f"qΔV = ½mv²: v = √(2 × 1.6×10⁻¹⁹ × 500 / 1.67×10⁻²⁷) ≈ {N(vi)} m/s."),
 T("What is the radius of their path in the field?",N(r),"m",f"qvB = mv²/r, so r = mv/(qB) ≈ {N(r)} m."),
 X("Deuterons (same charge, twice the mass) go through the same device. Indicate whether their radius is greater than, less than, or equal to the protons', and justify.","Greater, by a factor of √2. They gain the same kinetic energy qΔV, so v ∝ 1/√m, and r = mv/(qB) ∝ m × (1/√m) = √m.")])
G['ap2-u13']=(TBR,"An object stands 30 cm in front of a diverging lens with focal length −15 cm.",[
 T("Where is the image? (Use a negative value for an image on the same side as the object.)","-10","cm","1/dᵢ = 1/f − 1/d₀ = −1/15 − 1/30 = −3/30, so dᵢ = −10 cm."),
 T("What is the magnification?",N(1/3),"","M = −dᵢ/d₀ = 10/30 ≈ 0.333."),
 X("Describe two principal rays you would draw to locate this image, and state the image's type.","A ray parallel to the axis leaves the lens as if coming from the near focal point; a ray aimed at the lens centre goes straight through. Tracing the diverging rays back, they meet 10 cm in front of the lens: the image is virtual, upright and smaller.")])
fs=(200,250,400,500)
G['ap2-u14']=(LAB,"Students set up standing waves in a tube and use them to measure the wavelength λ of sound at several frequencies f."+tb([f"f = {f} Hz, λ = {340/f:.2f} m" for f in fs]),[
 X("Which quantities should be graphed so that the slope gives the speed of sound?","Plot λ (vertical) against 1/f (horizontal). Since v = fλ, λ = v × (1/f): a straight line through the origin with slope v."),
 T("What speed of sound do the data give?","340","m/s","Slope: for example λ/(1/f) = 0.68 × 500 = 340 m/s; every row agrees."),
 X("Give one reason the measured speed might differ from a textbook value.","The air temperature affects sound speed (it rises about 0.6 m/s per °C), and the antinode sits slightly beyond the open end of the tube, so measured lengths can be slightly off unless an end correction is used.")])
phi=4.14e-15*7.5e14-1.0
G['ap2-u15']=(QQT,"Light of frequency 7.5×10¹⁴ Hz falls on a metal and the stopping voltage is 1.0 V. Use h = 4.14×10⁻¹⁵ eV·s.",[
 T("What is the work function of the metal?",N(phi),"eV",f"eV_stop = hf − φ: φ = 4.14×10⁻¹⁵ × 7.5×10¹⁴ − 1.0 ≈ {N(phi)} eV."),
 T("What stopping voltage is needed for light of 1.0×10¹⁵ Hz?",N(4.14-phi),"V",f"eV_stop = 4.14 − {N(phi)} ≈ {N(4.14-phi)} eV, so about {N(4.14-phi)} V."),
 X("The 7.5×10¹⁴ Hz light is made twice as bright. Indicate whether the stopping voltage increases, decreases, or stays the same, and justify.","It stays the same. Brighter light means more photons per second, so more electrons, but each photon still has energy hf, so the maximum kinetic energy (and stopping voltage) is unchanged.")])
G['cm-u1']=(MR,"A particle moves along the x-axis with position x(t) = 2t³ − 9t² + 12t, with x in metres and t in seconds.",[
 T("At what time is the particle first momentarily at rest?","1","s","v = dx/dt = 6t² − 18t + 12 = 6(t − 1)(t − 2) = 0, so first at t = 1 s (and again at t = 2 s)."),
 T("What total distance does it travel from t = 0 to t = 3 s?","11","m","x(0) = 0, x(1) = 5, x(2) = 4, x(3) = 9. Distance = 5 + 1 + 5 = 11 m."),
 X("At t = 1.8 s, is the particle speeding up or slowing down? Justify.","Slowing down. v(1.8) = −0.96 m/s (negative) while a = 12t − 18 = +3.6 m/s² (positive). Velocity and acceleration have opposite signs.")])
G['ce-u8']=(TBR,"A solid insulating sphere of radius 0.10 m carries +5.0 nC spread uniformly through its volume.",[
 T("What is the field strength 0.05 m from the centre?",N(k*5e-9*0.05/0.1**3),"N/C",f"Inside, Gauss's law gives E = kQr/R³ = 8.99×10⁹ × 5.0×10⁻⁹ × 0.05 / 0.10³ ≈ {N(k*5e-9*0.05/0.1**3)} N/C."),
 T("What is the field strength 0.20 m from the centre?",N(k*5e-9/0.04),"N/C",f"Outside, E = kQ/r² = 8.99×10⁹ × 5.0×10⁻⁹ / 0.20² ≈ {N(k*5e-9/0.04)} N/C."),
 X("Describe the graph of E against r from r = 0 to r = 0.30 m.","E rises linearly from zero at the centre to a maximum at r = R = 0.10 m, then falls off as 1/r² outside. It is continuous at the surface.")])
Q=3000*0.2/k
G['ce-u9']=(QQT,"An isolated conducting sphere of radius 0.20 m is charged to a potential of 3000 V.",[
 T("What charge is on the sphere?",N(Q),"C",f"V = kQ/R, so Q = VR/k = 3000 × 0.20 / 8.99×10⁹ ≈ {N(Q)} C."),
 T("What is the electric potential at the sphere's centre?","3000","V","Inside a conductor E = 0, so the potential is the same everywhere inside as at the surface: 3000 V."),
 X("It is joined by a long wire to a distant, uncharged sphere of radius 0.05 m. Afterwards, which sphere has the stronger field at its surface? Justify.","The smaller sphere. Connected conductors end at the same potential V, and at a sphere's surface E = V/R, so the smaller radius gives the larger field.")])
ts=(0,2,4,6,8)
G['ce-u10']=(LAB,"A charged capacitor discharges through a resistor. Students record the voltage V across it every 2 s."+tb([f"t = {t} s, V = {10*exp(-t/4):.2f} V" for t in ts]),[
 X("What should be plotted to give a straight line, and what does its slope tell you?","Plot ln V (vertical) against t (horizontal). V = V₀e^(−t/RC) gives ln V = ln V₀ − t/RC: a straight line with slope −1/RC."),
 T("What is the time constant RC?","4","s","ln V drops by 0.50 every 2 s, so the slope is −0.25 s⁻¹ and RC = 1/0.25 = 4.0 s."),
 T("The capacitance is 100 µF. What is the resistance?","40000","Ω","R = RC / C = 4.0 / 100×10⁻⁶ = 40 000 Ω.")])
G['ce-u13']=(MR,"A square wire loop, 0.10 m on each side with resistance 0.50 Ω, moves at a steady 2.0 m/s into a region of 0.80 T magnetic field perpendicular to the loop.",[
 T("What emf is induced while the loop is entering the field?","0.16","V","ε = BLv = 0.80 × 0.10 × 2.0 = 0.16 V."),
 T("What current flows in the loop?","0.32","A","I = ε/R = 0.16/0.50 = 0.32 A."),
 T("What force is needed to keep the loop moving at constant speed?",N(0.8*0.32*0.1),"N",f"The magnetic force on the leading edge is BIL = 0.80 × 0.32 × 0.10 ≈ {N(0.8*0.32*0.1)} N, opposing the motion, so the same push is needed."),
 X("Once the loop is completely inside the field, what happens to the current? Explain.","It drops to zero. The flux through the loop is no longer changing, so no emf is induced (Faraday's law).")])

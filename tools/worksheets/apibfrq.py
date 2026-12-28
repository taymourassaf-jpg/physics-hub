from math import *
def f(x,s=3):
    return float(f"{x:.{s}g}")
def N(x,s=3):  # string number
    v=f(x,s); return ('%g'%v) if abs(v)<1e6 and abs(v)>=1e-3 or v==0 else '%.*e'%(s-1,v)
T=lambda t,a,u,ex:(t,'num',a,u,ex)
X=lambda t,ex:(t,'text','','',ex)
g=9.8
G = {
'ap-u5': [
 ("A uniform 2.0 m plank of mass 10 kg rests on a pivot at its centre. A 30 kg child sits 0.80 m to the left of the pivot (g = 9.8 m/s²).",[
  T("What torque does the child's weight produce about the pivot?",N(30*g*0.8),"N·m",f"τ = rF = 0.80 × (30 × 9.8) = {N(30*g*0.8)} N·m."),
  T("How far to the right of the pivot must a 40 kg child sit to balance the plank?","0.6","m","Balance: 30 × 9.8 × 0.80 = 40 × 9.8 × d, so d = 24/40 = 0.60 m. (The plank's own weight acts at the pivot, so it gives no torque.)"),
  X("Explain why the plank's own weight does not appear in the balance equation.","Its weight acts at its centre of mass, which is at the pivot, so its lever arm (and torque) about the pivot is zero.")]),
 ("A wheel with rotational inertia 0.40 kg·m² starts from rest. A constant net torque of 2.0 N·m acts for 3.0 s.",[
  T("What is its angular acceleration?","5","rad/s²","α = τ_net/I = 2.0/0.40 = 5.0 rad/s²."),
  T("What is its angular velocity after 3.0 s?","15","rad/s","ω = ω₀ + αt = 0 + 5.0 × 3.0 = 15 rad/s."),
  X("If the same mass were moved further from the axis, how would the angular acceleration change? Explain.","It would be smaller: moving mass away from the axis increases I, and α = τ/I, so the same torque gives less angular acceleration.")])],
'ap-u6': [
 ("A solid disc (I = ½MR²) of mass 2.0 kg and radius 0.10 m spins at 20 rad/s.",[
  T("What is its rotational inertia?","0.01","kg·m²","I = ½MR² = ½ × 2.0 × 0.10² = 0.010 kg·m²."),
  T("What is its rotational kinetic energy?","2","J","K = ½Iω² = ½ × 0.010 × 20² = 2.0 J."),
  X("A second identical disc, not spinning, is dropped onto it and they spin together. What happens to the angular velocity and to the kinetic energy?","Angular momentum is conserved, so with double I the angular velocity halves to 10 rad/s. Kinetic energy halves (to 1.0 J): the rest is turned into thermal energy by friction between the discs.")]),
 ("A 0.50 kg solid ball (I = (2/5)MR²) rolls without slipping at 4.0 m/s.",[
  T("What is its translational kinetic energy?","4","J","K_trans = ½mv² = ½ × 0.50 × 4.0² = 4.0 J."),
  T("What is its total kinetic energy, including rotation?","5.6","J","K_rot = ½Iω² = ½(2/5)mR²(v/R)² = (1/5)mv² = 1.6 J, so total = 4.0 + 1.6 = 5.6 J."),
  X("Explain why a rolling ball needs more energy than a sliding block of the same mass and speed.","Part of its energy goes into spinning (rotational kinetic energy) as well as moving forward, so the total kinetic energy is larger.")])],
'ap-u7': [
 ("A 0.20 kg mass on a spring (k = 80 N/m) is pulled 0.050 m from equilibrium and released on a smooth surface.",[
  T("What is the period of the oscillation?",N(2*pi*sqrt(0.2/80)),"s",f"T = 2π√(m/k) = 2π√(0.20/80) ≈ {N(2*pi*sqrt(0.2/80))} s."),
  T("What is the maximum speed of the mass?",N(0.05*sqrt(80/0.2)),"m/s",f"½kA² = ½mv²max, so v = A√(k/m) = 0.050 × √400 = {N(0.05*sqrt(80/0.2))} m/s."),
  X("If the amplitude were doubled, what would happen to the period and the maximum speed?","The period stays the same (it doesn't depend on amplitude). The maximum speed doubles, because v_max = A√(k/m).")]),
 ("A simple pendulum is 1.2 m long (g = 9.8 m/s²).",[
  T("What is its period?",N(2*pi*sqrt(1.2/g)),"s",f"T = 2π√(L/g) = 2π√(1.2/9.8) ≈ {N(2*pi*sqrt(1.2/g))} s."),
  T("What length would give a period of exactly 2.0 s?",N(g*(2/(2*pi))**2),"m",f"L = g(T/2π)² = 9.8 × (2.0/2π)² ≈ {N(g*(2/(2*pi))**2)} m."),
  X("Describe where the bob's kinetic and potential energies are greatest during a swing.","Kinetic energy is greatest at the lowest point (fastest). Gravitational potential energy is greatest at the two highest points, where the bob momentarily stops.")])],
'ap-u8': [
 ("A wooden block (density 600 kg/m³, volume 0.0020 m³) floats in water (1000 kg/m³). g = 9.8 m/s².",[
  T("What is the weight of the block?",N(600*0.002*g),"N",f"W = ρVg = 600 × 0.0020 × 9.8 = {N(600*0.002*g)} N."),
  T("What volume of the block is under water?","0.0012","m³","Floating: buoyant force = weight, so 1000 × V_sub × 9.8 = 11.76, giving V_sub = 0.0012 m³ (60% of the block)."),
  X("Explain why a steel ship floats even though steel is denser than water.","The ship's hull encloses a lot of air, so its average density is less than water's. It displaces a weight of water equal to its own weight before it sinks too far.")]),
 ("Water flows at 2.0 m/s through a pipe of cross-section 0.010 m², which narrows to 0.0040 m² at the same height.",[
  T("What is the speed in the narrow section?","5","m/s","A₁v₁ = A₂v₂: v₂ = 0.010 × 2.0 / 0.0040 = 5.0 m/s."),
  T("By how much does the pressure drop in the narrow section? (ρ = 1000 kg/m³)","10500","Pa","Bernoulli at equal height: ΔP = ½ρ(v₂² − v₁²) = ½ × 1000 × (25 − 4) = 10 500 Pa."),
  X("Use this idea to explain why a shower curtain is pulled inward when the shower runs.","Moving air and water inside the shower have higher speed, so lower pressure than the still air outside. The higher outside pressure pushes the curtain in.")])],
'cm-u1': [
 ("A particle moves along x with velocity v(t) = 6t − 3t² (m/s), starting at x = 0 when t = 0.",[
  T("At what time t > 0 is the particle momentarily at rest?","2","s","v = 0: 6t − 3t² = 3t(2 − t) = 0, so t = 2.0 s."),
  T("What is its position at t = 2 s?","4","m","x = ∫₀² (6t − 3t²) dt = [3t² − t³]₀² = 12 − 8 = 4.0 m."),
  X("Is the particle speeding up or slowing down at t = 1.5 s? Explain using signs.","At t = 1.5 s, v = 9 − 6.75 = 2.25 m/s (positive) and a = 6 − 6t = −3 m/s² (negative). Opposite signs mean it is slowing down.")]),
 ("A cart's acceleration is a(t) = 4 − 2t (m/s²). It starts from rest at the origin.",[
  T("What is its velocity at t = 3 s?","3","m/s","v = ∫₀³ (4 − 2t) dt = [4t − t²]₀³ = 12 − 9 = 3.0 m/s."),
  T("What is its maximum velocity?","4","m/s","Maximum when a = 0: t = 2 s, v = 4(2) − 2² = 4.0 m/s."),
  X("Sketch in words the shape of the velocity–time graph from t = 0 to t = 4 s.","An upside-down parabola v = 4t − t²: it starts at 0, rises to a peak of 4 m/s at t = 2 s, and falls back to 0 at t = 4 s.")])],
'ap2-u10': [
 ("Two point charges, +3.0 µC and −3.0 µC, are 0.20 m apart (k = 8.99 × 10⁹ N·m²/C²).",[
  T("What is the magnitude of the force between them?",N(8.99e9*9e-12/0.04),"N",f"F = k|q₁q₂|/r² = 8.99×10⁹ × (3.0×10⁻⁶)² / 0.20² ≈ {N(8.99e9*9e-12/0.04)} N (attractive)."),
  T("What is the electric field strength at the midpoint between them?",N(2*8.99e9*3e-6/0.01),"N/C",f"Each gives E = kq/r² = 8.99×10⁹ × 3.0×10⁻⁶ / 0.10² ≈ 2.7×10⁶ N/C, both pointing toward the negative charge, so total ≈ {N(2*8.99e9*3e-6/0.01)} N/C."),
  X("Explain why the two fields add at the midpoint instead of cancelling.","The field from the positive charge points away from it (toward the negative charge), and the field from the negative charge points toward it. Both point the same way, so they add.")]),
 ("A small sphere with charge +2.0 nC is placed in a uniform field of 5000 N/C pointing east.",[
  T("What force acts on it?",N(2e-9*5000),"N",f"F = qE = 2.0×10⁻⁹ × 5000 = {N(2e-9*5000)} N, east."),
  T("An electron replaces it. What force acts on the electron? (e = 1.6×10⁻¹⁹ C)",N(1.6e-19*5000),"N",f"F = eE = 1.6×10⁻¹⁹ × 5000 = {N(1.6e-19*5000)} N, west (opposite the field)."),
  X("Two neutral metal spheres touch, and a charged rod is brought near one side. Explain how they can be left with opposite charges.","The rod pushes or pulls free electrons to one sphere, leaving opposite charge on the other (induction). Separating the spheres while the rod is near traps the opposite charges on each.")])],
'ce-u8': [
 ("A thin spherical shell of radius 0.10 m carries a total charge of +4.0 nC spread evenly (k = 8.99 × 10⁹).",[
  T("What is the field strength 0.20 m from the centre?",N(8.99e9*4e-9/0.04),"N/C",f"Outside, the shell acts like a point charge: E = kQ/r² = 8.99×10⁹ × 4.0×10⁻⁹ / 0.20² ≈ {N(8.99e9*4e-9/0.04)} N/C."),
  T("What is the field strength 0.05 m from the centre (inside the shell)?","0","N/C","A Gaussian sphere inside encloses no charge, so by symmetry E = 0."),
  X("Explain, using Gauss's law, why the field inside is zero.","For a spherical Gaussian surface inside the shell, Q_enc = 0, so the total flux is zero. By symmetry E has the same size everywhere on that surface and points radially, so E must be zero.")]),
 ("A long straight wire carries a uniform charge of 3.0 × 10⁻⁸ C/m (ε₀ = 8.85 × 10⁻¹² C²/N·m²).",[
  T("What is the field 0.10 m from the wire?",N(3e-8/(2*pi*8.85e-12*0.1)),"N/C",f"E = λ/(2πε₀r) = 3.0×10⁻⁸ / (2π × 8.85×10⁻¹² × 0.10) ≈ {N(3e-8/(2*pi*8.85e-12*0.1))} N/C."),
  T("What is the field 0.30 m from the wire?",N(3e-8/(2*pi*8.85e-12*0.3)),"N/C",f"E ∝ 1/r, so it is one third: ≈ {N(3e-8/(2*pi*8.85e-12*0.3))} N/C."),
  X("Describe the Gaussian surface you used and why it makes the calculation easy.","A cylinder coaxial with the wire. E is radial and the same size on the curved side, so flux = E(2πrL); the flat ends have no flux. Then E(2πrL) = λL/ε₀.")])],
'ap2-u9': [
 ("0.50 mol of an ideal gas is held at 300 K in a 0.010 m³ container (R = 8.31 J/mol·K).",[
  T("What is its pressure?",N(0.5*8.31*300/0.01),"Pa",f"P = nRT/V = 0.50 × 8.31 × 300 / 0.010 ≈ {N(0.5*8.31*300/0.01)} Pa."),
  T("The gas is heated at constant volume to 450 K. What is the new pressure?",N(0.5*8.31*450/0.01),"Pa",f"P ∝ T at constant V: P₂ = P₁ × 450/300 ≈ {N(0.5*8.31*450/0.01)} Pa."),
  X("How much work is done on the gas in this constant-volume heating? Explain.","None: W = −PΔV and the volume doesn't change, so all the heat added goes into internal energy (ΔU = Q).")]),
 ("A gas expands at a constant pressure of 2.0 × 10⁵ Pa from 0.0030 m³ to 0.0050 m³ while absorbing 1000 J of heat.",[
  T("How much work is done on the gas?","-400","J","W = −PΔV = −2.0×10⁵ × 0.0020 = −400 J (the gas does 400 J of work on its surroundings)."),
  T("What is the change in internal energy?","600","J","ΔU = Q + W = 1000 + (−400) = 600 J."),
  X("Does the temperature of the gas rise or fall? Explain.","It rises. Internal energy of an ideal gas depends only on temperature, and ΔU is positive. (Also, PV = nRT and V increased at constant P.)")])],
'ap2-u12': [
 ("A proton (m = 1.67 × 10⁻²⁷ kg, q = 1.6 × 10⁻¹⁹ C) enters a 0.20 T field at 3.0 × 10⁶ m/s, perpendicular to the field.",[
  T("What magnetic force acts on it?",N(1.6e-19*3e6*0.2),"N",f"F = qvB = 1.6×10⁻¹⁹ × 3.0×10⁶ × 0.20 = {N(1.6e-19*3e6*0.2)} N."),
  T("What is the radius of its circular path?",N(1.67e-27*3e6/(1.6e-19*0.2)),"m",f"r = mv/(qB) = 1.67×10⁻²⁷ × 3.0×10⁶ / (1.6×10⁻¹⁹ × 0.20) ≈ {N(1.67e-27*3e6/(1.6e-19*0.2))} m."),
  X("Explain why the proton's speed stays constant while it moves in the field.","The magnetic force is always perpendicular to the velocity, so it does no work. It changes the direction of motion but not the speed.")]),
 ("A long straight wire carries 10 A (μ₀ = 4π × 10⁻⁷ T·m/A).",[
  T("What is the magnetic field 0.050 m from the wire?",N(4*pi*1e-7*10/(2*pi*0.05)),"T",f"B = μ₀I/(2πr) = 4π×10⁻⁷ × 10 / (2π × 0.050) = {N(4*pi*1e-7*10/(2*pi*0.05))} T."),
  T("A second parallel wire 0.050 m away carries 5.0 A. What force acts on 1.0 m of it?",N(4e-5*5*1),"N",f"F = BIL = 4.0×10⁻⁵ × 5.0 × 1.0 = {N(4e-5*5)} N."),
  X("If both currents flow the same way, do the wires attract or repel? Use the right-hand rule to explain.","They attract. The first wire's field at the second wire, combined with the second current via F = IL × B, gives a force pointing back toward the first wire.")])],
'ap2-u13': [
 ("An object 4.0 cm tall is 15 cm in front of a converging lens of focal length 10 cm.",[
  T("Where is the image?","30","cm","1/d_i = 1/10 − 1/15 = 1/30, so d_i = 30 cm on the far side (real)."),
  T("How tall is the image?","8","cm","M = −d_i/d_o = −30/15 = −2, so the image is 8.0 cm tall (inverted)."),
  X("Describe the image fully (real or virtual, upright or inverted, larger or smaller).","Real (it can be formed on a screen), inverted and magnified ×2.")]),
 ("Light travels from glass (n = 1.50) toward air (n = 1.00).",[
  T("What is the critical angle?",N(degrees(asin(1/1.5))),"°",f"sin θ_c = 1.00/1.50, so θ_c ≈ {N(degrees(asin(1/1.5)))}°."),
  T("A ray hits the surface at 30°. What is the angle of refraction in air?",N(degrees(asin(1.5*sin(radians(30))))),"°",f"1.50 sin 30° = 1.00 sin θ, so sin θ = 0.75 and θ ≈ {N(degrees(asin(0.75)))}°."),
  X("Explain how optical fibres use this to carry light.","Light hits the fibre walls at angles greater than the critical angle, so it is totally internally reflected again and again and stays inside the fibre.")])],
'ap2-u14': [
 ("Red light (λ = 650 nm) passes through two slits 0.25 mm apart onto a screen 1.5 m away.",[
  T("What is the spacing between bright fringes?",N(650e-9*1.5/0.25e-3),"m",f"Δy = λL/d = 650×10⁻⁹ × 1.5 / 0.25×10⁻³ ≈ {N(650e-9*1.5/0.25e-3)} m (3.9 mm)."),
  T("At what angle is the second-order bright fringe?",N(degrees(asin(2*650e-9/0.25e-3))),"°",f"d sin θ = 2λ: sin θ = 2 × 650×10⁻⁹ / 0.25×10⁻³ = 0.0052, θ ≈ {N(degrees(asin(2*650e-9/0.25e-3)))}°."),
  X("How would the pattern change if blue light were used instead? Explain.","The fringes would be closer together, because blue light has a shorter wavelength and the spacing is proportional to λ.")]),
 ("A string 0.80 m long, fixed at both ends, carries waves at 120 m/s.",[
  T("What is the frequency of the fundamental?","75","Hz","λ₁ = 2L = 1.6 m, so f₁ = v/λ₁ = 120/1.6 = 75 Hz."),
  T("What is the frequency of the third harmonic?","225","Hz","f₃ = 3f₁ = 225 Hz."),
  X("Explain what happens to the wave speed if the string's tension is increased.","The wave speed increases (v = √(T/μ)), so every harmonic frequency goes up and the note sounds higher.")])],
'ap2-u15': [
 ("Ultraviolet light of wavelength 200 nm shines on a metal with work function 4.5 eV (hc = 1240 eV·nm).",[
  T("What is the energy of each photon in eV?","6.2","eV","E = hc/λ = 1240/200 = 6.2 eV."),
  T("What is the maximum kinetic energy of the ejected electrons?","1.7","eV","K_max = E − φ = 6.2 − 4.5 = 1.7 eV."),
  X("If the light is made twice as bright but the wavelength is unchanged, what happens? Explain.","Twice as many electrons are ejected each second, but K_max stays 1.7 eV, because each electron still absorbs one photon of the same energy.")]),
 ("A hydrogen atom has levels at −13.6 eV, −3.4 eV and −1.5 eV (hc = 1240 eV·nm).",[
  T("What energy photon is emitted when the electron drops from −3.4 eV to −13.6 eV?","10.2","eV","ΔE = −3.4 − (−13.6) = 10.2 eV."),
  T("What is the wavelength of that photon?",N(1240/10.2),"nm",f"λ = hc/E = 1240/10.2 ≈ {N(1240/10.2)} nm (ultraviolet)."),
  X("Explain why hydrogen gives a line spectrum rather than a continuous one.","Electrons can only have certain energies, so only photons equal to the differences between levels are emitted. Each difference gives one sharp line.")])],
'ce-u9': [
 ("A +5.0 nC point charge sits at the origin (k = 8.99 × 10⁹).",[
  T("What is the potential 0.30 m away?",N(8.99e9*5e-9/0.3),"V",f"V = kq/r = 8.99×10⁹ × 5.0×10⁻⁹ / 0.30 ≈ {N(8.99e9*5e-9/0.3)} V."),
  T("How much work moves a +2.0 nC charge from far away to 0.30 m?",N(2e-9*8.99e9*5e-9/0.3),"J",f"W = qV = 2.0×10⁻⁹ × {N(8.99e9*5e-9/0.3)} ≈ {N(2e-9*8.99e9*5e-9/0.3)} J."),
  X("Describe the shape of the equipotential surfaces around the charge and how they relate to the field lines.","They are spheres centred on the charge. Field lines point radially outward, perpendicular to every equipotential.")]),
 ("Two parallel plates 0.020 m apart have a potential difference of 400 V.",[
  T("What is the field strength between them?","20000","V/m","E = ΔV/d = 400/0.020 = 2.0×10⁴ V/m."),
  T("How much kinetic energy does an electron gain crossing from the negative to the positive plate? (e = 1.6×10⁻¹⁹ C)",N(1.6e-19*400),"J",f"ΔK = eΔV = 1.6×10⁻¹⁹ × 400 = {N(1.6e-19*400)} J (400 eV)."),
  X("Which plate is at higher potential, and which way does the field point?","The positive plate is at higher potential. The field points from the positive plate to the negative plate, toward lower potential.")])],
'ce-u10': [
 ("A parallel-plate capacitor has plates of area 0.020 m² separated by 1.0 mm of air (ε₀ = 8.85 × 10⁻¹²).",[
  T("What is its capacitance?",N(8.85e-12*0.02/1e-3),"F",f"C = ε₀A/d = 8.85×10⁻¹² × 0.020 / 1.0×10⁻³ ≈ {N(8.85e-12*0.02/1e-3)} F."),
  T("It is connected to 50 V. What charge does it store?",N(8.85e-12*0.02/1e-3*50),"C",f"Q = CV = {N(8.85e-12*0.02/1e-3)} × 50 ≈ {N(8.85e-12*0.02/1e-3*50)} C."),
  X("A dielectric with κ = 3 is slid in while the battery stays connected. What happens to C, Q and V?","V stays 50 V (set by the battery). C triples, so Q = CV also triples.")]),
 ("A 2.0 µF and a 6.0 µF capacitor are connected in series to a 12 V battery.",[
  T("What is the equivalent capacitance?","1.5","µF","1/C = 1/2.0 + 1/6.0 = 4/6, so C = 1.5 µF."),
  T("What charge is on each capacitor?","18","µC","Series capacitors carry the same charge: Q = CV = 1.5 µF × 12 V = 18 µC."),
  X("Which capacitor has the larger voltage across it, and why?","The 2.0 µF one (9 V versus 3 V). With equal charge, V = Q/C is larger for the smaller capacitance.")])],
'ce-u13': [
 ("A square loop of side 0.10 m with 50 turns lies flat in a field that rises steadily from 0 to 0.40 T in 0.20 s.",[
  T("What is the change in flux through one turn?","0.004","Wb","ΔΦ = ΔB × A = 0.40 × 0.10² = 4.0×10⁻³ Wb."),
  T("What emf is induced in the coil?","1","V","ε = NΔΦ/Δt = 50 × 4.0×10⁻³ / 0.20 = 1.0 V."),
  X("Use Lenz's law to explain the direction of the induced current.","The induced current flows so that its own magnetic field opposes the increase in flux, i.e. its field through the loop points opposite to the external field.")]),
 ("An RL circuit has a 12 V battery, a 6.0 Ω resistor and a 3.0 H inductor. The switch is closed at t = 0.",[
  T("What is the final steady current?","2","A","At steady state the inductor has no emf: I = V/R = 12/6.0 = 2.0 A."),
  T("What is the time constant?","0.5","s","τ = L/R = 3.0/6.0 = 0.50 s."),
  X("Explain why the current does not jump to its final value instantly.","The inductor produces a back emf (ε = −L dI/dt) that opposes the change in current, so the current rises gradually, reaching about 63% of its final value after one time constant.")])],
'ib-a5': [
 ("A spaceship flies past Earth at 0.80c. Its proper length is 100 m.",[
  T("What is the Lorentz factor γ?",N(1/sqrt(1-0.64)),"","γ = 1/√(1 − 0.80²) = 1/0.60 ≈ 1.67."),
  T("How long is the ship measured from Earth?","60","m","L = L₀/γ = 100 × 0.60 = 60 m."),
  X("A clock on the ship ticks 1 s. Who measures proper time, and how long does Earth measure the tick to be?","The ship's crew measures proper time, because the tick happens at one place in their frame. Earth measures γ × 1 s ≈ 1.67 s.")]),
 ("A muon is made 10 km above the ground and travels down at 0.995c. Its lifetime at rest is 2.2 µs (c = 3.0 × 10⁸ m/s).",[
  T("Without relativity, how far would it travel in 2.2 µs?",N(0.995*3e8*2.2e-6),"m",f"d = vt = 0.995 × 3.0×10⁸ × 2.2×10⁻⁶ ≈ {N(0.995*3e8*2.2e-6)} m."),
  T("What is its lifetime in Earth's frame?",N(2.2/sqrt(1-0.995**2)),"µs",f"γ = 1/√(1 − 0.995²) ≈ 10.0, so Δt = γΔt₀ ≈ {N(2.2/sqrt(1-0.995**2))} µs."),
  X("Explain how many muons reach the ground, even though 10 km is much further than your first answer.","In Earth's frame their lifetime is dilated about 10 times, so they travel about 6.6 km per lifetime; a good fraction survive the 10 km. In the muon's frame, the 10 km distance is contracted instead.")])],
'ib-b1': [
 ("0.20 kg of water at 20 °C is heated by a 500 W heater (c = 4200 J/kg·K, L_v = 2.26 × 10⁶ J/kg). Assume no losses.",[
  T("How much energy brings it to 100 °C?","67200","J","Q = mcΔT = 0.20 × 4200 × 80 = 67 200 J."),
  T("How long does this take?",N(67200/500),"s",f"t = Q/P = 67 200 / 500 ≈ {N(67200/500)} s."),
  X("Explain why the temperature stays at 100 °C while the water boils, even though the heater is still on.","The energy goes into breaking the bonds between molecules (latent heat of vaporisation) rather than increasing their average kinetic energy, so temperature stays constant.")]),
 ("A star-like object radiates as a black body with surface area 2.0 m² at 1000 K (σ = 5.67 × 10⁻⁸ W/m²K⁴).",[
  T("What power does it radiate?",N(5.67e-8*2*1000**4),"W",f"P = σAT⁴ = 5.67×10⁻⁸ × 2.0 × 1000⁴ ≈ {N(5.67e-8*2*1000**4)} W."),
  T("What power would it radiate at 2000 K?",N(5.67e-8*2*2000**4),"W",f"P ∝ T⁴: 16 × {N(5.67e-8*2*1000**4)} ≈ {N(5.67e-8*2*2000**4)} W."),
  X("Name the three ways thermal energy can leave a hot cup of coffee and say which one does not need a medium.","Conduction (through the cup), convection (air and steam rising) and radiation (infrared). Radiation needs no medium.")])],
'ib-b2': [
 ("Solar radiation of 1360 W/m² reaches a planet with albedo 0.30. Its average absorbed intensity is a quarter of this over the whole surface (σ = 5.67 × 10⁻⁸).",[
  T("What average intensity is absorbed?","238","W/m²","Absorbed = (1 − 0.30) × 1360 / 4 = 238 W/m²."),
  T("Treating the planet as a black body, what is its equilibrium temperature?",N((238/5.67e-8)**0.25),"K",f"σT⁴ = 238, so T = (238/5.67×10⁻⁸)^¼ ≈ {N((238/5.67e-8)**0.25)} K."),
  X("Earth's real average temperature is about 288 K. Explain the difference.","The greenhouse effect: gases such as CO₂ and water vapour absorb outgoing infrared and re-emit some back down, so the surface is warmer than the simple black-body estimate.")]),
 ("The Sun's surface is about 5800 K (Wien's constant b = 2.9 × 10⁻³ m·K).",[
  T("At what wavelength is its emission peak?",N(2.9e-3/5800),"m",f"λ_max = b/T = 2.9×10⁻³/5800 = {N(2.9e-3/5800)} m (500 nm, visible)."),
  T("Earth's surface is about 288 K. What is its peak wavelength?",N(2.9e-3/288),"m",f"λ_max = 2.9×10⁻³/288 ≈ {N(2.9e-3/288)} m (about 10 µm, infrared)."),
  X("Use the two answers to explain why greenhouse gases let sunlight in but trap Earth's outgoing radiation.","Sunlight peaks in the visible, which these gases barely absorb. Earth emits mostly in the infrared, which CO₂ and water vapour absorb strongly.")])],
'ib-b3': [
 ("A 0.025 m³ tank holds helium at 2.0 × 10⁵ Pa and 300 K (R = 8.31 J/mol·K, k_B = 1.38 × 10⁻²³ J/K).",[
  T("How many moles of helium are in the tank?",N(2e5*0.025/(8.31*300)),"mol",f"n = PV/RT = 2.0×10⁵ × 0.025 / (8.31 × 300) ≈ {N(2e5*0.025/(8.31*300))} mol."),
  T("What is the average kinetic energy of one helium atom?",N(1.5*1.38e-23*300),"J",f"E_k = (3/2)k_BT = 1.5 × 1.38×10⁻²³ × 300 ≈ {N(1.5*1.38e-23*300)} J."),
  X("If half the gas leaks out at the same temperature, what happens to the pressure? Explain using kinetic theory.","The pressure halves. With half as many molecules at the same speed, there are half as many collisions with the walls per second.")]),
 ("A gas is compressed at constant temperature from 3.0 L at 100 kPa to 1.2 L.",[
  T("What is the new pressure?","250","kPa","P₁V₁ = P₂V₂: P₂ = 100 × 3.0 / 1.2 = 250 kPa."),
  T("The gas is then heated at that volume from 300 K to 360 K. What is the pressure now?","300","kPa","At constant V, P ∝ T: 250 × 360/300 = 300 kPa."),
  X("State two assumptions of the ideal gas model.","Any two: molecules are points with negligible volume; there are no forces between molecules except in collisions; collisions are elastic; molecules move randomly.")])],
'ib-c3': [
 ("Light of wavelength 589 nm passes through a diffraction grating with 500 lines per mm.",[
  T("What is the line spacing d?","0.000002","m","d = 1/500 mm = 2.0×10⁻⁶ m."),
  T("At what angle is the first-order maximum?",N(degrees(asin(589e-9/2e-6))),"°",f"d sin θ = λ: sin θ = 589×10⁻⁹ / 2.0×10⁻⁶ = 0.2945, θ ≈ {N(degrees(asin(589e-9/2e-6)))}°."),
  X("Explain why a grating gives sharper, brighter maxima than a double slit.","Many slits contribute, so light only adds strongly in very precise directions; everywhere else the many waves cancel, making the bright lines narrow and bright.")]),
 ("A water wave travels at 0.30 m/s in deep water and 0.20 m/s in shallow water. It meets the boundary at 40° to the normal.",[
  T("What is the refractive index for deep to shallow (v₁/v₂)?","1.5","","n = v₁/v₂ = 0.30/0.20 = 1.5."),
  T("What is the angle of refraction in the shallow water?",N(degrees(asin(sin(radians(40))/1.5))),"°",f"sin θ₂ = sin 40° / 1.5 ≈ 0.429, θ₂ ≈ {N(degrees(asin(sin(radians(40))/1.5)))}°."),
  X("What happens to the frequency and wavelength as the wave enters shallow water?","The frequency stays the same (set by the source). The wavelength shortens, because the speed drops and λ = v/f.")])],
'ib-c4': [
 ("A pipe 0.85 m long is closed at one end. Sound travels at 340 m/s.",[
  T("What is the fundamental frequency?","100","Hz","Closed pipe: λ₁ = 4L = 3.4 m, so f₁ = 340/3.4 = 100 Hz."),
  T("What is the next harmonic it can produce?","300","Hz","Only odd harmonics: the next is 3f₁ = 300 Hz."),
  X("Draw in words the standing wave for the fundamental: where are the node and antinode?","There is a displacement node at the closed end (air can't move) and an antinode at the open end. A quarter of a wavelength fits in the pipe.")]),
 ("A wine glass has a natural frequency of 880 Hz.",[
  T("What is the period of its natural vibration?",N(1/880),"s",f"T = 1/f = 1/880 ≈ {N(1/880)} s."),
  T("A singer's note at 880 Hz has what wavelength in air (340 m/s)?",N(340/880),"m",f"λ = v/f = 340/880 ≈ {N(340/880)} m."),
  X("Explain how a singer can shatter the glass at this frequency.","Driving the glass at its natural frequency causes resonance: energy is added in step with each vibration, so the amplitude grows until the glass breaks, if damping is small.")])],
'ib-c5': [
 ("An ambulance siren emits 700 Hz and approaches you at 30 m/s. Sound travels at 340 m/s.",[
  T("What frequency do you hear as it approaches?",N(700*340/(340-30)),"Hz",f"f' = f × v/(v − v_s) = 700 × 340/310 ≈ {N(700*340/(340-30))} Hz."),
  T("What frequency do you hear once it has passed and is moving away?",N(700*340/(340+30)),"Hz",f"f' = 700 × 340/370 ≈ {N(700*340/(340+30))} Hz."),
  X("Explain why the pitch changes suddenly as it passes you.","Approaching, the waves are squeezed together (higher frequency); moving away, they are stretched out (lower frequency). The switch happens as the source passes.")]),
 ("A hydrogen line with rest wavelength 656.3 nm is seen at 662.9 nm in a galaxy's light (c = 3.0 × 10⁸ m/s).",[
  T("What is the change in wavelength?","6.6","nm","Δλ = 662.9 − 656.3 = 6.6 nm."),
  T("What is the galaxy's speed?",N(3e8*6.6/656.3),"m/s",f"v = c Δλ/λ = 3.0×10⁸ × 6.6/656.3 ≈ {N(3e8*6.6/656.3)} m/s."),
  X("Is the galaxy moving toward or away from us? What does this suggest about the universe when seen for most galaxies?","Away (redshift). Most galaxies are redshifted, with more distant ones receding faster, which is evidence that the universe is expanding.")])],
'ib-d1': [
 ("Mars has mass 6.4 × 10²³ kg and radius 3.4 × 10⁶ m (G = 6.67 × 10⁻¹¹ N·m²/kg²).",[
  T("What is the gravitational field strength at its surface?",N(6.67e-11*6.4e23/(3.4e6)**2),"N/kg",f"g = GM/r² = 6.67×10⁻¹¹ × 6.4×10²³ / (3.4×10⁶)² ≈ {N(6.67e-11*6.4e23/(3.4e6)**2)} N/kg."),
  T("What would a 70 kg astronaut weigh there?",N(70*6.67e-11*6.4e23/(3.4e6)**2),"N",f"W = mg ≈ 70 × {N(6.67e-11*6.4e23/(3.4e6)**2)} ≈ {N(70*6.67e-11*6.4e23/(3.4e6)**2)} N."),
  X("Explain why the astronaut's mass is the same on Mars as on Earth but the weight is not.","Mass is the amount of matter and doesn't depend on location. Weight is the gravitational force, mg, which depends on the local field strength.")]),
 ("A satellite orbits Earth at radius 4.2 × 10⁷ m (GM_Earth = 4.0 × 10¹⁴ N·m²/kg).",[
  T("What is its orbital speed?",N(sqrt(4e14/4.2e7)),"m/s",f"v = √(GM/r) = √(4.0×10¹⁴ / 4.2×10⁷) ≈ {N(sqrt(4e14/4.2e7))} m/s."),
  T("What is its orbital period in hours?",N(2*pi*4.2e7/sqrt(4e14/4.2e7)/3600),"h",f"T = 2πr/v ≈ 2π × 4.2×10⁷ / {N(sqrt(4e14/4.2e7))} ≈ {N(2*pi*4.2e7/sqrt(4e14/4.2e7)/3600)} h."),
  X("Why are satellites at this radius useful for TV broadcasting?","Their period is about 24 h, so in an equatorial orbit they stay above the same point on Earth (geostationary). Dishes can point at a fixed spot.")])],
'ib-d3': [
 ("An electron is accelerated from rest through 2000 V (e = 1.6 × 10⁻¹⁹ C, m = 9.1 × 10⁻³¹ kg).",[
  T("What kinetic energy does it gain?",N(1.6e-19*2000),"J",f"E_k = eV = 1.6×10⁻¹⁹ × 2000 = {N(1.6e-19*2000)} J."),
  T("What is its final speed?",N(sqrt(2*1.6e-19*2000/9.1e-31)),"m/s",f"v = √(2E_k/m) = √(2 × 3.2×10⁻¹⁶ / 9.1×10⁻³¹) ≈ {N(sqrt(2*1.6e-19*2000/9.1e-31))} m/s."),
  X("It then enters a uniform magnetic field at right angles. Describe its path and explain why.","A circle. The magnetic force is always perpendicular to the velocity, providing a constant centripetal force that turns the electron without changing its speed.")]),
 ("Two long parallel wires 0.10 m apart each carry 20 A in opposite directions (μ₀ = 4π × 10⁻⁷).",[
  T("What field does one wire produce at the other?",N(4*pi*1e-7*20/(2*pi*0.1)),"T",f"B = μ₀I/(2πr) = 4π×10⁻⁷ × 20 / (2π × 0.10) = {N(4*pi*1e-7*20/(2*pi*0.1))} T."),
  T("What force acts on each metre of the other wire?",N(4e-5*20),"N",f"F/L = BI = 4.0×10⁻⁵ × 20 = {N(4e-5*20)} N per metre."),
  X("Do the wires attract or repel? Explain.","They repel, because the currents are in opposite directions; parallel currents attract and antiparallel currents repel.")])],
'ib-e1': [
 ("An electron in a hydrogen atom drops from the n = 3 level (−1.51 eV) to n = 2 (−3.40 eV). hc = 1240 eV·nm.",[
  T("What energy photon is emitted?","1.89","eV","ΔE = −1.51 − (−3.40) = 1.89 eV."),
  T("What is its wavelength?",N(1240/1.89),"nm",f"λ = hc/E = 1240/1.89 ≈ {N(1240/1.89)} nm (red)."),
  X("Explain how astronomers use lines like this to find which elements are in a star.","Each element has its own set of energy levels, so it emits or absorbs a unique pattern of wavelengths. Matching the lines in starlight to lab spectra identifies the elements.")]),
 ("In a Rutherford-type experiment, alpha particles are fired at thin gold foil.",[
  T("An alpha particle has charge +2e. What is its charge in coulombs? (e = 1.6 × 10⁻¹⁹ C)","3.2e-19","C","q = 2 × 1.6×10⁻¹⁹ = 3.2×10⁻¹⁹ C."),
  T("A gold nucleus has 79 protons. What is the force on the alpha particle 1.0 × 10⁻¹³ m from it? (k = 8.99 × 10⁹)",N(8.99e9*3.2e-19*79*1.6e-19/1e-26),"N",f"F = kq₁q₂/r² = 8.99×10⁹ × 3.2×10⁻¹⁹ × 79 × 1.6×10⁻¹⁹ / (1.0×10⁻¹³)² ≈ {N(8.99e9*3.2e-19*79*1.6e-19/1e-26)} N."),
  X("Explain what the very few large-angle deflections showed about the atom.","A tiny, very dense, positively charged nucleus holds almost all the atom's mass. Only alpha particles passing very close to it feel a strong enough repulsion to bounce back.")])],
'ib-e2': [
 ("Light of frequency 1.2 × 10¹⁵ Hz falls on a metal with work function 3.0 eV (h = 4.14 × 10⁻¹⁵ eV·s).",[
  T("What is the photon energy in eV?",N(4.14e-15*1.2e15),"eV",f"E = hf = 4.14×10⁻¹⁵ × 1.2×10¹⁵ ≈ {N(4.14e-15*1.2e15)} eV."),
  T("What is the maximum kinetic energy of the photoelectrons?",N(4.14e-15*1.2e15-3),"eV",f"E_k,max = hf − Φ ≈ {N(4.14e-15*1.2e15)} − 3.0 ≈ {N(4.14e-15*1.2e15-3)} eV."),
  X("What is the threshold frequency, and what happens below it?",f"f₀ = Φ/h = 3.0/4.14×10⁻¹⁵ ≈ 7.2×10¹⁴ Hz. Below it no electrons are emitted at all, however intense the light.")]),
 ("An electron (m = 9.1 × 10⁻³¹ kg) moves at 2.0 × 10⁶ m/s (h = 6.63 × 10⁻³⁴ J·s).",[
  T("What is its momentum?",N(9.1e-31*2e6),"kg·m/s",f"p = mv = 9.1×10⁻³¹ × 2.0×10⁶ = {N(9.1e-31*2e6)} kg·m/s."),
  T("What is its de Broglie wavelength?",N(6.63e-34/(9.1e-31*2e6)),"m",f"λ = h/p = 6.63×10⁻³⁴ / 1.82×10⁻²⁴ ≈ {N(6.63e-34/(9.1e-31*2e6))} m."),
  X("Explain why electrons of this wavelength diffract through a crystal but a thrown ball does not diffract through a doorway.","The electron's wavelength is similar to the spacing of atoms in a crystal, so diffraction is noticeable. A ball's wavelength is far smaller than any doorway, so diffraction is undetectable.")])],
'ib-e3': [
 ("A sample of iodine-131 (half-life 8.0 days) has an activity of 6400 Bq.",[
  T("What is its activity after 24 days?","800","Bq","24 days = 3 half-lives: 6400 × (½)³ = 800 Bq."),
  T("How many days until the activity falls to 100 Bq?","48","days","6400 → 100 is a factor of 64 = 2⁶, so 6 half-lives = 48 days."),
  X("Explain why we can predict the activity of the sample but not when one particular nucleus will decay.","Decay is random for each nucleus, but with huge numbers of nuclei the fraction decaying per unit time is very predictable.")]),
 ("A helium-4 nucleus has a mass defect of 0.0304 u (1 u = 931.5 MeV/c²).",[
  T("What is its total binding energy in MeV?",N(0.0304*931.5),"MeV",f"E = Δm c² = 0.0304 × 931.5 ≈ {N(0.0304*931.5)} MeV."),
  T("What is its binding energy per nucleon?",N(0.0304*931.5/4),"MeV",f"{N(0.0304*931.5)} / 4 ≈ {N(0.0304*931.5/4)} MeV per nucleon."),
  X("What does a high binding energy per nucleon tell you about a nucleus?","It is very stable: a lot of energy would be needed to pull it apart, per nucleon.")])],
'ib-e4': [
 ("A power station uses fission of U-235, releasing 200 MeV per fission (1 MeV = 1.6 × 10⁻¹³ J).",[
  T("How much energy in joules does one fission release?",N(200*1.6e-13),"J",f"E = 200 × 1.6×10⁻¹³ = {N(200*1.6e-13)} J."),
  T("How many fissions per second give 1.0 × 10⁹ W?",N(1e9/(200*1.6e-13)),"per s",f"N = P/E = 1.0×10⁹ / 3.2×10⁻¹¹ ≈ {N(1e9/(200*1.6e-13))} per second."),
  X("Explain what would happen if the control rods were fully withdrawn.","Too few neutrons would be absorbed, so each fission would cause more than one new fission on average. The reaction rate and power would rise out of control.")]),
 ("A reactor moderator slows neutrons from 2.0 MeV to about 0.025 eV.",[
  T("By what factor is the neutron's kinetic energy reduced?","8e7","","2.0×10⁶ eV / 0.025 eV = 8.0×10⁷."),
  T("If each collision with a hydrogen nucleus halves the neutron's energy, how many collisions bring it from 2.0 MeV to 0.025 eV or below?","27","collisions","Halvings needed: 2ⁿ ≥ 8.0×10⁷, so n ≥ log₂(8.0×10⁷) ≈ 26.3, giving 27 collisions."),
  X("Explain why slow neutrons are needed in a U-235 reactor.","U-235 is much more likely to absorb slow (thermal) neutrons and then undergo fission, so slowing them keeps the chain reaction going.")])],
'ib-e5': [
 ("A star has a surface temperature of 10 000 K and a radius of 2.0 × 10⁹ m (σ = 5.67 × 10⁻⁸).",[
  T("What is its surface area?",N(4*pi*(2e9)**2),"m²",f"A = 4πr² = 4π × (2.0×10⁹)² ≈ {N(4*pi*(2e9)**2)} m²."),
  T("What is its luminosity?",N(5.67e-8*4*pi*(2e9)**2*1e16),"W",f"L = σAT⁴ = 5.67×10⁻⁸ × {N(4*pi*(2e9)**2)} × (10⁴)⁴ ≈ {N(5.67e-8*4*pi*(2e9)**2*1e16)} W."),
  X("Where would this star appear on the HR diagram compared with the Sun? Explain.","Further left (hotter) and higher up (more luminous) on the main sequence, because it is both hotter and larger than the Sun.")]),
 ("A star of luminosity 3.8 × 10²⁸ W is observed with apparent brightness 2.0 × 10⁻⁹ W/m².",[
  T("How far away is it?",N(sqrt(3.8e28/(4*pi*2e-9))),"m",f"d = √(L/(4πb)) = √(3.8×10²⁸ / (4π × 2.0×10⁻⁹)) ≈ {N(sqrt(3.8e28/(4*pi*2e-9)))} m."),
  T("If it were twice as far, what would its apparent brightness be?","5e-10","W/m²","b ∝ 1/d²: 2.0×10⁻⁹ / 4 = 5.0×10⁻¹⁰ W/m²."),
  X("Explain what keeps a main-sequence star stable in size.","Hydrostatic equilibrium: inward gravity is balanced by outward pressure from the hot gas and radiation produced by fusion in the core.")])],
}

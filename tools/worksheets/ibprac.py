from wslib import N
from math import *
g=9.8;k=8.99e9
IB={}
import random
_R=random.Random(777)
def T(id,mcqs,stem,parts):
    M=[]
    for i,(t,o,c,ex) in enumerate(mcqs):
        r=o[c];o=o[:];_R.shuffle(o);M.append({"id":f"p{i+1}","t":t,"o":o,"c":o.index(r),"ex":ex})
    IB[id]={"mcq":M,
            "sq":{"id":"s1","t":stem,"parts":[({"id":"abcd"[j],"t":p[1],"kind":"num","a":N(p[2]),"u":p[3],"ex":p[4]} if p[0]=='n' else {"id":"abcd"[j],"t":p[1],"kind":"text","a":"","u":"","ex":p[2]}) for j,p in enumerate(parts)]}}
n=lambda t,v,u,ex:('n',t,v,u,ex); x=lambda t,ex:('x',t,ex)
h=20;v0=15
T('kinematics',[
 ("A ball is projected horizontally from a cliff. Air resistance is negligible. Which quantity stays constant during the flight?",["The horizontal component of velocity","The vertical component of velocity","The speed","The kinetic energy"],0,"No horizontal force acts, so the horizontal velocity is constant; the vertical velocity grows."),
 ("An object accelerates uniformly from rest. Which graph is a straight line through the origin?",["Displacement against time squared","Displacement against time","Velocity against time squared","Acceleration against time"],0,"s = ½at², so s ∝ t²."),
 ("A car's velocity changes from 20 m/s east to 20 m/s west in 4.0 s. What is its average acceleration?",["10 m/s² west","0","5 m/s² west","10 m/s² east"],0,"Δv = −20 − 20 = −40 m/s (east positive); a = −40/4 = −10 m/s², i.e. 10 m/s² west.")],
 f"A stone is thrown horizontally at {v0} m/s from the top of a cliff {h} m high. Air resistance is negligible.",[
 n("Determine the time the stone takes to reach the sea below.",sqrt(2*h/g),"s",f"Vertically it starts from rest: h = ½gt², t = √(2×{h}/9.8) = {N(sqrt(2*h/g))} s."),
 n("Calculate the horizontal distance from the cliff to where it lands.",v0*sqrt(2*h/g),"m",f"x = vₓt = {v0} × {N(sqrt(2*h/g))} = {N(v0*sqrt(2*h/g))} m."),
 n("Determine the speed of the stone as it reaches the sea.",sqrt(v0**2+2*g*h),"m/s",f"v_y = √(2gh) = {N(sqrt(2*g*h))} m/s; v = √({v0}² + {N(sqrt(2*g*h))}²) = {N(sqrt(v0**2+2*g*h))} m/s."),
 x("Outline how air resistance would change the horizontal distance.","Air resistance opposes the motion, reducing the horizontal velocity during the flight (and slightly lengthening the fall time), so the overall horizontal distance would be smaller.")])
T('forces',[
 ("A block rests on a rough slope that makes angle θ with the horizontal. What is the frictional force on the block?",["mg sin θ up the slope","mg cos θ up the slope","mg sin θ down the slope","zero"],0,"Static friction balances the component of weight down the slope."),
 ("Which quantity is equal to the rate of change of momentum?",["Net force","Impulse","Kinetic energy","Power"],0,"F_net = Δp/Δt (Newton's second law in its general form)."),
 ("A 2.0 kg trolley moving at 3.0 m/s collides with and sticks to a stationary 1.0 kg trolley. What is the loss of kinetic energy?",["3.0 J","6.0 J","9.0 J","0 J"],0,"v = 6.0/3.0 = 2.0 m/s. K before 9.0 J, after ½×3.0×2.0² = 6.0 J, loss 3.0 J.")],
 "A 1200 kg car travelling at 25 m/s collides with a wall and comes to rest in 0.15 s.",[
 n("Calculate the magnitude of the impulse on the car.",1200*25,"N s",f"J = Δp = mΔv = 1200 × 25 = {N(30000)} N s."),
 n("Determine the average force exerted on the car.",30000/0.15,"N",f"F = J/Δt = 30000/0.15 = {N(30000/0.15)} N."),
 n("The 70 kg driver is stopped by an airbag in 0.35 s. Calculate the average force on the driver.",70*25/0.35,"N",f"F = mΔv/Δt = 70 × 25/0.35 = {N(70*25/0.35)} N."),
 x("Explain, with reference to momentum, why a crumple zone reduces the force on the car's occupants.","The change in momentum of the occupants is fixed by their mass and speed. The crumple zone increases the time over which that change happens, so F = Δp/Δt is smaller.")])
T('ap-u3',[
 ("A motor lifts a 50 kg load at a constant speed of 0.40 m/s. What is the useful power output?",["196 W","20 W","125 W","490 W"],0,"P = Fv = mgv = 50 × 9.8 × 0.40 = 196 W."),
 ("An object falls from rest through height h with no air resistance. Its speed is proportional to…",["√h","h","h²","1/h"],0,"mgh = ½mv² gives v = √(2gh)."),
 ("A machine has an efficiency of 40%. It is supplied with 500 J. How much energy is wasted?",["300 J","200 J","40 J","460 J"],0,"Useful = 0.40 × 500 = 200 J, wasted = 300 J.")],
 "A 65 kg cyclist rides up a straight hill at a constant 5.0 m/s. The hill rises 1.0 m for every 20 m along the road. Resistive forces total 30 N.",[
 n("Calculate the component of the cyclist's weight acting down the slope.",65*g/20,"N",f"sin θ = 1/20: mg sin θ = 65 × 9.8/20 = {N(65*g/20)} N."),
 n("Determine the driving force needed for constant speed.",65*g/20+30,"N",f"Forces balance: F = {N(65*g/20)} + 30 = {N(65*g/20+30)} N."),
 n("Determine the useful power the cyclist develops.",(65*g/20+30)*5,"W",f"P = Fv = {N(65*g/20+30)} × 5.0 = {N((65*g/20+30)*5)} W."),
 x("The cyclist's body is about 25% efficient. Outline what happens to the rest of the energy released by the body.","About 75% of the chemical energy released becomes thermal energy in the body (and is transferred to the surroundings by sweating, breathing, radiation), not mechanical work.")])
I=0.5*4*0.3**2
T('ap-u5',[
 ("A uniform rod is pivoted at its centre. Which change increases the rod's angular acceleration for the same torque?",["Making the rod shorter with the same mass","Making the rod longer with the same mass","Adding masses to its ends","Increasing the rod's mass"],0,"α = τ/I; a shorter rod has a smaller moment of inertia."),
 ("A wheel's angular velocity increases uniformly from 0 to 12 rad/s in 4.0 s. How many radians does it turn?",["24 rad","48 rad","12 rad","3.0 rad"],0,"θ = ½(ω₀ + ω)t = ½ × 12 × 4.0 = 24 rad."),
 ("A skater pulls in her arms while spinning. Which is correct?",["Her angular momentum is constant and her angular velocity increases","Her angular velocity is constant","Her angular momentum increases","Her moment of inertia increases"],0,"No external torque: L = Iω constant. I decreases, so ω increases.")],
 "A solid cylinder (I = ½MR²) of mass 4.0 kg and radius 0.30 m is free to rotate about its axis. A constant tangential force of 6.0 N is applied to its rim, starting from rest.",[
 n("Calculate the moment of inertia of the cylinder.",I,"kg m²",f"I = ½MR² = ½ × 4.0 × 0.30² = {N(I)} kg m²."),
 n("Determine its angular acceleration.",6*0.3/I,"rad s⁻²",f"τ = FR = 1.8 N m; α = τ/I = 1.8/{N(I)} = {N(6*0.3/I)} rad s⁻²."),
 n("Calculate its rotational kinetic energy after 2.0 s.",0.5*I*(6*0.3/I*2)**2,"J",f"ω = αt = {N(6*0.3/I*2)} rad/s; E = ½Iω² = {N(0.5*I*(6*0.3/I*2)**2)} J."),
 x("Show that the answer to (c) equals the work done by the force.",f"The rim moves an arc length s = Rθ with θ = ½αt² = {N(0.5*6*0.3/I*4)} rad, so s = {N(0.3*0.5*6*0.3/I*4)} m; W = Fs = 6.0 × {N(0.3*0.5*6*0.3/I*4)} = {N(6*0.3*0.5*6*0.3/I*4)} J, matching the kinetic energy.")])
gm=1/sqrt(1-0.6**2)
T('ib-a5',[
 ("Which quantity is the same for all inertial observers?",["The speed of light in a vacuum","The length of a moving rod","The time between two events","The velocity of a moving object"],0,"This is a postulate of special relativity."),
 ("A spacecraft moves at 0.60c relative to Earth. What is the Lorentz factor?",["1.25","1.67","0.80","1.60"],0,"γ = 1/√(1 − 0.36) = 1/0.80 = 1.25."),
 ("In Galilean relativity, a ball thrown forward at 10 m/s from a train moving at 30 m/s has a ground speed of…",["40 m/s","30 m/s","20 m/s","10 m/s"],0,"Galilean transformation: u' = u + v.")],
 "A muon travels at 0.60c relative to a laboratory. In its own rest frame it decays 2.2 µs after it is created.",[
 n("Calculate the Lorentz factor γ.",gm,"",f"γ = 1/√(1 − 0.60²) = {N(gm)}."),
 n("Determine the muon's lifetime measured in the laboratory.",2.2*gm,"µs",f"Δt = γΔt₀ = {N(gm)} × 2.2 = {N(2.2*gm)} µs."),
 n("Calculate the distance it travels in the laboratory frame before decaying.",0.6*3e8*2.2e-6*gm,"m",f"d = vΔt = 0.60 × 3.0×10⁸ × {N(2.2*gm)}×10⁻⁶ = {N(0.6*3e8*2.2e-6*gm)} m."),
 x("Explain how an observer moving with the muon accounts for the same result.","In the muon's frame its lifetime is 2.2 µs, but the laboratory distance is length-contracted by γ, so the shorter distance passes it in its proper lifetime.")])
m=0.25;c=4200
T('ib-b1',[
 ("Two objects are in thermal equilibrium. They must have the same…",["temperature","internal energy","specific heat capacity","mass"],0,"Thermal equilibrium means no net energy flows: equal temperature."),
 ("Energy is supplied at a constant rate to a solid. Its temperature stays constant while it melts because…",["the energy increases the potential energy of the particles","the energy is lost to the surroundings","the kinetic energy of the particles increases","the specific heat capacity becomes zero"],0,"During a phase change the energy breaks bonds (potential energy) and the mean kinetic energy, so temperature, is unchanged."),
 ("The surface temperature of a black body doubles. Its emitted power becomes…",["16 times larger","4 times larger","2 times larger","8 times larger"],0,"P = σAT⁴ ∝ T⁴.")],
 f"An electric kettle heats {m} kg of water from 20 °C to 100 °C in 60 s. Specific heat capacity of water = 4200 J kg⁻¹ K⁻¹; specific latent heat of vaporization = 2.3 × 10⁶ J kg⁻¹.",[
 n("Calculate the energy needed to heat the water to 100 °C.",m*c*80,"J",f"Q = mcΔT = {m} × 4200 × 80 = {N(m*c*80)} J."),
 n("Determine the power of the kettle, assuming no losses.",m*c*80/60,"W",f"P = Q/t = {N(m*c*80)}/60 = {N(m*c*80/60)} W."),
 n("The kettle is left on. Determine the mass of water boiled away in a further 120 s.",m*c*80/60*120/2.3e6,"kg",f"Q = Pt = {N(m*c*80/60*120)} J; m = Q/L = {N(m*c*80/60*120/2.3e6)} kg."),
 x("Explain, in molecular terms, why boiling requires so much more energy per kilogram than heating by 1 K.","Boiling separates molecules completely, so all the intermolecular bonds must be overcome (a large increase in potential energy), whereas a 1 K rise only slightly increases their mean kinetic energy.")])
T('ib-b2',[
 ("The albedo of a surface is the ratio of…",["reflected to incident radiation power","absorbed to incident radiation power","emitted to absorbed power","infrared to visible power"],0,"Albedo = scattered (reflected) power / incident power."),
 ("Which property of a greenhouse gas molecule allows it to absorb infrared radiation?",["Its natural frequency of vibration matches infrared frequencies","It has a very high density","It reflects visible light","It is a black body"],0,"Infrared photons excite molecular vibrations at resonant frequencies."),
 ("The emissivity of a perfect black body is…",["1","0","0.5","greater than 1"],0,"A black body emits the maximum possible power: e = 1.")],
 "A planet receives an average solar intensity of 340 W m⁻² at its surface (averaged over the whole sphere). Its albedo is 0.30. The surface emissivity is 0.62. σ = 5.67 × 10⁻⁸ W m⁻² K⁻⁴.",[
 n("Calculate the average intensity absorbed by the surface.",340*0.7,"W m⁻²",f"I = (1 − 0.30) × 340 = {N(238)} W m⁻²."),
 n("Determine the equilibrium surface temperature.",(238/(0.62*5.67e-8))**0.25,"K",f"eσT⁴ = 238, T = (238/(0.62 × 5.67×10⁻⁸))^¼ = {N((238/(0.62*5.67e-8))**0.25)} K."),
 x("Explain why the emissivity is less than 1 in this model.","Some of the infrared emitted by the surface is absorbed by greenhouse gases and re-radiated back, so less escapes to space than a black body at that temperature would emit. The 'effective' emissivity of the surface-atmosphere system is therefore less than 1."),
 x("Suggest one way melting polar ice could change the planet's temperature.","Ice has a high albedo. Melting it exposes darker land or water, lowering the albedo, so more radiation is absorbed and the temperature rises further (positive feedback).")])
T('ib-b3',[
 ("At constant temperature, the volume of an ideal gas is halved. The pressure…",["doubles","halves","stays the same","quadruples"],0,"Boyle's law: pV = constant."),
 ("The average kinetic energy of the molecules of an ideal gas is proportional to…",["its absolute temperature","its volume","its pressure only","the square of its temperature"],0,"E = (3/2)k_BT."),
 ("Which is an assumption of the kinetic model of an ideal gas?",["Collisions between molecules are elastic","Molecules attract each other strongly","Molecules have a large volume","Molecules are at rest"],0,"The model assumes elastic collisions, negligible molecular volume and no intermolecular forces except in collisions.")],
 "A sealed 0.020 m³ cylinder contains helium at 1.5 × 10⁵ Pa and 290 K. R = 8.31 J mol⁻¹ K⁻¹; k_B = 1.38 × 10⁻²³ J K⁻¹; N_A = 6.02 × 10²³ mol⁻¹.",[
 n("Calculate the number of moles of gas.",1.5e5*0.02/(8.31*290),"mol",f"n = pV/RT = 1.5×10⁵ × 0.020/(8.31 × 290) = {N(1.5e5*0.02/(8.31*290))} mol."),
 n("Determine the number of helium atoms.",1.5e5*0.02/(8.31*290)*6.02e23,"",f"N = nN_A = {N(1.5e5*0.02/(8.31*290)*6.02e23)}."),
 n("The gas is heated to 360 K at constant volume. Calculate the new pressure.",1.5e5*360/290,"Pa",f"p ∝ T: p = 1.5×10⁵ × 360/290 = {N(1.5e5*360/290)} Pa."),
 x("Explain, using the kinetic model, why the pressure increases.","At higher temperature the atoms have greater mean speed, so they hit the walls more often and with greater change of momentum per collision; the force per unit area on the walls increases.")])
T('ap2-u9',[
 ("In an adiabatic expansion of an ideal gas…",["no thermal energy is transferred and the temperature falls","the temperature is constant","the pressure is constant","thermal energy is absorbed"],0,"Q = 0, the gas does work so ΔU < 0 and T falls."),
 ("A heat engine absorbs 1000 J and rejects 700 J per cycle. Its efficiency is…",["30%","70%","43%","100%"],0,"η = W/Q_in = 300/1000."),
 ("According to the second law of thermodynamics, the entropy of an isolated system…",["never decreases","always decreases","is always zero","is constant only for irreversible processes"],0,"ΔS ≥ 0 for an isolated system.")],
 "An engine works between a hot reservoir at 600 K and a cold reservoir at 300 K. Each cycle it absorbs 2000 J from the hot reservoir and does 600 J of work.",[
 n("Calculate the efficiency of the engine.",30,"%",f"η = W/Q_H = 600/2000 = 0.30 = 30%."),
 n("Calculate the maximum (Carnot) efficiency possible between these temperatures.",50,"%",f"η_C = 1 − T_C/T_H = 1 − 300/600 = 50%."),
 n("Determine the energy rejected to the cold reservoir each cycle.",1400,"J",f"Q_C = Q_H − W = 2000 − 600 = 1400 J."),
 x("Determine the total change in entropy of the two reservoirs per cycle and comment.",f"ΔS = −2000/600 + 1400/300 = −3.33 + 4.67 = +1.33 J K⁻¹. It is positive, as the second law requires for a real (irreversible) engine.")])
T('ap2-u11',[
 ("A cell of emf 6.0 V and internal resistance 1.0 Ω is connected to a 5.0 Ω resistor. What is the terminal potential difference?",["5.0 V","6.0 V","1.0 V","4.0 V"],0,"I = 6.0/6.0 = 1.0 A; V = ε − Ir = 6.0 − 1.0 = 5.0 V."),
 ("The resistivity of a wire depends on…",["the material and its temperature","the length of the wire","the cross-sectional area","the current through it"],0,"Resistance depends on length and area, but resistivity is a property of the material (and temperature)."),
 ("Three 6 Ω resistors are connected in parallel. The total resistance is…",["2 Ω","18 Ω","6 Ω","3 Ω"],0,"1/R = 3/6, R = 2 Ω.")],
 "A wire of length 2.0 m and cross-sectional area 1.0 × 10⁻⁷ m² is made of a metal of resistivity 4.9 × 10⁻⁷ Ω m. It is connected to a cell of emf 12 V and internal resistance 0.20 Ω.",[
 n("Calculate the resistance of the wire.",4.9e-7*2/1e-7,"Ω",f"R = ρL/A = 4.9×10⁻⁷ × 2.0/1.0×10⁻⁷ = {N(9.8)} Ω."),
 n("Determine the current in the circuit.",12/10,"A","I = ε/(R + r) = 12/(9.8 + 0.20) = 1.2 A."),
 n("Calculate the power dissipated in the wire.",1.2**2*9.8,"W",f"P = I²R = 1.2² × 9.8 = {N(1.44*9.8)} W."),
 x("The wire is replaced by one of the same metal with twice the length and twice the diameter. Deduce how the current changes.","R ∝ L/A: doubling L doubles R, doubling diameter makes A four times larger, so R halves overall to 4.9 Ω. The current increases (to 12/5.1 ≈ 2.4 A), roughly doubling.")])
w=2*pi/0.8;A=0.05
T('ap-u7',[
 ("In simple harmonic motion, the acceleration is…",["proportional to the displacement and opposite in direction","constant","proportional to the velocity","zero at the extremes"],0,"a = −ω²x."),
 ("At the equilibrium position of an oscillator, the speed is…",["maximum and the acceleration is zero","zero and the acceleration is maximum","maximum and the acceleration is maximum","zero and the acceleration is zero"],0,"x = 0 gives a = 0 and all the energy is kinetic."),
 ("The amplitude of a simple harmonic oscillator is doubled. Its total energy…",["is multiplied by 4","is doubled","stays the same","is halved"],0,"E = ½mω²x₀² ∝ x₀².")],
 "A 0.40 kg mass oscillates on a spring with simple harmonic motion of amplitude 0.050 m and period 0.80 s.",[
 n("Calculate the angular frequency ω.",w,"rad s⁻¹",f"ω = 2π/T = 2π/0.80 = {N(w)} rad s⁻¹."),
 n("Determine the maximum speed of the mass.",w*A,"m s⁻¹",f"v_max = ωx₀ = {N(w)} × 0.050 = {N(w*A)} m s⁻¹."),
 n("Calculate the spring constant.",0.4*w*w,"N m⁻¹",f"k = mω² = 0.40 × {N(w)}² = {N(0.4*w*w)} N m⁻¹."),
 n("Determine the speed of the mass when its displacement is 0.030 m.",w*sqrt(A*A-0.03**2),"m s⁻¹",f"v = ω√(x₀² − x²) = {N(w)} × √(0.050² − 0.030²) = {N(w*sqrt(A*A-0.0009))} m s⁻¹.")])
T('ib-c2',[
 ("A transverse wave travels along a string. Which describes the motion of a point on the string?",["It oscillates perpendicular to the direction of energy transfer","It moves along with the wave","It oscillates parallel to the direction of energy transfer","It stays still"],0,"That defines a transverse wave."),
 ("The speed of a wave is 12 m s⁻¹ and its frequency is 4.0 Hz. Two points on the wave are 1.5 m apart. Their phase difference is…",["π rad","π/2 rad","2π rad","0"],0,"λ = 3.0 m; 1.5 m is half a wavelength: phase difference π."),
 ("Which of these cannot be polarized?",["Sound waves in air","Light","Microwaves","Radio waves"],0,"Only transverse waves can be polarized; sound in air is longitudinal.")],
 "A loudspeaker emits sound of frequency 850 Hz into air, where the speed of sound is 340 m s⁻¹. The amplitude of the air molecules' oscillation is 2.0 × 10⁻⁶ m.",[
 n("Calculate the wavelength of the sound.",340/850,"m","λ = v/f = 340/850 = 0.40 m."),
 n("Calculate the period of oscillation of an air molecule.",1/850,"s",f"T = 1/f = {N(1/850)} s."),
 n("Determine the maximum speed of an air molecule.",2*pi*850*2e-6,"m s⁻¹",f"v_max = 2πf x₀ = 2π × 850 × 2.0×10⁻⁶ = {N(2*pi*850*2e-6)} m s⁻¹."),
 x("Distinguish between the speed of the wave and the speed of the air molecules.","The wave speed (340 m s⁻¹) is the rate at which energy and the waveform travel; the molecules only oscillate about fixed positions with a varying speed that is much smaller (here at most about 1 cm s⁻¹).")])
d=1/400e3;lam=620e-9
T('ib-c3',[
 ("Light travels from air into glass. Which quantity does not change?",["Frequency","Speed","Wavelength","Direction (for oblique incidence)"],0,"The frequency is set by the source."),
 ("Two coherent sources emit waves in phase. At a point where the path difference is 1.5λ, the interference is…",["destructive","constructive","partially constructive","impossible to tell"],0,"Path difference (n + ½)λ gives destructive interference."),
 ("The critical angle for glass of refractive index 1.5 is about…",["42°","48°","30°","90°"],0,"sin c = 1/1.5, c ≈ 41.8°.")],
 "Monochromatic light of wavelength 620 nm is incident normally on a diffraction grating with 400 lines per millimetre.",[
 n("Calculate the line spacing of the grating.",d,"m",f"d = 1/(400 × 10³) = {N(d)} m."),
 n("Determine the angle of the second-order maximum.",degrees(asin(2*lam/d)),"°",f"d sin θ = 2λ: sin θ = 2 × 620×10⁻⁹/{N(d)} = {N(2*lam/d)}, θ = {N(degrees(asin(2*lam/d)))}°."),
 n("Determine the highest order that can be observed.",floor(d/lam),"",f"sin θ ≤ 1 gives n ≤ d/λ = {N(d/lam)}, so the highest order is {floor(d/lam)}."),
 x("State and explain one difference between this pattern and a double-slit pattern of the same line spacing.","The grating maxima are much sharper (narrower) and brighter, because many slits contribute and the waves cancel almost completely except very close to the exact angles.")])
T('ib-c4',[
 ("A standing wave has nodes 0.25 m apart. Its wavelength is…",["0.50 m","0.25 m","1.0 m","0.125 m"],0,"Adjacent nodes are λ/2 apart."),
 ("A pipe closed at one end has length L. The wavelength of its fundamental is…",["4L","2L","L","L/2"],0,"Node at the closed end, antinode at the open end: L = λ/4."),
 ("All points between two adjacent nodes of a standing wave oscillate…",["in phase with different amplitudes","with the same amplitude","π/2 out of phase","with zero amplitude"],0,"Within one loop all points move in phase; amplitude varies from zero to maximum.")],
 "A string 0.90 m long is fixed at both ends. Its fundamental frequency is 160 Hz.",[
 n("Calculate the wavelength of the fundamental.",1.8,"m","λ = 2L = 1.8 m."),
 n("Determine the speed of waves on the string.",160*1.8,"m s⁻¹","v = fλ = 160 × 1.8 = 288 m s⁻¹."),
 n("Determine the frequency of the third harmonic.",480,"Hz","f₃ = 3f₁ = 480 Hz."),
 x("The string is driven by a vibrator whose frequency is slowly increased from 100 Hz to 500 Hz. Describe what is observed.","Large-amplitude standing waves (resonance) appear only near 160, 320 and 480 Hz, with 1, 2 and 3 loops respectively; at other frequencies the string vibrates only with small amplitude.")])
T('ib-c5',[
 ("A source of sound moves towards a stationary observer. The observer measures…",["a higher frequency and a shorter wavelength","a higher frequency and a longer wavelength","a lower frequency","the same frequency"],0,"The wavefronts are bunched up in front of the source."),
 ("Light from a distant galaxy is redshifted. This shows that the galaxy is…",["moving away from Earth","moving towards Earth","very hot","very large"],0,"Redshift: received wavelength longer, the source is receding."),
 ("For light, the fractional change in wavelength Δλ/λ is approximately equal to…",["v/c","c/v","v²/c²","λ/c"],0,"For v ≪ c, Δλ/λ ≈ v/c.")],
 "A police car siren emits sound of frequency 900 Hz. The car moves directly towards a stationary observer at 25 m s⁻¹. Speed of sound = 340 m s⁻¹.",[
 n("Calculate the frequency heard by the observer.",900*340/315,"Hz",f"f' = f v/(v − u_s) = 900 × 340/315 = {N(900*340/315)} Hz."),
 n("Calculate the frequency heard after the car has passed and moves away.",900*340/365,"Hz",f"f' = 900 × 340/365 = {N(900*340/365)} Hz."),
 n("A spectral line of wavelength 486 nm from a star is observed at 487.2 nm. Determine the star's speed relative to Earth.",3e8*1.2/486,"m s⁻¹",f"v = cΔλ/λ = 3.0×10⁸ × 1.2/486 = {N(3e8*1.2/486)} m s⁻¹, moving away."),
 x("Explain why the wavelength of the siren's sound in front of the car is shorter than when the car is at rest.","Between successive wavefronts the car moves forward, so each new wavefront is emitted closer to the previous one in the direction of motion; the wavefronts are closer together.")])
GM=3.99e14;R=6.37e6
T('ib-d1',[
 ("The gravitational field strength at a distance r from a point mass is proportional to…",["1/r²","1/r","r","r²"],0,"g = GM/r²."),
 ("A satellite moves to an orbit of larger radius. Its orbital speed…",["decreases","increases","stays the same","becomes zero"],0,"v = √(GM/r)."),
 ("Gravitational potential at the Earth's surface is…",["negative","positive","zero","infinite"],0,"Potential is zero at infinity and work is needed to move a mass away, so it is negative near Earth.")],
 "A 500 kg satellite orbits Earth at a height of 400 km. Earth's radius = 6.37 × 10⁶ m; GM_Earth = 3.99 × 10¹⁴ N m² kg⁻¹.",[
 n("Calculate the orbital speed of the satellite.",sqrt(GM/(R+4e5)),"m s⁻¹",f"r = 6.77×10⁶ m; v = √(GM/r) = {N(sqrt(GM/(R+4e5)))} m s⁻¹."),
 n("Calculate the orbital period in minutes.",2*pi*(R+4e5)/sqrt(GM/(R+4e5))/60,"min",f"T = 2πr/v = {N(2*pi*(R+4e5)/sqrt(GM/(R+4e5))/60)} min."),
 n("Determine the total energy of the satellite in orbit.",-GM*500/(2*(R+4e5)),"J",f"E = −GMm/(2r) = −3.99×10¹⁴ × 500/(2 × 6.77×10⁶) = {N(-GM*500/(2*(R+4e5)))} J."),
 x("The satellite experiences slight air resistance. Explain why its speed increases.","Air resistance removes energy, so the total energy becomes more negative and the satellite moves to a lower orbit. In a lower orbit v = √(GM/r) is larger: the potential energy lost is twice the gain in kinetic energy.")])
T('ap2-u10',[
 ("The electric field inside a hollow charged conducting sphere is…",["zero","uniform and non-zero","largest at the centre","radial and outward"],0,"Charges sit on the outer surface; there is no field inside a conductor."),
 ("A proton and an electron are released in the same uniform electric field. Compared with the proton, the electron has…",["the same size force but a much larger acceleration","a larger force","a smaller acceleration","no force"],0,"Equal charge size gives equal force; a = F/m and the electron's mass is far smaller."),
 ("A current-carrying wire lies parallel to a uniform magnetic field. The magnetic force on it is…",["zero","maximum","along the wire","perpendicular to the field and maximum"],0,"F = BIL sin θ, θ = 0.")],
 "Two point charges, +4.0 µC at x = 0 and −2.0 µC at x = 0.30 m, are fixed on the x-axis. k = 8.99 × 10⁹ N m² C⁻².",[
 n("Calculate the size of the force between the charges.",k*4e-6*2e-6/0.09,"N",f"F = kq₁q₂/r² = 8.99×10⁹ × 4.0×10⁻⁶ × 2.0×10⁻⁶/0.30² = {N(k*8e-12/0.09)} N (attractive)."),
 n("Determine the electric field strength at the midpoint between them.",k*4e-6/0.0225+k*2e-6/0.0225,"N C⁻¹",f"Both fields point toward the −2 µC charge: E = k(4.0 + 2.0)×10⁻⁶/0.15² = {N(k*6e-6/0.0225)} N C⁻¹."),
 n("Calculate the electric potential at the midpoint.",k*(4e-6-2e-6)/0.15,"V",f"V = k(q₁ + q₂)/r = 8.99×10⁹ × (4.0 − 2.0)×10⁻⁶/0.15 = {N(k*2e-6/0.15)} V."),
 x("Explain why there is a point on the x-axis beyond x = 0.30 m where the field is zero, but no such point between the charges.","Between the charges both fields point the same way (towards the negative charge), so they cannot cancel. Beyond the smaller negative charge the fields point in opposite directions, and since the larger charge is further away their sizes can be equal at one point.")])
B=0.15;q=1.6e-19;mp=1.67e-27;v=2.0e6
T('ib-d3',[
 ("A charged particle moves perpendicular to a uniform magnetic field. Its kinetic energy…",["is constant","increases","decreases","oscillates"],0,"The magnetic force is perpendicular to the velocity and does no work."),
 ("An electron is accelerated from rest through 200 V. Its kinetic energy is…",["3.2 × 10⁻¹⁷ J","200 J","1.6 × 10⁻¹⁹ J","6.4 × 10⁻¹⁷ J"],0,"E = qV = 1.6×10⁻¹⁹ × 200."),
 ("A charged particle enters a uniform electric field at right angles to the field lines. Its path in the field is…",["parabolic","circular","a straight line","helical"],0,"Constant force at right angles to the initial velocity, like projectile motion.")],
 f"A proton moves at 2.0 × 10⁶ m s⁻¹ perpendicular to a uniform magnetic field of 0.15 T. Proton mass = 1.67 × 10⁻²⁷ kg; charge = 1.6 × 10⁻¹⁹ C.",[
 n("Calculate the magnetic force on the proton.",q*v*B,"N",f"F = qvB = 1.6×10⁻¹⁹ × 2.0×10⁶ × 0.15 = {N(q*v*B)} N."),
 n("Determine the radius of its circular path.",mp*v/(q*B),"m",f"r = mv/(qB) = {N(mp*v/(q*B))} m."),
 n("Calculate the time for one complete orbit.",2*pi*mp/(q*B),"s",f"T = 2πm/(qB) = {N(2*pi*mp/(q*B))} s."),
 x("Show that the time for one orbit does not depend on the proton's speed.","r = mv/(qB), so T = 2πr/v = 2πm/(qB). The speed cancels: faster protons move in larger circles in the same time.")])
T('ce-u13',[
 ("Faraday's law states that the induced emf is equal to…",["the rate of change of magnetic flux linkage","the magnetic flux","the magnetic field strength","the current times the resistance"],0,"ε = −NΔΦ/Δt."),
 ("Lenz's law is a consequence of the conservation of…",["energy","charge","momentum","mass"],0,"The induced current opposes the change, so work must be done to produce it."),
 ("The rms value of an alternating voltage with peak 325 V is about…",["230 V","325 V","460 V","163 V"],0,"V_rms = V₀/√2.")],
 "A coil of 200 turns and area 4.0 × 10⁻³ m² rotates at 50 revolutions per second in a uniform magnetic field of 0.080 T.",[
 n("Calculate the maximum magnetic flux linkage.",200*0.08*4e-3,"Wb",f"NBA = 200 × 0.080 × 4.0×10⁻³ = {N(200*0.08*4e-3)} Wb."),
 n("Determine the peak emf induced.",200*0.08*4e-3*2*pi*50,"V",f"ε₀ = NBAω = {N(0.064)} × 2π × 50 = {N(0.064*2*pi*50)} V."),
 n("Calculate the rms emf.",0.064*2*pi*50/sqrt(2),"V",f"ε_rms = ε₀/√2 = {N(0.064*2*pi*50/sqrt(2))} V."),
 x("State and explain the effect on the peak emf of doubling the rotation frequency.","The peak emf doubles (and so does the frequency of the a.c.), because the flux linkage changes twice as fast: ε₀ = NBAω.")])
T('ib-e1',[
 ("In the Geiger–Marsden experiment, a few alpha particles were deflected through large angles. This showed that…",["the positive charge of the atom is concentrated in a tiny nucleus","electrons orbit the nucleus","atoms are mostly solid","neutrons exist"],0,"Only a small, dense, positive nucleus could repel alpha particles so strongly."),
 ("An electron in hydrogen moves from n = 3 to n = 2. The atom…",["emits a photon","absorbs a photon","becomes ionized","gains energy"],0,"The electron moves to a lower energy level, so a photon is emitted."),
 ("The nuclear radius is approximately proportional to…",["A^(1/3)","A","A²","1/A"],0,"R = R₀A^(1/3).")],
 "The energy levels of a hydrogen atom are given by E = −13.6/n² eV. h = 6.63 × 10⁻³⁴ J s; c = 3.0 × 10⁸ m s⁻¹; e = 1.6 × 10⁻¹⁹ C.",[
 n("Calculate the energy of the n = 3 level.",-13.6/9,"eV",f"E₃ = −13.6/9 = {N(-13.6/9)} eV."),
 n("Determine the energy of the photon emitted in the transition n = 3 → n = 2, in eV.",13.6*(1/4-1/9),"eV",f"ΔE = 13.6(1/4 − 1/9) = {N(13.6*(1/4-1/9))} eV."),
 n("Calculate the wavelength of this photon.",6.63e-34*3e8/(13.6*(1/4-1/9)*1.6e-19)*1e9,"nm",f"λ = hc/E = 6.63×10⁻³⁴ × 3.0×10⁸/({N(13.6*(1/4-1/9)*1.6e-19)} J) = {N(6.63e-34*3e8/(13.6*(1/4-1/9)*1.6e-19)*1e9)} nm (red)."),
 x("Explain why the emission spectrum of hydrogen consists of discrete lines.","Electrons can only occupy discrete energy levels, so only photons with energies equal to the differences between levels are emitted; each energy corresponds to one wavelength.")])
phi=2.3*1.6e-19;h_=6.63e-34
T('ib-e2',[
 ("In the photoelectric effect, increasing the intensity of the light (above threshold) increases…",["the number of electrons emitted per second","the maximum kinetic energy of the electrons","the threshold frequency","the work function"],0,"More photons per second, but each photon has the same energy."),
 ("The de Broglie wavelength of a particle is inversely proportional to its…",["momentum","charge","energy squared","speed of light"],0,"λ = h/p."),
 ("Which observation supports the wave nature of electrons?",["Electron diffraction by a crystal","The photoelectric effect","Line spectra","Compton scattering of X-rays"],0,"Diffraction is a wave property.")],
 "Light of wavelength 400 nm falls on a metal with work function 2.3 eV. h = 6.63 × 10⁻³⁴ J s; c = 3.0 × 10⁸ m s⁻¹; e = 1.6 × 10⁻¹⁹ C; m_e = 9.11 × 10⁻³¹ kg.",[
 n("Calculate the energy of one photon in eV.",h_*3e8/400e-9/1.6e-19,"eV",f"E = hc/λ = {N(h_*3e8/400e-9)} J = {N(h_*3e8/400e-9/1.6e-19)} eV."),
 n("Determine the maximum kinetic energy of the photoelectrons in eV.",h_*3e8/400e-9/1.6e-19-2.3,"eV",f"E_max = hf − Φ = {N(h_*3e8/400e-9/1.6e-19)} − 2.3 = {N(h_*3e8/400e-9/1.6e-19-2.3)} eV."),
 n("Calculate the de Broglie wavelength of the fastest photoelectrons.",h_/sqrt(2*9.11e-31*(h_*3e8/400e-9-phi))*1e9,"nm",f"p = √(2mE) = {N(sqrt(2*9.11e-31*(h_*3e8/400e-9-phi)))} kg m s⁻¹; λ = h/p = {N(h_/sqrt(2*9.11e-31*(h_*3e8/400e-9-phi))*1e9)} nm."),
 x("Explain why light of wavelength 600 nm produces no photoelectrons from this metal, however intense it is.",f"Each photon would have energy hc/λ ≈ {N(h_*3e8/600e-9/1.6e-19)} eV, less than the 2.3 eV work function. One photon interacts with one electron, so no electron can gain enough energy to escape, regardless of the number of photons.")])
lam_=log(2)/8.0
T('ib-e3',[
 ("When a nucleus emits a beta-minus particle, its nucleon number…",["stays the same and its proton number increases by 1","decreases by 4","increases by 1","stays the same and its proton number decreases by 1"],0,"A neutron changes into a proton (plus an electron and an antineutrino)."),
 ("After three half-lives, the fraction of the original nuclei remaining is…",["1/8","1/3","1/6","1/9"],0,"(½)³."),
 ("Which radiation is the most ionizing?",["Alpha","Beta","Gamma","All are equal"],0,"Alpha particles are massive and doubly charged.")],
 "A sample of a radioactive isotope with half-life 8.0 days has an initial activity of 4.0 × 10⁶ Bq.",[
 n("Calculate the decay constant in day⁻¹.",lam_,"day⁻¹",f"λ = ln 2 / T½ = 0.693/8.0 = {N(lam_)} day⁻¹."),
 n("Determine the activity after 20 days.",4e6*exp(-lam_*20),"Bq",f"A = A₀e^(−λt) = 4.0×10⁶ × e^(−{N(lam_)}×20) = {N(4e6*exp(-lam_*20))} Bq."),
 n("Calculate the time for the activity to fall to 1.0 × 10⁵ Bq.",log(40)/lam_,"days",f"t = ln(A₀/A)/λ = ln 40/{N(lam_)} = {N(log(40)/lam_)} days."),
 x("Outline why the activity of the sample cannot be used to predict when one particular nucleus will decay.","Radioactive decay is random and spontaneous: each nucleus has a fixed probability of decaying per unit time, so only the behaviour of a large number can be predicted statistically.")])
T('ib-e4',[
 ("In a nuclear reactor, the moderator…",["slows neutrons down","absorbs neutrons to control the rate","cools the reactor","shields against gamma rays"],0,"Slow (thermal) neutrons are more likely to cause fission of U-235."),
 ("Energy is released in fission because the products have…",["a greater binding energy per nucleon","a larger total mass","more nucleons","a smaller binding energy per nucleon"],0,"Products are more tightly bound, so their total mass is smaller."),
 ("The function of control rods is to…",["absorb neutrons","slow neutrons","reflect neutrons","produce neutrons"],0,"Absorbing neutrons controls the chain reaction rate.")],
 "In one fission of uranium-235, about 200 MeV is released. 1 MeV = 1.6 × 10⁻¹³ J; N_A = 6.02 × 10²³ mol⁻¹; molar mass of U-235 = 0.235 kg mol⁻¹.",[
 n("Calculate the energy released per fission in joules.",200*1.6e-13,"J",f"E = 200 × 1.6×10⁻¹³ = {N(3.2e-11)} J."),
 n("Determine the number of nuclei in 1.0 kg of U-235.",6.02e23/0.235,"",f"N = (1.0/0.235) × 6.02×10²³ = {N(6.02e23/0.235)}."),
 n("Determine the energy released if 1.0 kg of U-235 undergoes fission.",6.02e23/0.235*3.2e-11,"J",f"E = {N(6.02e23/0.235)} × 3.2×10⁻¹¹ = {N(6.02e23/0.235*3.2e-11)} J."),
 x("Outline one problem with the disposal of the products of fission.","The fission products are highly radioactive, some with very long half-lives, so they must be stored safely (shielded, cooled, isolated from groundwater) for thousands of years.")])
L=3.8e26*12;d_=4*3.09e16
T('ib-e5',[
 ("A main-sequence star is stable because…",["radiation and gas pressure balance gravitational collapse","fusion has stopped","it has no gravity","its temperature is constant everywhere"],0,"Hydrostatic equilibrium."),
 ("A star has twice the surface temperature and the same radius as another. Its luminosity is…",["16 times larger","4 times larger","2 times larger","8 times larger"],0,"L = σ4πR²T⁴ ∝ T⁴."),
 ("Fusion releases energy for light nuclei because the products have…",["a higher binding energy per nucleon","a lower binding energy per nucleon","more mass","more protons"],0,"Moving up the binding energy curve towards iron releases energy.")],
 "A main-sequence star has a luminosity 12 times that of the Sun and is 4.0 pc from Earth. Solar luminosity = 3.8 × 10²⁶ W; 1 pc = 3.09 × 10¹⁶ m; σ = 5.67 × 10⁻⁸ W m⁻² K⁻⁴; Wien constant = 2.9 × 10⁻³ m K.",[
 n("Calculate the apparent brightness of the star.",L/(4*pi*d_**2),"W m⁻²",f"b = L/(4πd²) = {N(L)}/(4π × ({N(d_)})²) = {N(L/(4*pi*d_**2))} W m⁻²."),
 n("Its spectrum peaks at 400 nm. Calculate its surface temperature.",2.9e-3/400e-9,"K",f"T = b/λ_max = 2.9×10⁻³/400×10⁻⁹ = {N(2.9e-3/400e-9)} K."),
 n("Determine the star's radius.",sqrt(L/(4*pi*5.67e-8*(2.9e-3/400e-9)**4)),"m",f"L = 4πR²σT⁴: R = √({N(L)}/(4π × 5.67×10⁻⁸ × {N(2.9e-3/400e-9)}⁴)) = {N(sqrt(L/(4*pi*5.67e-8*(2.9e-3/400e-9)**4)))} m."),
 x("Explain why this star will spend less time on the main sequence than the Sun.","It is more massive and far more luminous: it has more fuel but uses it much faster (L ∝ M^3.5 roughly), so it runs out of hydrogen in its core sooner.")])

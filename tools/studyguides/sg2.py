G={}
G['ap2-u10']=dict(
 key=["Charge comes in two types; like charges repel and unlike charges attract.","Charge is conserved and is quantised in units of e = 1.6 × 10⁻¹⁹ C.","Coulomb's law: the force falls off with the square of the distance.","The electric field is the force per unit positive charge; field lines point away from + and toward −.","Objects can be charged by friction, conduction or induction."],
 terms=[["Charge (q)","Property that causes electric force (C)"],["Electric field (E)","Force per unit charge (N/C)"],["Conductor","Material in which charges move freely"],["Insulator","Material in which charges cannot move freely"]],
 sym="k = 8.99 × 10⁹ N·m²/C², q₁, q₂ = charges, r = separation",
 how=["Find the magnitude with Coulomb's law using |q|.","Find the direction from attraction or repulsion.","For several charges, add the forces or fields as vectors.","Check: doubling r divides the force by 4."],
 test=[["Two charges 0.10 m apart feel 9.0 N. What force at 0.20 m?","9.0 / 4 = 2.25 N"],["A 2.0 μC charge feels 0.60 N. What is the field?","E = F/q = 0.60 / 2.0×10⁻⁶ = 3.0 × 10⁵ N/C"],["Which way does the field point near a negative charge?","Toward the charge"]])
G['ce-u8']=dict(
 key=["Electric flux measures how much field passes through a surface.","Gauss's law: the total flux through a closed surface equals Q_enc / ε₀.","Gauss's law is most useful when symmetry (sphere, line, plane) makes E constant on the surface.","Outside a uniformly charged sphere, the field is the same as for a point charge.","Inside a conductor in equilibrium, E = 0 and any excess charge sits on the surface."],
 terms=[["Electric flux (Φ_E)","∮E·dA (N·m²/C)"],["Gaussian surface","Imagined closed surface chosen to match the symmetry"],["Charge density","λ per length, σ per area, ρ per volume"],["ε₀","Permittivity of free space, 8.85 × 10⁻¹² C²/(N·m²)"]],
 sym="Q_enc = charge inside the surface, λ = charge per length, σ = charge per area",
 how=["Identify the symmetry.","Choose a Gaussian surface where E is constant and parallel to dA.","Find the enclosed charge.","Solve E × (area) = Q_enc / ε₀."],
 test=[["What is the flux through a closed surface with no charge inside?","Zero"],["What is the field inside a charged hollow conducting sphere?","Zero"],["How does the field of a long charged line depend on distance?","E ∝ 1/r"]])
G['ap2-u9']=dict(
 key=["Temperature measures the average kinetic energy of the particles.","Heat is energy transferred because of a temperature difference.","First law: ΔU = Q + W, where W is the work done on the gas.","An ideal gas obeys PV = nRT; use kelvin for T.","On a P–V diagram, the area under the curve is the work done by or on the gas."],
 terms=[["Internal energy (U)","Total kinetic energy of the gas particles"],["Isothermal","Constant temperature, so ΔU = 0"],["Adiabatic","No heat exchange, Q = 0"],["Isobaric / isochoric","Constant pressure / constant volume"]],
 sym="Q = heat added to the gas, W = work done on the gas, n = moles, R = 8.31 J/(mol·K)",
 how=["Convert temperatures to kelvin.","Identify the process (isothermal, adiabatic, isobaric, isochoric).","Use PV = nRT for states and ΔU = Q + W for energy.","Find W from the area on a P–V diagram, with the right sign."],
 test=[["A gas gains 500 J of heat and does 200 J of work on its surroundings. ΔU?","W on gas = −200 J, so ΔU = 500 − 200 = 300 J"],["The kelvin temperature of a gas doubles at constant volume. What happens to P?","It doubles"],["What is ΔU in an isothermal process for an ideal gas?","Zero"]])
G['ap2-u11']=dict(
 key=["Current is the rate of flow of charge; it is the same everywhere in a series loop.","Ohm's law: V = IR for an ohmic resistor.","Series resistors add: R = R₁ + R₂ +…; parallel resistors: 1/R = 1/R₁ + 1/R₂ +….","Kirchhoff's rules: current in = current out at a junction; voltages around a loop add to zero.","Power in a circuit is P = IV = I²R = V²/R."],
 terms=[["Current (I)","Charge per second (A)"],["Potential difference (V)","Energy per unit charge (V)"],["Resistance (R)","Opposition to current, R = V/I (Ω)"],["EMF","Energy per charge supplied by a source"]],
 sym="I = current, V = potential difference, R = resistance, P = power",
 how=["Simplify the circuit step by step into one equivalent resistance.","Find the total current from the source.","Work back out to find each branch current and voltage.","Check with Kirchhoff's rules."],
 test=[["Find the total resistance of 4 Ω and 6 Ω in series.","10 Ω"],["Find the total resistance of 6 Ω and 3 Ω in parallel.","1/R = 1/6 + 1/3 → R = 2 Ω"],["A 12 V battery drives 2.0 A. What power is delivered?","P = IV = 24 W"]])
G['ap2-u12']=dict(
 key=["Moving charges and currents create magnetic fields, and feel magnetic forces.","The force on a moving charge is F = qvB sin θ, perpendicular to both v and B.","A magnetic force does no work, so it changes direction but not speed.","A current-carrying wire in a field feels F = ILB sin θ.","A long straight wire makes circular field lines; use the right-hand rule."],
 terms=[["Magnetic field (B)","Measured in tesla (T)"],["Right-hand rule","Gives the direction of the force or field"],["Solenoid","Coil of wire that makes a nearly uniform field inside"],["μ₀","Permeability of free space, 4π × 10⁻⁷ T·m/A"]],
 sym="q = charge, v = speed, B = field, θ = angle between v and B, I = current, L = length",
 how=["Find the magnitude from the formula.","Use the right-hand rule for direction (flip for negative charges).","For circular motion, set qvB = mv²/r.","Check: a charge moving parallel to B feels no force."],
 test=[["What force acts on a charge moving parallel to B?","Zero, because sin 0° = 0"],["A 0.5 m wire carries 4 A across a 0.2 T field at 90°. Force?","F = 4 × 0.5 × 0.2 = 0.4 N"],["Does a magnetic force change a charge's speed?","No, only its direction"]])
G['ap2-u13']=dict(
 key=["Light reflects with angle of incidence equal to angle of reflection.","Refraction bends light when its speed changes; Snell's law links the angles.","Total internal reflection happens when light goes into a lower n at more than the critical angle.","Converging lenses and concave mirrors can make real images; diverging ones make virtual images.","The thin-lens equation and magnification work for both lenses and mirrors."],
 terms=[["Index of refraction (n)","n = c/v"],["Focal length (f)","Distance from lens to focal point"],["Real image","Light actually meets; can be projected; inverted"],["Virtual image","Light only appears to come from it; upright"]],
 sym="d_o = object distance, d_i = image distance, f = focal length, M = magnification",
 how=["Draw a ray diagram first.","Use 1/f = 1/d_o + 1/d_i with sign rules.","Find M = −d_i/d_o: negative means inverted.","Check the answer against the ray diagram."],
 test=[["Light goes from air into glass (n = 1.5). Does it bend toward or away from the normal?","Toward the normal"],["An object is 30 cm from a lens with f = 10 cm. Where is the image?","1/d_i = 1/10 − 1/30 → d_i = 15 cm"],["When can total internal reflection occur?","Going into a lower-n medium beyond the critical angle"]])
G['ap2-u14']=dict(
 key=["Waves carry energy without carrying matter; v = fλ.","Sound is a longitudinal pressure wave; light is a transverse electromagnetic wave.","Superposition: overlapping waves add, giving constructive or destructive interference.","In a double-slit experiment, bright fringes appear where d sin θ = mλ.","Diffraction is the spreading of waves through gaps, strongest when the gap is about λ."],
 terms=[["Wavelength (λ)","Distance between matching points (m)"],["Frequency (f)","Waves per second (Hz)"],["Interference","Adding of overlapping waves"],["Diffraction","Spreading of waves around edges or through gaps"]],
 sym="v = wave speed, d = slit separation, θ = angle to fringe, m = fringe order",
 how=["Find the path difference between the two waves.","Whole wavelengths: constructive; half wavelengths: destructive.","Use d sin θ = mλ for bright fringes.","Use v = fλ to switch between f and λ."],
 test=[["A wave has f = 50 Hz and λ = 2.0 m. Speed?","v = 100 m/s"],["Path difference of 1.5λ: bright or dark?","Dark (destructive)"],["What happens to fringe spacing if the slits are moved closer together?","It gets wider"]])
G['ap2-u15']=dict(
 key=["Light comes in photons with energy E = hf.","In the photoelectric effect, a photon frees an electron only if hf is greater than the work function.","Raising intensity adds more photons (more electrons), not more energy per electron.","Particles have wavelengths too: λ = h/p (de Broglie).","Mass and energy are related by E = mc²; nuclear reactions convert small masses to large energies."],
 terms=[["Photon","A packet (quantum) of light energy"],["Work function (φ)","Minimum energy needed to free an electron"],["Threshold frequency","Lowest frequency that frees electrons"],["de Broglie wavelength","λ = h/p for a moving particle"]],
 sym="h = 6.63 × 10⁻³⁴ J·s, f = frequency, φ = work function, p = momentum, c = 3.00 × 10⁸ m/s",
 how=["Find the photon energy from hf or hc/λ.","Compare with the work function.","K_max = hf − φ.","Convert between J and eV if needed (1 eV = 1.6 × 10⁻¹⁹ J)."],
 test=[["Light with photon energy 4.0 eV hits a metal with φ = 2.5 eV. K_max?","1.5 eV"],["Does brighter red light free electrons if red is below the threshold?","No, each photon still has too little energy"],["What happens to λ if a particle's momentum doubles?","It halves"]])
G['ce-u9']=dict(
 key=["Electric potential is potential energy per unit charge: V = U/q.","The field points from high to low potential; E = −dV/dx.","Potential is a scalar, so potentials from several charges simply add.","Equipotential surfaces are perpendicular to field lines.","Moving a charge along an equipotential takes no work."],
 terms=[["Electric potential (V)","Energy per unit charge (V = J/C)"],["Potential difference","ΔV between two points"],["Equipotential","Surface of equal potential"],["Electron-volt","Energy gained by e through 1 V, 1.6 × 10⁻¹⁹ J"]],
 sym="k = 8.99 × 10⁹ N·m²/C², q = charge, r = distance, U = potential energy",
 how=["For point charges, add V = kq/r with signs.","For a known field, integrate ΔV = −∫E·dr.","Use U = qV and energy conservation for moving charges.","Get E from the slope of V."],
 test=[["What is V 0.30 m from a 3.0 nC charge?","V = 8.99×10⁹ × 3×10⁻⁹ / 0.30 ≈ 90 V"],["How much work moves a charge along an equipotential?","Zero"],["A proton moves through −100 V. Kinetic energy gained?","100 eV"]])
G['ce-u10']=dict(
 key=["Charge on a conductor in equilibrium sits on its outer surface, and E = 0 inside.","Capacitance is charge stored per volt: C = Q/V.","A parallel-plate capacitor has C = κε₀A/d.","A dielectric increases capacitance by the factor κ.","Energy stored in a capacitor is U = ½CV²."],
 terms=[["Capacitance (C)","Charge stored per volt (F)"],["Dielectric","Insulator between the plates that raises C"],["κ","Dielectric constant"],["Equivalent capacitance","Parallel: add; series: add reciprocals"]],
 sym="Q = charge, V = potential difference, A = plate area, d = separation, ε₀ = 8.85 × 10⁻¹² F/m",
 how=["Find C from geometry or from Q/V.","Combine capacitors: parallel add, series reciprocals.","Series capacitors share Q; parallel capacitors share V.","Use U = ½CV² for stored energy."],
 test=[["A 5 μF capacitor is charged to 10 V. Charge?","Q = CV = 50 μC"],["What happens to C if the plate gap doubles?","It halves"],["Energy in a 2 μF capacitor at 100 V?","U = ½ × 2×10⁻⁶ × 100² = 0.01 J"]])
G['ce-u13']=dict(
 key=["Magnetic flux is the field passing through an area: Φ_B = BA cos θ.","Faraday's law: a changing flux induces an EMF.","Lenz's law: the induced current opposes the change that caused it.","A rod moving through a field has a motional EMF ε = BLv.","Induction is the principle behind generators and transformers."],
 terms=[["Magnetic flux (Φ_B)","B·A (Wb)"],["Induced EMF (ε)","Voltage created by changing flux (V)"],["Lenz's law","Induced current opposes the change in flux"],["Inductance","Opposition of a coil to changes in current"]],
 sym="N = number of turns, B = field, L = rod length, v = rod speed",
 how=["Find how the flux changes (B, A or angle).","Use ε = −N dΦ/dt for the size.","Use Lenz's law for the direction.","Find current with I = ε/R."],
 test=[["Flux through a 50-turn coil drops by 0.02 Wb in 0.1 s. EMF?","ε = 50 × 0.02/0.1 = 10 V"],["A 0.5 m rod moves at 4 m/s through 0.2 T. EMF?","ε = BLv = 0.4 V"],["Does a magnet held still inside a coil induce a current?","No, the flux isn't changing"]])
G['ib-a5']=dict(
 key=["In Galilean relativity, velocities simply add.","Einstein's postulates: physics is the same in all inertial frames, and c is the same for all observers.","Moving clocks run slow (time dilation): Δt = γΔt₀.","Moving objects are shorter along their motion (length contraction): L = L₀/γ.","Events that are simultaneous in one frame may not be in another."],
 terms=[["Inertial frame","Frame that isn't accelerating"],["Proper time (Δt₀)","Time measured in the frame where the events happen at one place"],["Proper length (L₀)","Length measured at rest relative to the object"],["Lorentz factor (γ)","1/√(1 − v²/c²), always ≥ 1"]],
 sym="v = relative speed, c = 3.00 × 10⁸ m/s, γ = Lorentz factor",
 how=["Identify the proper time or proper length.","Calculate γ from v/c.","Multiply time by γ, or divide length by γ.","Check: the moving observer's clock should run slow."],
 test=[["Find γ for v = 0.6c.","γ = 1/√(1 − 0.36) = 1.25"],["A muon lives 2.2 μs at rest. How long does it last at 0.6c, seen from Earth?","2.2 × 1.25 = 2.75 μs"],["Can any object reach c?","No, not with mass"]])
G['ib-b1']=dict(
 key=["Temperature measures average particle kinetic energy; thermal energy is the total.","Q = mcΔT gives the energy to change temperature.","Q = mL gives the energy to change phase, with no change in temperature.","Energy moves by conduction, convection and radiation.","Hot objects radiate power P = eσAT⁴ (Stefan–Boltzmann)."],
 terms=[["Specific heat capacity (c)","Energy to warm 1 kg by 1 K (J/(kg·K))"],["Specific latent heat (L)","Energy to change the phase of 1 kg (J/kg)"],["Emissivity (e)","How well a surface radiates compared with a black body"],["Black body","Perfect absorber and emitter"]],
 sym="m = mass, ΔT = temperature change, σ = 5.67 × 10⁻⁸ W/(m²·K⁴), A = area, T in kelvin",
 how=["Decide which stages change temperature and which change phase.","Use Q = mcΔT or Q = mL for each stage.","Add the energies.","Use kelvin in T⁴ formulas."],
 test=[["Heat to warm 2.0 kg of water by 10 K (c = 4200 J/(kg·K))?","Q = 2.0 × 4200 × 10 = 84 000 J"],["Why does ice at 0 °C need energy to melt without warming?","The energy breaks bonds (latent heat)"],["If T doubles, how does radiated power change?","It increases 16 times"]])

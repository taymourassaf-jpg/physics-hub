G={}
G['ib-b2']=dict(
 key=["The Sun emits mostly visible light; the cooler Earth emits mostly infrared.","Albedo is the fraction of incoming radiation that a surface reflects.","Greenhouse gases (CO₂, H₂O, CH₄) absorb infrared from Earth and re-emit some back down.","This keeps Earth's surface warmer than it would be without an atmosphere.","More greenhouse gas means more infrared is trapped, which raises the surface temperature (enhanced greenhouse effect)."],
 terms=[["Albedo","Reflected power ÷ incident power (0 to 1)"],["Solar constant","About 1360 W/m² reaching the top of the atmosphere"],["Wien's law","λ_max T = 2.9 × 10⁻³ m·K"],["Emissivity","Radiated power compared with a black body at the same T"]],
 sym="σ = 5.67 × 10⁻⁸ W/(m²·K⁴), A = area, T = temperature in K, λ_max = peak wavelength",
 how=["Find the power absorbed: (1 − albedo) × incoming power.","Set absorbed power equal to radiated power, eσAT⁴, for equilibrium.","Solve for T in kelvin.","Use Wien's law to find the peak wavelength."],
 test=[["Ice has a high albedo. What does that mean?","It reflects most of the incoming radiation"],["Find λ_max for Earth at 288 K.","2.9×10⁻³ / 288 ≈ 1.0 × 10⁻⁵ m (infrared)"],["Why does Earth radiate infrared and not visible light?","It is much cooler than the Sun"]])
G['ib-b3']=dict(
 key=["An ideal gas has point particles with no forces between them except in collisions.","Gas pressure comes from particles colliding with the container walls.","PV = nRT links pressure, volume, amount and temperature (in kelvin).","Average kinetic energy per particle is (3/2)k_BT, so it depends only on temperature.","Real gases behave most like ideal gases at low pressure and high temperature."],
 terms=[["Mole (n)","6.02 × 10²³ particles (Avogadro's number)"],["Boltzmann constant (k_B)","1.38 × 10⁻²³ J/K"],["Absolute zero","0 K, where particle KE is a minimum"],["Boyle's law","P ∝ 1/V at constant T"]],
 sym="P = pressure (Pa), V = volume (m³), n = moles, R = 8.31 J/(mol·K), N = number of particles, T in K",
 how=["Convert to SI units and kelvin.","Write what stays constant.","Use P₁V₁/T₁ = P₂V₂/T₂ or PV = nRT.","Check the direction of the change makes sense."],
 test=[["A gas is compressed to half its volume at constant T. New pressure?","It doubles"],["Average KE of a gas particle at 300 K?","(3/2)(1.38×10⁻²³)(300) ≈ 6.2 × 10⁻²¹ J"],["Why must T be in kelvin?","Gas laws need an absolute scale that starts at zero energy"]])
G['ib-c2']=dict(
 key=["A wave transfers energy without transferring matter.","Transverse waves vibrate at right angles to the direction of travel; longitudinal waves vibrate along it.","v = fλ links speed, frequency and wavelength.","Period T = 1/f is the time for one oscillation.","Displacement–distance and displacement–time graphs show different things: λ and T."],
 terms=[["Amplitude","Maximum displacement from the rest position"],["Wavelength (λ)","Length of one complete wave (m)"],["Frequency (f)","Oscillations per second (Hz)"],["Compression / rarefaction","High- and low-pressure regions in a longitudinal wave"]],
 sym="v = wave speed (m/s), f = frequency (Hz), λ = wavelength (m), T = period (s)",
 how=["Read λ from a displacement–distance graph and T from a displacement–time graph.","Use f = 1/T.","Use v = fλ.","Remember: the wave's speed is set by the medium, not by f."],
 test=[["A sound wave has f = 340 Hz and v = 340 m/s. Wavelength?","λ = 1.0 m"],["Is sound transverse or longitudinal?","Longitudinal"],["A wave has a period of 0.02 s. Frequency?","f = 1/0.02 = 50 Hz"]])
G['ib-c3']=dict(
 key=["Reflection: angle of incidence = angle of reflection.","Refraction: waves change speed and direction when they enter a new medium (Snell's law).","Diffraction is spreading through a gap; it is greatest when the gap is close to λ.","Two coherent sources interfere: constructive where path difference = nλ, destructive at (n + ½)λ.","In Young's double slit, fringe spacing s = λD/d."],
 terms=[["Coherent","Same frequency and constant phase difference"],["Path difference","Difference in distance travelled by two waves"],["Critical angle","Incidence angle giving a 90° refraction angle"],["Fringe spacing (s)","Distance between neighbouring bright fringes"]],
 sym="n = refractive index, D = slit-to-screen distance, d = slit separation, λ = wavelength",
 how=["For refraction, use n₁ sin θ₁ = n₂ sin θ₂.","For interference, find the path difference in wavelengths.","Use s = λD/d for double-slit patterns.","Check: a longer λ gives wider fringes."],
 test=[["Path difference 2λ: bright or dark?","Bright (constructive)"],["λ = 600 nm, D = 2.0 m, d = 0.40 mm. Fringe spacing?","s = 600×10⁻⁹ × 2.0 / 0.40×10⁻³ = 3.0 mm"],["Why does sound diffract around doors more than light?","Its wavelength is close to the door's width"]])
G['ib-c4']=dict(
 key=["A standing wave forms when two identical waves travel in opposite directions and superpose.","Nodes have zero amplitude; antinodes have maximum amplitude.","A string fixed at both ends has nodes at both ends: λ_n = 2L/n.","A pipe closed at one end has a node at the closed end and an antinode at the open end: only odd harmonics.","Resonance happens when a driving frequency matches a natural frequency, giving large amplitude."],
 terms=[["Node","Point that never moves"],["Antinode","Point of maximum vibration"],["Harmonic","Allowed standing-wave pattern, n = 1, 2, 3…"],["Resonance","Large oscillation when driven at the natural frequency"]],
 sym="L = string or pipe length, n = harmonic number, λ_n = wavelength of the nth harmonic",
 how=["Sketch the pattern with nodes and antinodes at the boundaries.","Count how many half (or quarter) wavelengths fit in L.","Find λ, then f = v/λ.","Check the allowed harmonics for the pipe type."],
 test=[["A 0.80 m string vibrates in its first harmonic. Wavelength?","λ = 2L = 1.6 m"],["How far apart are neighbouring nodes?","Half a wavelength"],["Which harmonics does a closed pipe have?","Odd ones only (1st, 3rd, 5th…)"]])
G['ib-c5']=dict(
 key=["The Doppler effect is the change in observed frequency when the source or observer moves.","Approaching: higher observed frequency (shorter wavelength); receding: lower.","For sound, the effect depends on whether the source or the observer moves.","For light with v ≪ c, Δf/f ≈ Δλ/λ ≈ v/c.","Redshift of distant galaxies shows they are moving away from us."],
 terms=[["Doppler shift","Change in observed frequency or wavelength"],["Redshift","Light shifted to longer wavelength (source moving away)"],["Blueshift","Light shifted to shorter wavelength (source approaching)"],["Observed frequency","Frequency measured by the listener"]],
 sym="v = relative speed, c = speed of light (or of sound), f = emitted frequency, Δf = shift",
 how=["Decide if the source is approaching or receding.","For light, use Δλ/λ = v/c.","For sound, use the moving-source or moving-observer formula.","Check: approaching should raise the frequency."],
 test=[["An ambulance drives away from you. Does the siren sound higher or lower?","Lower"],["A galaxy's 656 nm line is seen at 662 nm. Its speed?","v = c × 6/656 ≈ 2.7 × 10⁶ m/s away"],["What does blueshift mean?","The source is moving toward us"]])
G['ib-d1']=dict(
 key=["Every mass attracts every other mass: F = Gm₁m₂/r².","The gravitational field strength g is the force per unit mass.","Gravitational potential energy is negative and approaches zero at infinity.","For a circular orbit, gravity provides the centripetal force.","Escape speed is the speed needed to get to infinity with zero kinetic energy."],
 terms=[["Field strength (g)","Force per kg (N/kg)"],["Gravitational potential (V_g)","−GM/r (J/kg)"],["Orbital speed","v = √(GM/r)"],["Escape speed","v = √(2GM/r)"]],
 sym="G = 6.67 × 10⁻¹¹ N·m²/kg², M = central mass, r = distance from the centre",
 how=["Measure r from the centre of the planet, not the surface.","For orbits, set GMm/r² = mv²/r.","Use energy (−GMm/r) for changes of height or escape.","Check: g at the surface of Earth ≈ 9.8 N/kg."],
 test=[["What happens to the force if r is tripled?","It falls to 1/9"],["Do astronauts in orbit have no weight?","No; they are in free fall"],["Find g at a height of one Earth radius above the surface (g₀ = 9.8 N/kg).","r doubles, so g = 9.8/4 = 2.45 N/kg"]])
G['ib-d3']=dict(
 key=["A charge in a uniform electric field feels a constant force F = qE, so it moves like a projectile.","A charge moving in a magnetic field feels F = qvB, perpendicular to its velocity.","That magnetic force makes the charge move in a circle of radius r = mv/(qB).","A magnetic field does no work on the charge, so its speed stays the same.","Crossed E and B fields can select particles with v = E/B."],
 terms=[["Uniform field","Same strength and direction everywhere"],["Velocity selector","Crossed fields that pass only v = E/B"],["Centripetal force","Net force toward the centre of a circle"],["Cyclotron period","T = 2πm/(qB), independent of speed"]],
 sym="q = charge, E = electric field, v = speed, B = magnetic field, m = mass, r = radius",
 how=["Identify the field: E gives a parabola, B gives a circle.","For E, use a = qE/m and projectile equations.","For B, set qvB = mv²/r.","Use the right-hand rule for direction (reverse for negative charges)."],
 test=[["What path does an electron take moving at right angles to a uniform B field?","A circle"],["What happens to r if the speed doubles?","r doubles"],["Find v for a velocity selector with E = 2.0 × 10⁴ V/m and B = 0.10 T.","v = E/B = 2.0 × 10⁵ m/s"]])
G['ib-e1']=dict(
 key=["Rutherford's scattering experiment showed a tiny, dense, positive nucleus.","Electrons in atoms have discrete energy levels.","An electron moving down a level emits a photon with E = hf = ΔE.","Each element has a unique line spectrum (emission or absorption).","The nucleus contains protons and neutrons (nucleons)."],
 terms=[["Nucleon number (A)","Protons + neutrons"],["Proton number (Z)","Number of protons"],["Isotope","Same Z, different number of neutrons"],["Emission spectrum","Bright lines at specific wavelengths"]],
 sym="h = 6.63 × 10⁻³⁴ J·s, f = frequency, c = speed of light, λ = wavelength, ΔE = gap between levels",
 how=["Find ΔE between the two levels.","Use E = hf or E = hc/λ.","Convert eV to J if needed.","Larger energy gaps give shorter wavelengths."],
 test=[["What did most alpha particles do in Rutherford's experiment, and why?","Passed straight through: the atom is mostly empty space"],["Find λ for a 3.0 eV photon.","λ = hc/E ≈ 4.1 × 10⁻⁷ m"],["How many neutrons in carbon-14 (Z = 6)?","8"]])
G['ib-e2']=dict(
 key=["Light behaves as photons in the photoelectric effect.","K_max = hf − Φ; below the threshold frequency no electrons are emitted.","Intensity changes the number of electrons, not their maximum energy.","Particles such as electrons have a de Broglie wavelength λ = h/p.","Electron diffraction is evidence that matter behaves as waves."],
 terms=[["Work function (Φ)","Minimum energy to remove an electron"],["Threshold frequency","f₀ = Φ/h"],["Stopping potential","Voltage that just stops the fastest electrons"],["Wave–particle duality","Both light and matter show wave and particle behaviour"]],
 sym="h = Planck's constant, f = frequency, Φ = work function, p = momentum",
 how=["Find the photon energy hf.","Subtract the work function to find K_max.","Stopping potential: eV_s = K_max.","For matter waves, find p = mv, then λ = h/p."],
 test=[["Photon energy 5.0 eV, Φ = 3.0 eV. Stopping potential?","2.0 V"],["Does brighter light below f₀ free electrons?","No"],["Why do electrons diffract through crystals?","Their de Broglie wavelength is close to the atom spacing"]])
G['ib-e3']=dict(
 key=["Unstable nuclei decay randomly by emitting alpha, beta or gamma radiation.","Half-life is the time for half the undecayed nuclei to decay.","Alpha is most ionising and least penetrating; gamma is least ionising and most penetrating.","Decay equations balance nucleon number and proton number.","The mass defect is converted to binding energy: E = Δmc²."],
 terms=[["Half-life (T½)","Time for activity to halve"],["Activity","Decays per second (Bq)"],["Alpha (α)","Helium nucleus, ⁴₂He"],["Beta-minus (β⁻)","Electron emitted when a neutron becomes a proton"]],
 sym="N = nuclei left, N₀ = starting nuclei, t = time, T½ = half-life",
 how=["Count how many half-lives have passed: t / T½.","Multiply by ½ that many times.","Balance A and Z in decay equations.","Check: activity never reaches zero in a whole number of half-lives."],
 test=[["A 64 g sample has T½ = 2 days. How much is left after 6 days?","8 g"],["What changes in β⁻ decay?","Z goes up by 1, A stays the same"],["Which radiation is stopped by paper?","Alpha"]])
G['ib-e4']=dict(
 key=["Fission splits a heavy nucleus (such as U-235) into two smaller ones plus neutrons.","It is triggered by absorbing a slow (thermal) neutron.","The products have more binding energy per nucleon, so energy is released.","Released neutrons can cause a chain reaction.","A reactor uses a moderator, control rods and a coolant to keep the reaction steady."],
 terms=[["Chain reaction","Neutrons from one fission cause more fissions"],["Critical mass","Minimum mass for a self-sustaining chain reaction"],["Moderator","Slows neutrons so they cause fission (e.g. water, graphite)"],["Control rods","Absorb neutrons to control the reaction rate"]],
 sym="Δm = mass before − mass after, c = 3.00 × 10⁸ m/s",
 how=["Write the fission equation and balance A and Z.","Find the mass difference.","Use E = Δmc² (or 931.5 MeV per u).","Explain each reactor part by what it does to neutrons."],
 test=[["Why does fission release energy?","The products have greater binding energy per nucleon"],["What does a moderator do?","Slows neutrons down"],["A reaction loses 0.2 u of mass. Energy released?","0.2 × 931.5 ≈ 186 MeV"]])
G['ib-e5']=dict(
 key=["Fusion joins light nuclei (hydrogen into helium) and releases energy.","It needs very high temperature and pressure to overcome repulsion between nuclei.","Stars are stable when gravity inward balances radiation and gas pressure outward.","Luminosity L = σAT⁴; apparent brightness b = L/(4πd²).","The Hertzsprung–Russell diagram groups stars: main sequence, red giants, white dwarfs."],
 terms=[["Luminosity (L)","Total power emitted by a star (W)"],["Apparent brightness (b)","Power received per m² at Earth (W/m²)"],["Main sequence","Stars fusing hydrogen in their cores"],["Hydrostatic equilibrium","Balance between gravity and pressure"]],
 sym="σ = 5.67 × 10⁻⁸ W/(m²·K⁴), A = surface area, T = surface temperature, d = distance",
 how=["Use L = σ4πR²T⁴ for a star's luminosity.","Use b = L/(4πd²) to link brightness and distance.","Compare stars with ratios to cancel constants.","Place the star on the HR diagram."],
 test=[["Why does fusion need high temperature?","So nuclei move fast enough to overcome electric repulsion"],["Star A is twice as far as identical star B. Brightness ratio?","A appears 1/4 as bright"],["What two forces balance in a stable star?","Gravity inward, pressure outward"]])

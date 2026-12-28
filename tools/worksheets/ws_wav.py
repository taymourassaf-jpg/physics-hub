from wslib import *
def build():
    u=U('ib-c2',505);mc=u.mc;mn=u.mn;fr=u.fr
    mc("A wave transfers…","energy, without transferring matter",["matter, without transferring energy","both matter and energy","neither matter nor energy"],"The medium's particles oscillate about fixed positions; energy moves along the wave.",1)
    mc("What is the unit of frequency?","hertz (Hz)",["metre (m)","second (s)","metre per second (m/s)"],"1 Hz = one oscillation per second.",1)
    mc("Sound waves in air are…","longitudinal",["transverse","electromagnetic","stationary only"],"Air molecules oscillate back and forth along the direction the sound travels.",1)
    mc("The wavelength of a wave is…","the distance between two neighbouring crests",["the height of a crest","the time for one oscillation","the number of waves per second"],"Wavelength is one full cycle in space, e.g. crest to crest.",1)
    mc("The amplitude of a wave is…","the maximum displacement from the rest position",["the distance from crest to trough","the speed of the wave","the time for one wave"],"Amplitude is measured from the middle (rest) line to a crest.",1)
    mc("Light waves are…","transverse electromagnetic waves",["longitudinal mechanical waves","longitudinal electromagnetic waves","transverse sound waves"],"Light is an electromagnetic wave; its oscillations are perpendicular to its direction of travel.",1)
    mc("In the same medium, a sound with a higher frequency has…","a shorter wavelength",["a longer wavelength","a higher speed","a lower speed"],"The speed is set by the medium, and v = fλ, so larger f means smaller λ.",2)
    mc("Why can't sound travel through outer space?","There is no medium for the vibrations to pass through",["Space is too cold","Sound is too slow","Light blocks it"],"Sound is a mechanical wave and needs particles to vibrate.",2)
    mc("The pitch of a sound is determined mainly by its…","frequency",["amplitude","speed","wavelength in the ear"],"High frequency is heard as high pitch.",2)
    mc("A sound gets louder while its pitch stays the same. What has changed?","Its amplitude has increased",["Its frequency has increased","Its wavelength has decreased","Its speed has increased"],"Loudness depends on amplitude; pitch depends on frequency.",2)
    mc("During a storm you see lightning before you hear thunder because…","light travels much faster than sound",["thunder is made later than the lightning","sound travels faster than light","your eyes react faster than your ears"],"Light: 3 × 10⁸ m/s; sound in air: about 340 m/s.",2)
    mc("In a transverse wave on a rope, the rope's pieces move…","perpendicular to the direction the wave travels",["parallel to the direction the wave travels","in circles along the rope","along with the wave to the end"],"That is what 'transverse' means.",2)
    mc("A wave passes from one medium into another. Which quantity stays the same?","Frequency",["Speed","Wavelength","Direction always"],"The frequency is set by the source. Speed and wavelength change with the medium.",3)
    mc("If a wave's frequency is doubled, its period…","halves",["doubles","stays the same","quadruples"],"T = 1/f.",3)
    mc("An echo returns 2 s after a shout. The cliff is…","the distance sound travels in 1 s",["the distance sound travels in 2 s","the distance sound travels in 4 s","impossible to find"],"The sound goes there and back, so the one-way trip takes 1 s.",3)
    mc("On a guitar string vibrating in its fundamental mode, the two fixed ends are…","nodes",["antinodes","crests","the points of largest amplitude"],"Fixed ends cannot move, so they are nodes; the middle is an antinode.",3)
    mc("An ambulance with its siren on drives toward you. Compared with when it is still, the pitch you hear is…","higher",["lower","the same","silent"],"The Doppler effect: the waves are squeezed together, increasing the frequency you receive.",3)
    mc("Waves spread out most when passing through a gap that is…","about the same size as their wavelength",["much larger than their wavelength","completely closed","in a vacuum"],"Diffraction is strongest when the gap is comparable to the wavelength.",3)
    mc("Two identical waves meet crest to crest. The result is…","a wave with double the amplitude (constructive interference)",["no wave (destructive interference)","a wave with half the frequency","a wave that stops"],"Displacements add when waves overlap in phase.",2)
    mc("Which of these is a longitudinal wave?","A push–pull pulse along a slinky spring",["A ripple on a pond's surface","Light from a lamp","A wave shaken up and down along a rope"],"In a slinky push–pull wave, the coils move along the direction of travel.",2)
    for f,lam in [(50,2),(440,0.77),(5,0.3),(256,1.33)]:
        mn(f"A wave has a frequency of {f} Hz and a wavelength of {lam} m. What is its speed?",f*lam,[f/lam,lam/f,f+lam],"m/s",f"v = fλ = {f} × {lam} = {N(f*lam)} m/s.",2)
    for f in [170,680,85,1700]:
        mn(f"Sound travels at 340 m/s in air. What is the wavelength of a {f} Hz sound?",340/f,[f/340,340*f,f/34],"m",f"λ = v/f = 340/{f} = {N(340/f)} m.",2)
    for f in [50,0.5,200,4]:
        mn(f"A wave has a frequency of {f} Hz. What is its period?",1/f,[f,2/f,1/(2*f)],"s",f"T = 1/f = 1/{f} = {N(1/f)} s.",2)
    for t in [1.2,3,0.8,5]:
        mn(f"An echo from a cliff is heard {t} s after a clap. Sound travels at 340 m/s. How far away is the cliff?",340*t/2,[340*t,340/t,340*t/4],"m",f"The sound travels there and back: d = vt/2 = 340 × {t}/2 = {N(340*t/2)} m.",3)
    for T in [0.02,0.5,4,0.0025]:
        mn(f"One complete oscillation of a wave takes {T} s. What is its frequency?",1/T,[T,2/T,1/(2*T)],"Hz",f"f = 1/T = 1/{T} = {N(1/T)} Hz.",2)
    for f,lam in [(4,0.5),(12,0.25),(0.8,2.5),(30,0.06)]:
        fr(f"A water wave has a frequency of {f} Hz and a wavelength of {lam} m.",2,[n_("What is its speed?",f*lam,"m/s",f"v = fλ = {f} × {lam} = {N(f*lam)} m/s."),n_("What is its period?",1/f,"s",f"T = 1/f = 1/{f} = {N(1/f)} s.")])
    for f in [256,512,1000,128]:
        fr(f"A tuning fork produces sound at {f} Hz. Sound travels at 340 m/s in air and 1480 m/s in water.",2,[n_("What is the wavelength in air?",340/f,"m",f"λ = v/f = 340/{f} = {N(340/f)} m."),n_("What is the wavelength in water?",1480/f,"m",f"The frequency stays the same: λ = 1480/{f} = {N(1480/f)} m.")])
    for t in [0.6,1.5,2.4,4]:
        fr(f"A student claps near a tall wall and hears the echo {t} s later. Sound travels at 340 m/s.",3,[n_("How far away is the wall?",340*t/2,"m",f"d = vt/2 = 340 × {t}/2 = {N(340*t/2)} m."),x_("Why do we divide by 2?","The sound travels to the wall and back again, so in that time it covers twice the distance to the wall.")])
    for t in [3,5,8,1.5]:
        fr(f"You see a lightning flash and hear the thunder {t} s later. Sound travels at 340 m/s.",3,[n_("How far away was the lightning?",340*t,"m",f"d = vt = 340 × {t} = {N(340*t)} m."),x_("Why can we ignore the time the light takes to reach you?",f"Light travels about 3 × 10⁸ m/s, nearly a million times faster than sound, so it arrives in about a microsecond: tiny compared with {t} s.")])
    for L,v in [(0.65,260),(0.8,320),(1.2,180),(0.5,400)]:
        lam=2*L;f1=v/lam
        fr(f"A string {L} m long is fixed at both ends. Waves travel along it at {v} m/s.",3,[n_("What is the wavelength of its fundamental (first harmonic)?",lam,"m",f"Half a wavelength fits between the ends: λ = 2L = {N(lam)} m."),n_("What is the fundamental frequency?",f1,"Hz",f"f = v/λ = {v}/{N(lam)} = {N(f1)} Hz."),n_("What is the frequency of the second harmonic?",2*f1,"Hz",f"Harmonics are whole-number multiples: 2 × {N(f1)} = {N(2*f1)} Hz.")])
    for fM in [101.5,88.2,95.0,107.9]:
        f=fM*1e6
        fr(f"An FM radio station broadcasts at {fM} MHz. Radio waves travel at 3.0 × 10⁸ m/s.",2,[n_("What is the wavelength of the radio waves?",3e8/f,"m",f"λ = c/f = 3.0×10⁸ / {fM}×10⁶ = {N(3e8/f)} m.")])
    for v in [340,345,336,350]:
        rows='; '.join(f"f = {f} Hz, λ = {v/f:.3f} m" for f in (200,400,600,800))
        fr(f"Students measure the wavelength λ of sound at several frequencies f: {rows}.",4,[x_("What graph gives a straight line whose slope is the speed of sound?","Plot λ against 1/f. Since λ = v/f = v × (1/f), the graph is a straight line through the origin with slope v."),n_("Use the data to find the speed of sound.",v,"m/s",f"λ × f = {v} m/s for every row, so v = {v} m/s."),x_("The speed of sound measured on a hot day is higher than on a cold day. Explain why.","In warmer air the molecules move faster and pass the vibrations on more quickly, so sound travels faster (about 0.6 m/s more per °C).")])
    for n,t,d in [(10,5,0.4),(6,3,1.5),(20,4,0.15),(15,10,2)]:
        f=n/t
        fr(f"{n} crests pass a fixed point in {t} s. The crests are {d} m apart.",3,[n_("What is the frequency of the wave?",f,"Hz",f"f = number of waves ÷ time = {n}/{t} = {N(f)} Hz."),n_("What is the wave speed?",f*d,"m/s",f"v = fλ = {N(f)} × {d} = {N(f*d)} m/s.")])
    for q,ans in [("Describe the difference between transverse and longitudinal waves, with one example of each.","In transverse waves the oscillations are perpendicular to the direction of travel (light, waves on a rope); in longitudinal waves they are parallel to it (sound)."),
                  ("Define the frequency and the period of a wave.","Frequency is the number of complete waves passing a point each second (Hz). Period is the time for one complete wave (s). T = 1/f."),
                  ("Write the wave equation and say what each symbol means.","v = fλ: v is wave speed (m/s), f is frequency (Hz), λ is wavelength (m)."),
                  ("What are a compression and a rarefaction in a sound wave?","A compression is a region where the air particles are squeezed close together (high pressure); a rarefaction is where they are spread apart (low pressure).")]:
        fr("Answer in one or two sentences.",1,[x_(q,ans)])
    for t,v in [(0.8,1480),(2.4,1500),(0.2,1480),(5,1520)]:
        fr(f"A ship's sonar sends a sound pulse straight down. The echo from the sea floor returns {t} s later. Sound travels at {v} m/s in sea water.",4,[n_("How deep is the sea?",v*t/2,"m",f"d = vt/2 = {v} × {t}/2 = {N(v*t/2)} m."),x_("Why does sonar use ultrasound (high-frequency sound) rather than audible sound?","Higher frequency means shorter wavelength, which shows smaller details and spreads out (diffracts) less, so the pulse stays narrow and the echo is sharper. It also doesn't disturb people on board.")])
    return u.out()

from wslib import *
def build():
    u=U('ap-u4',404);mc=u.mc;mn=u.mn;fr=u.fr
    mc("What is the SI unit of momentum?","kg·m/s",["kg·m/s²","N/s","J"],"p = mv: kg × m/s.",1)
    mc("Momentum is a vector. Its direction is…","the same as the object's velocity",["the same as its acceleration","always forward","always downward"],"p = mv, and m is a positive scalar.",1)
    mc("Impulse is equal to…","the change in momentum",["the change in kinetic energy","mass × acceleration","force × distance"],"J = F_net·Δt = Δp.",1)
    mc("The total momentum of a system is conserved when…","no net external force acts on it",["the collision is elastic","the objects stick together","the objects are moving slowly"],"Internal forces cancel in pairs (third law), so only external forces can change the total momentum.",1)
    mc("In an elastic collision…","both momentum and kinetic energy are conserved",["only kinetic energy is conserved","momentum is not conserved","the objects stick together"],"Elastic means no kinetic energy is lost; momentum is conserved in every isolated collision.",1)
    mc("Impulse can be calculated as…","average force × contact time",["force × distance","mass × acceleration","½ × mass × speed²"],"J = F·Δt (the area under a force–time graph).",1)
    mc("Why do airbags reduce injuries in a crash?","They increase the stopping time, so the force on the person is smaller",["They reduce the person's change in momentum","They increase the stopping force","They stop the car faster"],"Δp is fixed by the crash. F = Δp/Δt, so a longer Δt gives a smaller force.",2)
    mc("Two skaters at rest push off each other. Afterwards their momenta are…","equal in size and opposite in direction",["both zero","equal and in the same direction","unequal: the heavier one has more"],"Total momentum was zero before, so it must still be zero.",2)
    mc("A truck and a car move at the same speed. The truck has the larger mass, so it has…","more momentum",["less momentum","the same momentum","no momentum"],"p = mv.",2)
    mc("A ball hits a wall. In which case is the impulse on the ball largest?","It bounces straight back at the same speed",["It sticks to the wall","It bounces back at half speed","It passes straight through"],"Bouncing back reverses the momentum, so Δp = 2mv, the largest change.",2)
    mc("When a rifle fires, it recoils backward because…","the bullet and rifle get equal and opposite momentum",["the bullet pushes air backward","the rifle is heavier than the bullet","the explosion has no momentum"],"Before firing the total momentum is zero, so the rifle's backward momentum equals the bullet's forward momentum.",2)
    mc("Catching a water balloon by moving your hands backward with it helps because…","it increases the time to stop it, so the force is smaller",["it reduces the balloon's momentum before you touch it","it increases the impulse","it reduces the balloon's mass"],"Same Δp, longer Δt, smaller F.",2)
    mc("Two objects collide and stick together. Compared with before, the total kinetic energy afterwards is…","less",["greater","the same","always zero"],"A perfectly inelastic collision conserves momentum but some kinetic energy becomes thermal energy, sound and deformation.",3)
    mc("Two objects have the same kinetic energy, but A has four times B's mass. A's momentum is…","twice B's",["four times B's","the same as B's","half of B's"],"p = √(2mK). Four times the mass with the same K gives √4 = 2 times the momentum.",3)
    mc("A rocket in deep space speeds up by…","pushing exhaust gas backward, which pushes the rocket forward",["pushing against the air","pushing against nearby planets","losing mass only"],"The exhaust gains backward momentum, so the rocket gains equal forward momentum.",3)
    mc("Ball A hits identical ball B, which is at rest, in a head-on elastic collision. Afterwards…","A stops and B moves off with A's original velocity",["both move together at half speed","A bounces back at its original speed","both stop"],"For equal masses in an elastic head-on collision, the velocities are exchanged.",3)
    mc("A skater standing still on ice throws a heavy ball forward. The skater…","slides backward",["stays still","slides forward","spins around only"],"The total momentum stays zero, so the skater must move backward.",3)
    mc("A 2 kg cart moving at 3 m/s hits a 1 kg cart at rest and they stick. Which is true about the moment after impact?","The combined carts move at 2 m/s",["They move at 3 m/s","They move at 1.5 m/s","They stop"],"2 × 3 = (2 + 1)v, so v = 2 m/s.",3)
    mc("A ball falls and speeds up. Is the ball's momentum conserved?","No: an external force (gravity) acts on it",["Yes, momentum is always conserved","Yes, because its mass does not change","No, because it has no velocity"],"Momentum of a system is only conserved when no net external force acts. For ball + Earth together, it is.",3)
    mc("Two identical carts move toward each other at the same speed and stick together. Afterwards they…","stop",["move at double speed","move at the original speed","bounce apart"],"The momenta are equal and opposite, so the total is zero, and it stays zero.",2)
    for m,v in [(0.16,25),(1500,20),(60,5),(0.005,400)]:
        mn(f"What is the momentum of a {m} kg object moving at {v} m/s?",m*v,[0.5*m*v*v,m/v,m*v*v],"kg·m/s",f"p = mv = {m} × {v} = {N(m*v)} kg·m/s.",2)
    for F,t in [(200,0.05),(3000,0.2),(45,1.5),(1200,0.01)]:
        mn(f"A {F} N average force acts for {t} s. What impulse does it give?",F*t,[F/t,0.5*F*t,F*t*t],"N·s",f"J = FΔt = {F} × {t} = {N(F*t)} N·s.",2)
    for m,v1,v2 in [(2,3,7),(0.5,10,-4),(1000,25,10),(0.2,6,-6)]:
        mn(f"A {m} kg object's velocity changes from {v1} m/s to {v2} m/s. What is the size of its change in momentum?",abs(m*(v2-v1)),[m*abs(abs(v2)-v1),m*abs(v2),m*v1+0.5*m*abs(v2)],"kg·m/s",f"Δp = m(v − vᵢ) = {m}({v2} − {v1}) = {N(m*(v2-v1))} kg·m/s; size {N(abs(m*(v2-v1)))} kg·m/s.",2)
    for m1,v1,m2 in [(2,6,1),(1000,15,500),(3,4,5),(60,8,40)]:
        vf=m1*v1/(m1+m2)
        mn(f"A {m1} kg object moving at {v1} m/s hits a {m2} kg object at rest and they stick together. What is their speed afterwards?",vf,[v1/2,m1*v1/m2,v1],"m/s",f"{m1} × {v1} = ({m1} + {m2})v, v = {N(vf)} m/s.",3)
    for M,m,v in [(4,0.01,400),(2000,10,200),(80,2,6),(1.2,0.008,300)]:
        mn(f"A {M} kg launcher at rest fires a {m} kg object forward at {v} m/s. How fast does the launcher recoil?",m*v/M,[v,M*v/m,m*v],"m/s",f"0 = m v − M V, V = {m} × {v}/{M} = {N(m*v/M)} m/s backward.",3)
    for m,v,t in [(0.06,40,0.004),(70,15,0.1),(1200,25,0.5),(0.45,20,0.02)]:
        fr(f"A {m} kg object moving at {v} m/s is brought to rest in {t} s.",2,[n_("What is its momentum before it stops?",m*v,"kg·m/s",f"p = mv = {m} × {v} = {N(m*v)} kg·m/s."),n_("What average force stops it?",m*v/t,"N",f"F = Δp/Δt = {N(m*v)}/{t} = {N(m*v/t)} N.")])
    for F,t,m in [(500,0.02,0.4),(80,0.5,5),(1500,0.1,30),(30,2,6)]:
        fr(f"A force of {F} N acts for {t} s on a {m} kg object that starts at rest.",2,[n_("What impulse does the force give?",F*t,"N·s",f"J = FΔt = {F} × {t} = {N(F*t)} N·s."),n_("How fast is the object moving afterwards?",F*t/m,"m/s",f"J = mv, so v = {N(F*t)}/{m} = {N(F*t/m)} m/s.")])
    for m1,v1,m2,v2 in [(3,4,1,0),(1200,20,800,5),(5,6,3,-2),(0.5,8,1.5,0)]:
        vf=(m1*v1+m2*v2)/(m1+m2);KL=0.5*m1*v1*v1+0.5*m2*v2*v2-0.5*(m1+m2)*vf*vf
        fr(f"A {m1} kg cart moving at {v1} m/s collides with a {m2} kg cart moving at {v2} m/s (positive is the same direction). They stick together.",3,[n_("What is their velocity just after the collision?",vf,"m/s",f"({m1})({v1}) + ({m2})({v2}) = ({m1+m2})v, v = {N(vf)} m/s."),n_("How much kinetic energy is lost?",KL,"J",f"K before = {N(0.5*m1*v1*v1+0.5*m2*v2*v2)} J, K after = {N(0.5*(m1+m2)*vf*vf)} J, lost {N(KL)} J.")])
    for M,m,v in [(500,5,120),(3,0.02,350),(1500,25,80),(60,0.4,15)]:
        V=m*v/M
        fr(f"A {M} kg cannon, initially at rest on frictionless wheels, fires a {m} kg ball forward at {v} m/s.",3,[n_("What is the cannon's recoil speed?",V,"m/s",f"Total momentum stays zero: {M}V = {m} × {v}, V = {N(V)} m/s."),x_("The ball and cannon have equal and opposite momenta. Do they have equal kinetic energies? Explain.","No. K = p²/(2m); with equal momenta, the much lighter ball has far more kinetic energy. The explosion's energy goes mainly to the ball.")])
    for m,v1,v2,t in [(0.5,8,6,0.02),(0.06,30,20,0.005),(0.2,12,12,0.01),(0.4,10,4,0.05)]:
        dp=m*(v1+v2)
        fr(f"A {m} kg ball hits a wall at {v1} m/s and bounces straight back at {v2} m/s. It is in contact with the wall for {t} s.",3,[n_("What is the size of the ball's change in momentum?",dp,"kg·m/s",f"Taking the incoming direction as positive: Δp = {m}(−{v2} − {v1}), size {N(dp)} kg·m/s."),n_("What average force does the wall exert on the ball?",dp/t,"N",f"F = Δp/Δt = {N(dp)}/{t} = {N(dp/t)} N, away from the wall.")])
    for m1,m2,v in [(2,1,6),(1,3,8),(4,1,5),(1,1,10)]:
        v1f=(m1-m2)/(m1+m2)*v;v2f=2*m1/(m1+m2)*v
        fr(f"A {m1} kg ball moving at {v} m/s has a head-on elastic collision with a {m2} kg ball at rest.",3,[n_(f"What is the velocity of the {m2} kg ball afterwards?",v2f,"m/s",f"For an elastic collision with the target at rest: v₂ = 2m₁v/(m₁ + m₂) = {N(v2f)} m/s."),n_(f"What is the velocity of the {m1} kg ball afterwards? (negative means it bounces back)",v1f,"m/s",f"v₁ = (m₁ − m₂)v/(m₁ + m₂) = {N(v1f)} m/s. Check: momentum {m1*v} before = {N(m1*v1f+m2*v2f)} after.")])
    for (mA,vA,mB,vAf,vBf) in [(0.5,0.6,0.5,0.0,0.58),(1.0,0.8,0.5,0.27,1.05),(0.5,1.0,1.0,-0.32,0.64),(1.5,0.4,0.5,0.2,0.62)]:
        pb=mA*vA;pa=mA*vAf+mB*vBf
        fr(f"In a lab, cart A ({mA} kg) moving at {vA} m/s hits cart B ({mB} kg) at rest. Motion sensors show A moving at {vAf} m/s and B at {vBf} m/s afterwards.",4,[n_("What is the total momentum before the collision?",pb,"kg·m/s",f"p = {mA} × {vA} = {N(pb)} kg·m/s."),n_("What is the total momentum after the collision?",pa,"kg·m/s",f"p = {mA}({vAf}) + {mB}({vBf}) = {N(pa)} kg·m/s."),x_("Do the results support conservation of momentum? Suggest why the values differ slightly.",f"Yes, before and after agree within about {N(abs(pa-pb)/pb*100,2)}%. Small differences come from friction on the track and uncertainty in the sensor readings.")])
    for M,m1,v1 in [(5,2,6),(12,4,9),(3,1,15),(10,7,3)]:
        m2=M-m1
        fr(f"A {M} kg object at rest explodes into two pieces. A {m1} kg piece flies east at {v1} m/s.",2,[n_("What is the speed of the other piece?",m1*v1/m2,"m/s",f"The other piece has mass {m2} kg. 0 = {m1}×{v1} − {m2}v, v = {N(m1*v1/m2)} m/s, toward the west.")])
    for q,ans in [("Define momentum and state its unit.","Momentum is mass × velocity (p = mv), a vector in the direction of motion, measured in kg·m/s."),
                  ("State the law of conservation of momentum.","In a closed system with no net external force, the total momentum before an interaction equals the total momentum after."),
                  ("What is the difference between an elastic and an inelastic collision?","Both conserve momentum. In an elastic collision kinetic energy is also conserved; in an inelastic one some kinetic energy is transferred to other forms such as thermal energy and sound."),
                  ("What is impulse, and how is it related to momentum?","Impulse is force × time (FΔt), measured in N·s. It equals the change in momentum of the object.")]:
        fr("Answer in one or two sentences.",1,[x_(q,ans)])
    for m,v,t1,t2 in [(0.06,4.4,0.002,0.05),(0.07,5,0.003,0.08),(0.05,6.3,0.002,0.1),(0.06,3.1,0.004,0.06)]:
        fr(f"In an egg-drop challenge, a {m} kg egg hits the ground at {v} m/s.",4,[n_(f"If it stops in {t1} s on a hard floor, what average force acts on it?",m*v/t1,"N",f"F = mv/Δt = {m} × {v}/{t1} = {N(m*v/t1)} N."),n_(f"If a foam pad makes it stop in {t2} s instead, what is the average force?",m*v/t2,"N",f"F = {N(m*v)}/{t2} = {N(m*v/t2)} N."),x_("Use these answers to explain how to design a container that protects the egg.","The change in momentum is the same either way. A soft, squashable container (foam, crumple zones, a parachute to lower the speed) makes the stopping time longer, so the force on the egg is much smaller.")])
    return u.out()

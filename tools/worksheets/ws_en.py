from wslib import *
def build():
    u=U('ap-u3',303);mc=u.mc;mn=u.mn;fr=u.fr
    mc("What is the SI unit of energy?","joule (J)",["watt (W)","newton (N)","kilogram (kg)"],"Energy and work are measured in joules: 1 J = 1 N·m.",1)
    mc("Kinetic energy depends on…","mass and the square of speed",["mass and height","speed only","force and distance"],"K = ½mv².",1)
    mc("A force does no work on an object when the force is…","perpendicular to the object's displacement",["parallel to the displacement","very large","constant"],"W = Fd cos θ; cos 90° = 0.",1)
    mc("Power is…","the rate at which work is done",["the total work done","force times distance","energy times time"],"P = W/t, measured in watts (J/s).",1)
    mc("Gravitational potential energy near Earth depends on…","mass, g and height",["speed and mass","height only","mass only"],"U = mgh.",1)
    mc("In a closed system with no friction, the total mechanical energy…","stays constant",["always increases","always decreases","becomes zero"],"Energy is conserved: it only changes form between kinetic and potential.",1)
    mc("If a car's speed doubles, its kinetic energy…","becomes four times as large",["doubles","stays the same","halves"],"K ∝ v², so 2² = 4.",2)
    mc("You carry a heavy box across a level room at constant speed. The work done by your upward holding force on the box is…","zero",["positive","negative","equal to the box's weight"],"Your force is upward but the displacement is horizontal: θ = 90°, W = 0.",2)
    mc("As a dropped ball falls (no air resistance), its…","potential energy turns into kinetic energy",["kinetic energy turns into potential energy","total energy increases","mass decreases"],"It loses height and gains speed; the total stays constant.",2)
    mc("A box slides to a stop on a rough floor. Its kinetic energy has mostly become…","thermal energy (heating)",["potential energy","chemical energy","nothing: it was destroyed"],"Friction transfers the energy to internal (thermal) energy of the box and floor. Energy is not destroyed.",2)
    mc("Two frictionless slides start at the same height: one is steep and one is gentle. A child starting from rest reaches the bottom of each with…","the same speed",["more speed on the steep slide","more speed on the gentle slide","zero speed on the gentle slide"],"mgh = ½mv²: v = √(2gh) depends only on the height drop.",2)
    mc("A crate is lifted to twice the height. Its gain in gravitational potential energy is…","twice as large",["four times as large","the same","half as large"],"U = mgh is proportional to h.",2)
    mc("A roller coaster car starts from rest at the top of a frictionless track. Its speed at a lower point depends on…","only the height it has dropped",["its mass","the shape of the track","the number of passengers"],"½mv² = mgΔh, mass cancels: v = √(2gΔh).",3)
    mc("A spring is compressed twice as far. The energy stored in it is…","four times as large",["twice as large","the same","half as large"],"U = ½kx² ∝ x².",3)
    mc("Two students climb the same stairs. One runs up in 10 s, the other walks up in 30 s. They have equal mass. Which is true?","They do the same work, but the runner has three times the power",["The runner does more work","The walker does more work","They have the same power"],"Work = mgh is the same. P = W/t, so a third of the time means three times the power.",3)
    mc("A motor uses 500 J of electrical energy to lift a load, giving it 350 J of potential energy. Its efficiency is…","70%",["35%","143%","50%"],"Efficiency = useful output / input = 350/500 = 0.70.",3)
    mc("A pendulum is released from rest at height h above its lowest point. Ignoring air resistance, its speed at the bottom is…","√(2gh)",["2gh","gh","√(gh/2)"],"mgh = ½mv² gives v = √(2gh).",3)
    mc("A ball is thrown upward. Ignoring air resistance, when it returns to the thrower's hand its speed is…","the same as its launch speed",["greater than its launch speed","less than its launch speed","zero"],"It is back at the same height, so its potential energy is the same and its kinetic energy (and speed) must be too.",3)
    mc("Which situation involves negative work done on the object?","Brakes slowing a moving car",["Lifting a box upward","A rocket engine speeding a rocket up","A spring pushing a ball forward"],"The braking force is opposite to the displacement (θ = 180°), so W < 0 and the kinetic energy falls.",3)
    mc("A 60 W and a 100 W lamp are each switched on for one hour. Which is true?","The 100 W lamp transfers more energy",["The 60 W lamp transfers more energy","They transfer the same energy","Power does not affect energy"],"E = Pt: 100 W × 3600 s > 60 W × 3600 s.",2)
    for m,v in [(2,3),(1200,20),(0.15,40),(70,6)]:
        mn(f"What is the kinetic energy of a {m} kg object moving at {v} m/s?",0.5*m*v*v,[m*v*v,0.5*m*v,m*v],"J",f"K = ½mv² = ½ × {m} × {v}² = {N(0.5*m*v*v)} J.",2)
    for m,h in [(5,3),(60,12),(0.5,20),(1000,25)]:
        mn(f"A {m} kg object is lifted {h} m. How much gravitational potential energy does it gain? (g = 9.8 m/s²)",m*g*h,[m*h,m*g,0.5*m*g*h],"J",f"ΔU = mgh = {m} × 9.8 × {h} = {N(m*g*h)} J.",2)
    for F,d in [(40,5),(250,12),(15,0.8),(600,30)]:
        mn(f"A {F} N force pushes a box {d} m in the direction of the force. How much work does it do?",F*d,[F/d,0.5*F*d,F+d],"J",f"W = Fd = {F} × {d} = {N(F*d)} J.",2)
    for W,t in [(1200,4),(9000,30),(500,2.5),(72000,60)]:
        mn(f"A machine does {W} J of work in {t} s. What is its power output?",W/t,[W*t,t/W*1000,W/(2*t)],"W",f"P = W/t = {W}/{t} = {N(W/t)} W.",2)
    for h in [1.8,5,12,0.45]:
        mn(f"An object falls from rest through {h} m with no air resistance. How fast is it moving? (g = 9.8 m/s²)",sqrt(2*g*h),[2*g*h,g*h,sqrt(g*h)],"m/s",f"mgh = ½mv², v = √(2gh) = √(2 × 9.8 × {h}) = {N(sqrt(2*g*h))} m/s.",3)
    for m,v in [(4,5),(1500,12),(0.06,30),(80,8)]:
        K=0.5*m*v*v
        fr(f"A {m} kg object moves at {v} m/s.",2,[n_("What is its kinetic energy?",K,"J",f"K = ½ × {m} × {v}² = {N(K)} J."),n_("Its kinetic energy is then doubled. What is its new speed?",v*sqrt(2),"m/s",f"K ∝ v², so v becomes √2 times larger: {v} × 1.414 = {N(v*sqrt(2))} m/s.")])
    for m,h,t in [(20,1.5,2),(250,8,40),(65,3.2,4),(500,20,25)]:
        fr(f"A {m} kg load is raised {h} m at constant speed in {t} s.",2,[n_("How much work is done against gravity?",m*g*h,"J",f"W = mgh = {m} × 9.8 × {h} = {N(m*g*h)} J."),n_("What power is needed?",m*g*h/t,"W",f"P = W/t = {N(m*g*h)}/{t} = {N(m*g*h/t)} W.")])
    for h1,h2 in [(40,15),(60,25),(30,10),(55,5)]:
        fr(f"A roller coaster car starts from rest at the top of a {h1} m hill on a track with negligible friction.",3,[n_(f"How fast is it moving at a point {h2} m above the ground?",sqrt(2*g*(h1-h2)),"m/s",f"½mv² = mg(h₁ − h₂), v = √(2 × 9.8 × {h1-h2}) = {N(sqrt(2*g*(h1-h2)))} m/s."),n_("How fast is it moving at ground level?",sqrt(2*g*h1),"m/s",f"v = √(2 × 9.8 × {h1}) = {N(sqrt(2*g*h1))} m/s."),x_("Would a heavier car be faster at ground level? Explain.","No. Both ½mv² and mgh are proportional to m, so the mass cancels and the speed is the same.")])
    for m,h,v in [(2,3,6),(10,5,8),(0.5,2,5),(30,4,7)]:
        U0=m*g*h;K=0.5*m*v*v
        fr(f"A {m} kg block slides from rest down a rough ramp {h} m high and reaches the bottom at {v} m/s.",3,[n_("How much gravitational potential energy does it lose?",U0,"J",f"ΔU = mgh = {m} × 9.8 × {h} = {N(U0)} J."),n_("How much kinetic energy does it have at the bottom?",K,"J",f"K = ½ × {m} × {v}² = {N(K)} J."),n_("How much energy was transferred to thermal energy by friction?",U0-K,"J",f"{N(U0)} − {N(K)} = {N(U0-K)} J.")])
    for k,x,m in [(400,0.1,0.2),(800,0.05,0.1),(150,0.2,0.5),(1000,0.08,0.4)]:
        E=0.5*k*x*x
        fr(f"A spring (k = {k} N/m) is compressed {x} m and launches a {m} kg ball along a smooth, level surface.",3,[n_("How much elastic potential energy is stored in the spring?",E,"J",f"U = ½kx² = ½ × {k} × {x}² = {N(E)} J."),n_("How fast does the ball leave the spring?",sqrt(2*E/m),"m/s",f"½mv² = {N(E)}, v = √(2 × {N(E)}/{m}) = {N(sqrt(2*E/m))} m/s."),x_("If the compression were doubled, what would happen to the launch speed? Explain.","It would double. The energy would be four times larger (U ∝ x²), and since K ∝ v², four times the energy gives twice the speed.")])
    for F,th,d in [(50,30,10),(120,25,8),(30,40,15),(200,20,5)]:
        W=F*d*cos(radians(th))
        fr(f"A child pulls a sled {d} m along level snow with a rope. The tension is {F} N and the rope is at {th}° above the horizontal.",2,[n_("How much work does the rope do on the sled?",W,"J",f"W = Fd cos θ = {F} × {d} × cos {th}° = {N(W)} J."),x_("Why is the work less than F × d?","Only the part of the force along the direction of motion (F cos θ) does work. The upward part of the pull is perpendicular to the displacement and does no work.")])
    for gtrue in [9.8,9.8,9.8,9.8][:1]+[9.6,9.4,9.7]:
        rows='; '.join(f"h = {h:.2f} m, v = {sqrt(2*gtrue*h):.2f} m/s" for h in (0.2,0.4,0.6,0.8))
        fr(f"Students drop a ball from different heights h and use a light gate to measure its speed v just before it lands: {rows}.",4,[x_("Which graph should they plot to get a straight line, and why?","Plot v² against h. From mgh = ½mv², v² = 2gh, so v² is proportional to h with slope 2g."),n_("Use the data to find the value of g they measured.",gtrue,"m/s²",f"v²/h ≈ {N(2*gtrue)} m/s² for each row, which is 2g, so g ≈ {N(gtrue)} m/s²."),x_("Their value is a little less than 9.8 m/s². Suggest a reason.","Air resistance takes some energy from the ball, so it lands a little slower than predicted, giving a smaller value of g.")])
    for m,h,E,t in [(50,6,4000,10),(120,4,6000,15),(20,15,4500,6),(200,3,9000,20)]:
        Wu=m*g*h
        fr(f"An electric motor lifts a {m} kg load through {h} m in {t} s. It uses {E} J of electrical energy.",3,[n_("How much useful work does it do?",Wu,"J",f"W = mgh = {m} × 9.8 × {h} = {N(Wu)} J."),n_("What is the motor's efficiency, as a percentage?",100*Wu/E,"%",f"Efficiency = {N(Wu)}/{E} × 100 = {N(100*Wu/E)}%."),n_("What is its useful power output?",Wu/t,"W",f"P = {N(Wu)}/{t} = {N(Wu/t)} W.")])
    for q,ans in [("State the principle of conservation of energy.","Energy cannot be created or destroyed; it can only be transferred or changed from one form to another, so the total energy of a closed system stays constant."),
                  ("Define work in physics.","Work is done when a force moves an object: W = Fd cos θ, the force times the displacement in the direction of the force. It is measured in joules."),
                  ("What is meant by the efficiency of a machine?","The fraction (or percentage) of the input energy that is transferred to useful output: efficiency = useful energy out ÷ total energy in."),
                  ("Give two examples of energy stores and one way energy is transferred between them.","For example, kinetic and gravitational potential (also elastic, thermal, chemical). Energy is transferred by doing work (a force moving an object), by heating, or by electric current.")]:
        fr("Answer in one or two sentences.",1,[x_(q,ans)])
    for m,v,F in [(1000,20,5000),(1500,15,6000),(800,25,4000),(1200,30,9000)]:
        K=0.5*m*v*v
        fr(f"A {m} kg car travelling at {v} m/s brakes. The total braking force is {F} N.",4,[n_("What is the car's kinetic energy before braking?",K,"J",f"K = ½ × {m} × {v}² = {N(K)} J."),n_("Use the work–energy idea to find the braking distance.",K/F,"m",f"The brakes do work F·d = K: d = {N(K)}/{F} = {N(K/F)} m."),x_("A road-safety poster says 'twice the speed, four times the stopping distance'. Use your answers to explain whether this is right.","It is right for the braking distance: K ∝ v², so doubling speed gives four times the energy, and with the same braking force the distance d = K/F is four times as long. (Reaction distance only doubles.)")])
    return u.out()

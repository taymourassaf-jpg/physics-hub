from wslib import *
def build():
    u=U('kinematics',101);mc=u.mc;mn=u.mn;fr=u.fr
    # ---- MCQ concepts
    mc("Which of these quantities is a vector?","Displacement",["Distance","Speed","Time"],"A vector has size and direction. Displacement says how far and which way; distance, speed and time have size only.",1)
    mc("What is the SI unit of acceleration?","m/s²",["m/s","m²/s","s/m²"],"Acceleration is change in velocity (m/s) per second, so m/s per s = m/s².",1)
    mc("The slope of a position–time graph gives the object's…","velocity",["acceleration","displacement","distance travelled"],"Slope = Δx/Δt, which is velocity.",1)
    mc("The area under a velocity–time graph gives the object's…","displacement",["acceleration","average speed","final velocity"],"Area = velocity × time, which is displacement.",1)
    mc("With no air resistance, the acceleration of a falling object near Earth is…","9.8 m/s² downward, whatever its mass",["zero","bigger for heavier objects","increasing as it falls"],"In free fall every object has the same acceleration g = 9.8 m/s² downward.",1)
    mc("Average speed is defined as…","total distance ÷ total time",["total displacement ÷ total time","change in velocity ÷ time","distance × time"],"Speed uses distance; velocity uses displacement.",1)
    mc("A velocity–time graph is a horizontal line above the time axis. The object is…","moving at constant velocity",["at rest","speeding up steadily","slowing down steadily"],"A flat v–t line means velocity does not change: zero acceleration, but still moving.",2)
    mc("A ball is thrown straight up. At its highest point…","its velocity is zero and its acceleration is 9.8 m/s² downward",["its velocity and acceleration are both zero","its velocity is 9.8 m/s and its acceleration is zero","its acceleration changes direction"],"Gravity never switches off, so a = 9.8 m/s² down all the way; the velocity is momentarily zero at the top.",2)
    mc("A runner completes one full 400 m lap and stops where she started. Her displacement is…","0 m",["400 m","200 m","127 m"],"Displacement is the change in position. Start and finish are the same place, so it is zero.",2)
    mc("Which velocity–time graph shows an object moving in the positive direction while slowing down?","A line above the axis sloping down toward it",["A line below the axis sloping down","A horizontal line above the axis","A line above the axis sloping upward"],"Positive v means above the axis; slowing down means the size of v falls toward zero.",2)
    mc("A car moving east has an acceleration pointing west. The car is…","slowing down",["speeding up","turning north","moving at constant speed"],"When acceleration is opposite to velocity, the speed decreases.",2)
    mc("A position–time graph curves upward, getting steeper with time. The object is…","speeding up",["slowing down","moving at constant velocity","at rest"],"A steeper slope means a larger velocity, so the speed is increasing.",2)
    mc("A 1 kg ball and a 5 kg ball are dropped together from the same height with no air resistance. Which lands first?","They land at the same time",["The 5 kg ball","The 1 kg ball","It depends on the height"],"Both have the same acceleration g, start from rest and fall the same distance, so they take the same time.",2)
    mc("Average velocity and average speed have different sizes when the object…","changes direction",["moves very fast","speeds up","moves in one straight line in one direction"],"If it turns back, distance is larger than displacement, so speed > |velocity|.",2)
    mc("Ball A is dropped from rest. Ball B is thrown straight down at 5 m/s from the same height at the same moment. Ignoring air resistance, which is true?","B lands first, and both have the same acceleration",["They land together","A lands first","B has a larger acceleration"],"Both accelerate at g, but B starts with a head start in speed, so it covers the distance sooner.",3)
    mc("A car's speed is doubled. With the same braking acceleration, its braking distance…","becomes four times as long",["doubles","stays the same","halves"],"From v² = vᵢ² + 2aΔx with v = 0, Δx = vᵢ²/(2a), so Δx ∝ vᵢ². Doubling vᵢ gives 4×.",3)
    mc("An object starts from rest with constant acceleration and moves 2 m in the first second. How far does it move in the first 3 s?","18 m",["6 m","9 m","12 m"],"Δx = ½at² ∝ t². Three times the time gives 3² = 9 times the distance: 9 × 2 = 18 m.",3)
    mc("An object's velocity changes steadily from +6 m/s to −6 m/s over 4 s. Which statement is true?","It turns around after 2 s and its displacement over the 4 s is zero",["Its displacement over the 4 s is 24 m","Its acceleration is zero at t = 2 s","It never stops"],"The v–t line crosses zero at 2 s (turnaround). The areas above and below the axis are equal, so net displacement is 0. Acceleration is −3 m/s² throughout.",3)
    mc("A ball thrown straight up returns to the thrower's hand 2.0 s later. What was its launch speed?","9.8 m/s",["19.6 m/s","4.9 m/s","2.0 m/s"],"By symmetry it rises for 1.0 s. At the top v = 0, so vᵢ = g t = 9.8 × 1.0 = 9.8 m/s.",3)
    mc("Train P goes from 20 m/s to 30 m/s in 5 s. Car Q goes from 0 to 8 m/s in 2 s. Which has the larger acceleration?","Car Q",["Train P","They are equal","You can't tell without the distances"],"a = Δv/t: P: 10/5 = 2 m/s². Q: 8/2 = 4 m/s².",3)
    # ---- MCQ numeric
    for vi,v,t in [(0,24,6),(5,20,3),(12,30,4.5),(30,0,5)]:
        a=(v-vi)/t
        mn(f"A car's velocity changes from {vi} m/s to {v} m/s in {t} s. What is its acceleration?",a,[(v+vi)/t,v/t if vi else a*t,-a],"m/s²",f"a = (v − vᵢ)/t = ({v} − {vi})/{t} = {N(a)} m/s².",2)
    for vi,a,t in [(0,3,5),(4,2,6),(10,1.5,8),(25,-4,5)]:
        v=vi+a*t
        mn(f"An object moving at {vi} m/s has a constant acceleration of {a} m/s² for {t} s. What is its final velocity?",v,[a*t,vi+a*t*t,vi-a*t],"m/s",f"v = vᵢ + at = {vi} + ({a})({t}) = {N(v)} m/s.",2)
    for vi,a,t in [(0,2,4),(3,1,6),(0,0.5,10),(6,2,3)]:
        d=vi*t+0.5*a*t*t
        mn(f"Starting at {vi} m/s, a cart accelerates at {a} m/s² for {t} s. How far does it travel?",d,[vi*t+a*t*t,0.5*a*t if vi==0 else vi*t,(vi+a*t)*t],"m",f"Δx = vᵢt + ½at² = {vi}×{t} + ½×{a}×{t}² = {N(d)} m.",2)
    for vi,a,dx in [(0,4,50),(10,2,24),(0,9.8,20),(20,-5,30)]:
        v=sqrt(vi*vi+2*a*dx)
        mn(f"An object with initial velocity {vi} m/s accelerates at {a} m/s² over {dx} m. What is its final speed?",v,[vi*vi+2*a*dx,sqrt(2*abs(a)*dx)+vi if vi else a*dx/2,vi+a*dx/10],"m/s",f"v² = vᵢ² + 2aΔx = {vi}² + 2({a})({dx}) = {N(vi*vi+2*a*dx)}, so v = {N(v)} m/s.",2)
    for h in [5,20,45,80]:
        t=sqrt(2*h/g)
        mn(f"A stone is dropped from rest off a {h} m high ledge. How long does it take to reach the ground? (g = 9.8 m/s², ignore air resistance)",t,[h/g,2*h/g,sqrt(h/g)],"s",f"h = ½gt², so t = √(2h/g) = √(2×{h}/9.8) = {N(t)} s.",2)
    # ---- FRQ
    for vi,v,t in [(0,27,9),(4,22,6),(10,34,8),(0,15,2.5)]:
        a=(v-vi)/t;d=(vi+v)/2*t
        fr(f"A motorbike speeds up steadily from {vi} m/s to {v} m/s in {t} s.",2,[n_("What is its acceleration?",a,"m/s²",f"a = (v − vᵢ)/t = ({v} − {vi})/{t} = {N(a)} m/s²."),n_("How far does it travel in this time?",d,"m",f"Δx = ½(vᵢ + v)t = ½({vi} + {v})({t}) = {N(d)} m.")])
    for h in [12,30,61,100]:
        t=sqrt(2*h/g);v=g*t
        fr(f"A ball is dropped from rest from a height of {h} m. Ignore air resistance.",2,[n_("How long does it take to hit the ground?",t,"s",f"h = ½gt², t = √(2×{h}/9.8) = {N(t)} s."),n_("How fast is it moving just before it lands?",v,"m/s",f"v = gt = 9.8 × {N(t)} = {N(v)} m/s (or v = √(2gh)).")])
    for v0 in [8,12,15,20]:
        H=v0*v0/(2*g);tt=v0/g
        fr(f"A ball is thrown straight up at {v0} m/s. Ignore air resistance.",3,[n_("What maximum height above the launch point does it reach?",H,"m",f"At the top v = 0: 0 = vᵢ² − 2gH, H = {v0}²/(2×9.8) = {N(H)} m."),n_("How long does it take to reach the top?",tt,"s",f"0 = vᵢ − gt, t = {v0}/9.8 = {N(tt)} s."),x_("Describe the ball's velocity and acceleration at the highest point.","Velocity is zero for an instant; acceleration is still 9.8 m/s² downward, because gravity still acts. That is why it starts to fall back.")])
    for v,tr,a in [(20,0.8,6),(25,1.0,7),(30,0.7,8),(15,1.2,5)]:
        dr=v*tr;db=v*v/(2*a)
        fr(f"A driver travelling at {v} m/s sees a hazard. Their reaction time is {tr} s, then the brakes slow the car at {a} m/s².",3,[n_("How far does the car travel during the reaction time?",dr,"m",f"Constant speed: d = vt = {v} × {tr} = {N(dr)} m."),n_("How far does it travel while braking?",db,"m",f"0 = v² − 2a·d, d = {v}²/(2×{a}) = {N(db)} m."),n_("What is the total stopping distance?",dr+db,"m",f"{N(dr)} + {N(db)} = {N(dr+db)} m.")])
    for a1,t1,t2 in [(2,5,10),(1.5,8,12),(3,4,6),(0.8,10,20)]:
        v=a1*t1;d=0.5*a1*t1*t1+v*t2
        fr(f"A train starts from rest, accelerates at {a1} m/s² for {t1} s, then travels at constant speed for {t2} s.",3,[n_("What is its top speed?",v,"m/s",f"v = a t = {a1} × {t1} = {N(v)} m/s."),n_("What total distance does it travel?",d,"m",f"Phase 1: ½ × {a1} × {t1}² = {N(0.5*a1*t1*t1)} m. Phase 2: {N(v)} × {t2} = {N(v*t2)} m. Total {N(d)} m."),n_("What is its average speed for the whole trip?",d/(t1+t2),"m/s",f"{N(d)} / {t1+t2} = {N(d/(t1+t2))} m/s.")])
    for d1,v1,d2,v2 in [(60,20,60,30),(100,10,50,25),(1200,15,800,20),(30,3,30,6)]:
        tt=d1/v1+d2/v2
        fr(f"A cyclist rides {d1} m at {v1} m/s and then {d2} m further in the same direction at {v2} m/s.",2,[n_("What is the total time taken?",tt,"s",f"t = {d1}/{v1} + {d2}/{v2} = {N(tt)} s."),n_("What is the average speed for the whole trip?",(d1+d2)/tt,"m/s",f"({d1}+{d2}) / {N(tt)} = {N((d1+d2)/tt)} m/s. It is not the simple average of the two speeds, because more time is spent at the slower speed.")])
    for a in [0.6,0.9,1.2,1.5]:
        rows='; '.join(f"t = {t:.1f} s, x = {0.5*a*t*t:.2f} m" for t in (1,2,3,4))
        fr(f"A cart starts from rest and rolls down a ramp. Students record its position: {rows}.",4,[x_("Which two quantities should be graphed to get a straight line? Explain why.","Plot x against t². Starting from rest, x = ½at², so x is proportional to t² and the graph is a straight line through the origin with slope ½a."),n_("Use the data to find the cart's acceleration.",a,"m/s²",f"x/t² = {N(a/2)} m/s² for every row, which is ½a, so a = {N(a)} m/s²."),x_("Suggest one source of error and how to reduce it.","Reaction time when starting and stopping a stopwatch; use a motion sensor or light gates, or repeat and average. Friction on the ramp can also change the acceleration, so keep the track clean.")])
    for a,v in [(2,16),(3,24),(2.5,20),(1.6,12)]:
        t=2*v/a
        fr(f"A car waits at a traffic light. As it turns green, a truck passes at a constant {v} m/s and the car starts to accelerate at {a} m/s² from rest.",3,[n_("How long does the car take to catch the truck?",t,"s",f"Equal distances: ½at² = vt, so t = 2v/a = 2×{v}/{a} = {N(t)} s."),n_("How far from the light are they when it catches up?",v*t,"m",f"d = vt = {v} × {N(t)} = {N(v*t)} m."),x_("How fast is the car going when it catches the truck, compared with the truck?","Twice as fast: v_car = at = 2v. It had to make up for starting from rest, so its average speed (half its final speed) equals the truck's speed.")])
    for kmh in [72,90,54,120]:
        fr(f"A speed sign shows {kmh} km/h.",1,[n_("Convert this speed to m/s.",kmh/3.6,"m/s",f"1 km/h = 1000 m / 3600 s, so divide by 3.6: {kmh}/3.6 = {N(kmh/3.6)} m/s.")])
    for a1,t1,t2 in [(3,4,6),(2,5,4),(4,3,8),(1.5,6,3)]:
        vm=a1*t1;D=0.5*vm*(t1+t2)
        fr(f"An object starts from rest, speeds up at {a1} m/s² for {t1} s, then slows down steadily and stops {t2} s later.",4,[n_("What is its maximum speed?",vm,"m/s",f"v = at = {a1} × {t1} = {N(vm)} m/s."),n_("What is its total displacement?",D,"m",f"Area under the v–t triangle: ½ × {N(vm)} × ({t1} + {t2}) = {N(D)} m."),x_("Describe the shape of the velocity–time graph and what the slope of each part means.",f"A triangle: a straight line rising from 0 to {N(vm)} m/s, then a straight line falling back to 0. The rising slope is the positive acceleration; the falling slope (−{N(vm/t2)} m/s²) is the deceleration.")])
    return u.out()

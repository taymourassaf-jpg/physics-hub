from wslib import *
def build():
    u=U('ap2-u11',606);mc=u.mc;mn=u.mn;fr=u.fr
    par=lambda a,b:a*b/(a+b)
    mc("What is the unit of resistance?","ohm (Ω)",["ampere (A)","volt (V)","watt (W)"],"R = V/I, measured in ohms.",1)
    mc("Electric current is…","the rate of flow of charge",["the energy carried by charge","the push that drives charge","the opposition to charge flow"],"I = Q/t, measured in amperes (C/s).",1)
    mc("An ammeter must be connected…","in series with the component",["in parallel with the component","across the battery only","either way"],"The current must flow through it to be measured.",1)
    mc("A voltmeter must be connected…","in parallel across the component",["in series with the component","only next to the battery","either way"],"It compares the potential on either side of the component.",1)
    mc("Ohm's law states that, at constant temperature…","V = IR",["P = IV","Q = It","V = I/R"],"Current through an ohmic conductor is proportional to the voltage across it.",1)
    mc("Electrical power can be calculated as…","P = IV",["P = V/I","P = I/V","P = Q/V"],"Power = current × voltage.",1)
    mc("In a series circuit, the current is…","the same through every component",["largest in the first component","shared out between components","zero in the last component"],"There is only one path, so the same charge flows through each part.",2)
    mc("Adding another resistor in parallel to a circuit makes the total resistance…","smaller",["larger","the same","infinite"],"A new parallel path lets more current flow for the same voltage.",2)
    mc("Three bulbs are in series. One bulb breaks. The other two…","go out",["get brighter","stay the same","get dimmer but stay lit"],"The single path is broken, so no current flows.",2)
    mc("Components connected in parallel all have the same…","voltage across them",["current through them","resistance","power"],"Each branch is connected directly across the same two points.",2)
    mc("Compared with a thin wire of the same material and length, a thick wire has…","less resistance",["more resistance","the same resistance","no current"],"More cross-sectional area gives charge more room to flow: R ∝ 1/A.",2)
    mc("Homes are wired with appliances in parallel because…","each gets the full mains voltage and can be switched on and off separately",["it uses less current overall","it makes all appliances share the voltage","it is safer to have one switch for everything"],"In parallel, every appliance gets the full voltage and works independently.",2)
    mc("Two resistors are in parallel. Their combined resistance is…","less than the smaller resistor",["more than the larger resistor","the sum of both","between the two values"],"1/R = 1/R₁ + 1/R₂ is always larger than 1/R₁ alone.",3)
    mc("Two identical bulbs in series on a battery, compared with one bulb alone on the same battery, are each…","dimmer",["brighter","the same","off"],"The total resistance doubles, the current halves, and each bulb gets half the voltage.",3)
    mc("The voltage across a fixed resistor is doubled. The power it uses…","becomes four times as large",["doubles","stays the same","halves"],"P = V²/R ∝ V².",3)
    mc("A fuse protects a circuit by…","melting and breaking the circuit if the current is too large",["storing extra charge","increasing the voltage","reducing the resistance"],"Too much current heats the thin fuse wire until it melts.",3)
    mc("A short circuit is dangerous because…","a very low resistance path lets a very large current flow",["it stops all current","it increases the resistance","it lowers the battery voltage to zero safely"],"I = V/R; tiny R gives a huge I and lots of heating.",3)
    mc("Which uses more electrical energy?","A 2000 W heater on for 1 hour",["A 100 W lamp on for 10 hours","A 60 W lamp on for 24 hours","A 10 W charger on for 100 hours"],"E = Pt: 2 kWh vs 1 kWh, 1.44 kWh and 1 kWh.",3)
    mc("On a current–voltage graph, a filament lamp's line curves because…","its resistance increases as it gets hot",["its resistance decreases as it gets hot","it does not obey energy conservation","the current is constant"],"Hotter metal has more resistance, so current rises more slowly than voltage.",2)
    mc("The battery in a circuit provides…","energy to the charges (voltage)",["the charges themselves","resistance","the current's mass"],"The charges are already in the wires; the battery gives them energy.",2)
    for V,R in [(12,4),(9,30),(230,46),(6,1.5)]:
        mn(f"A {V} V supply is connected across a {R} Ω resistor. What current flows?",V/R,[V*R,R/V,V/(2*R)],"A",f"I = V/R = {V}/{R} = {N(V/R)} A.",2)
    for a,b in [(4,6),(10,15),(2.2,4.7),(100,220)]:
        mn(f"A {a} Ω resistor and a {b} Ω resistor are connected in series. What is the total resistance?",a+b,[par(a,b),a*b,abs(b-a)],"Ω",f"Series: R = R₁ + R₂ = {N(a+b)} Ω.",2)
    for a,b in [(6,3),(10,10),(12,4),(20,30)]:
        mn(f"A {a} Ω resistor and a {b} Ω resistor are connected in parallel. What is the total resistance?",par(a,b),[a+b,(a+b)/2,1/a+1/b],"Ω",f"1/R = 1/{a} + 1/{b}, so R = {N(par(a,b))} Ω.",3)
    for I,V in [(2,12),(0.5,230),(5,9),(0.25,6)]:
        mn(f"A device draws {I} A from a {V} V supply. What is its power?",I*V,[V/I,I*I*V,I/V],"W",f"P = IV = {I} × {V} = {N(I*V)} W.",2)
    for P,t,c in [(2000,3,0.15),(100,10,0.2),(1500,2,0.12),(60,50,0.1)]:
        E=P/1000*t
        mn(f"A {P} W appliance runs for {t} hours. Electricity costs ${c} per kWh. What does it cost to run?",E*c,[P*t*c,E,P*c],"$",f"E = {P/1000} kW × {t} h = {N(E)} kWh. Cost = {N(E)} × {c} = ${N(E*c)}.",3)
    for V,R in [(12,24),(9,4.5),(230,115),(6,20)]:
        fr(f"A {R} Ω heater element is connected to a {V} V supply.",2,[n_("What current flows through it?",V/R,"A",f"I = V/R = {V}/{R} = {N(V/R)} A."),n_("What power does it use?",V*V/R,"W",f"P = IV = {N(V/R)} × {V} = {N(V*V/R)} W.")])
    for a,b,V in [(4,8,12),(10,20,6),(3,6,9),(15,5,24)]:
        I=V/(a+b)
        fr(f"A {a} Ω and a {b} Ω resistor are connected in series to a {V} V battery.",2,[n_("What is the total resistance?",a+b,"Ω",f"R = {a} + {b} = {a+b} Ω."),n_("What current flows?",I,"A",f"I = V/R = {V}/{a+b} = {N(I)} A."),n_(f"What is the voltage across the {a} Ω resistor?",I*a,"V",f"V = IR = {N(I)} × {a} = {N(I*a)} V. (The two voltages add up to {V} V.)")])
    for a,b,V in [(6,12,12),(10,40,20),(3,6,6),(20,20,9)]:
        fr(f"A {a} Ω and a {b} Ω resistor are connected in parallel across a {V} V battery.",3,[n_("What is their combined resistance?",par(a,b),"Ω",f"1/R = 1/{a} + 1/{b}, R = {N(par(a,b))} Ω."),n_("What current leaves the battery?",V/par(a,b),"A",f"I = {V}/{N(par(a,b))} = {N(V/par(a,b))} A."),n_(f"What current flows through the {a} Ω resistor?",V/a,"A",f"It has the full {V} V across it: I = {V}/{a} = {N(V/a)} A.")])
    for a,b,c,V in [(4,6,3,12),(10,20,20,30),(2,8,8,12),(5,10,15,18)]:
        R=a+par(b,c)
        fr(f"A {a} Ω resistor is connected in series with a parallel pair of {b} Ω and {c} Ω resistors, across a {V} V supply.",3,[n_("What is the total resistance of the circuit?",R,"Ω",f"Parallel pair: {N(par(b,c))} Ω. Total: {a} + {N(par(b,c))} = {N(R)} Ω."),n_("What current flows from the supply?",V/R,"A",f"I = {V}/{N(R)} = {N(V/R)} A."),n_(f"What is the voltage across the {a} Ω resistor?",V/R*a,"V",f"V = IR = {N(V/R)} × {a} = {N(V/R*a)} V.")])
    for P,V,h,c in [(1200,230,2,0.15),(2400,230,0.5,0.2),(60,120,5,0.12),(800,230,3,0.18)]:
        E=P/1000*h
        fr(f"A {P} W appliance runs on {V} V for {h} hours a day. Electricity costs ${c} per kWh.",3,[n_("What current does it draw?",P/V,"A",f"I = P/V = {P}/{V} = {N(P/V)} A."),n_("How much energy does it use each day, in kWh?",E,"kWh",f"E = Pt = {P/1000} kW × {h} h = {N(E)} kWh."),n_("What does it cost to run for one day?",E*c,"$",f"{N(E)} × {c} = ${N(E*c)}.")])
    for I,t in [(2,30),(0.5,600),(3.2,10),(0.02,3600)]:
        Q=I*t
        fr(f"A current of {I} A flows for {t} s. (charge of one electron = 1.6 × 10⁻¹⁹ C)",2,[n_("How much charge flows?",Q,"C",f"Q = It = {I} × {t} = {N(Q)} C."),n_("How many electrons is this?",Q/1.6e-19,"",f"n = Q/e = {N(Q)}/1.6×10⁻¹⁹ = {N(Q/1.6e-19)}.")])
    for R in [10,22,47,5]:
        rows='; '.join(f"V = {v:.1f} V, I = {v/R:.3f} A" for v in (1,2,3,4))
        fr(f"Students measure the current I through a resistor at different voltages V: {rows}.",4,[x_("What graph should they plot, and what shape do they expect?","Plot I against V (or V against I). For an ohmic resistor it is a straight line through the origin, because I is proportional to V."),n_("Use the data to find the resistance.",R,"Ω",f"R = V/I = 4.0/{4/R:.3f} ≈ {R} Ω (the same for every row)."),x_("How would the graph look for a filament bulb instead? Explain.","It would curve, getting flatter at higher voltage: the filament heats up, its resistance increases, so the current rises less than proportionally.")])
    for P,V in [(60,230),(100,120),(40,12),(1000,230)]:
        R=V*V/P
        fr(f"A lamp is rated {P} W at {V} V.",3,[n_("What is its resistance when working normally?",R,"Ω",f"P = V²/R, so R = {V}²/{P} = {N(R)} Ω."),n_(f"Two of these lamps are connected in series to the same {V} V supply. Assuming the resistance stays the same, what power does each lamp use?",P/4,"W",f"Each gets {V/2:g} V: P = (V/2)²/R = P/4 = {N(P/4)} W. They are much dimmer.")])
    for q,ans in [("Define potential difference (voltage).","The energy transferred per unit charge between two points: V = E/Q, measured in volts (1 V = 1 J/C)."),
                  ("State the difference between a series and a parallel circuit.","In series, components are on one loop and the same current flows through each. In parallel, each component is on its own branch with the same voltage across it."),
                  ("What does resistance mean?","How much a component opposes the flow of current: R = V/I, measured in ohms."),
                  ("Why does a wire get hot when current flows through it?","Moving charges collide with the metal's ions, transferring energy to them, so the wire's thermal energy increases.")]:
        fr("Answer in one or two sentences.",1,[x_(q,ans)])
    for apps in [[2000,1000,500],[3000,700,100],[1200,1200,800],[2500,60,1500]]:
        I=sum(apps)/230
        fr(f"A 230 V kitchen circuit runs a kettle, a toaster and a microwave at the same time, using {apps[0]} W, {apps[1]} W and {apps[2]} W.",4,[n_("What total current flows in the circuit?",I,"A",f"They are in parallel: I = P_total/V = {sum(apps)}/230 = {N(I)} A."),x_("The circuit has a choice of 3 A, 5 A, 13 A or 20 A fuse. Which would you choose, and why?",f"The fuse must be just above the normal current of {N(I)} A so it doesn't blow in normal use, but low enough to blow quickly in a fault: choose the smallest rating above {N(I)} A{' (13 A)' if I<13 else ' (20 A)' if I<20 else '; none is big enough, so the appliances should be on separate circuits'}.")])
    return u.out()

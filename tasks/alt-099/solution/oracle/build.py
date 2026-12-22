"""Hearth at the cave mouth -- a brick-built prehistoric vignette."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

Y90 = spin(UP, 90)
Y180 = spin(UP, 180)

def seat(m, stem, col, x, z, floor, rot=ID):
    """Seat on an existing stud, keeping the authored horizontal grid exact."""
    hs = [c for t in ('hole', 'tube') for c in connectors(stem, t)]
    hs = [c for c in hs if abs(c.axis[1]-1)<1e-6]
    h = max(c.at[1] for c in hs)
    expected = move(x, floor-h, z) @ rot
    for src in hs:
        if abs(src.at[1]-h)>1e-6: continue
        pt = expected(src.at)
        for part in reversed(m.children):
            if isinstance(part.what, Assembly): continue
            for typ in ('stud','open'):
                for target in part.connectors(typ):
                    if sum((a-b)**2 for a,b in zip(target.at,pt)) < 1e-7:
                        return m.attach(stem, to=target, by=(src.type, src.index), orient=rot, color=col)
    raise ValueError(f'No support: {stem} at {x},{z}, floor {floor}')

def build():
    m = Assembly('Hearth at the Cave Mouth')
    base = m.add('91405', color='bright green')
    # Rocky cave floor and sandy, irregular apron.
    seat(m,'3029','dark bluish gray',0,100,0)
    seat(m,'3020','tan',-80,-40,0)
    seat(m,'3020','tan',40,-80,0)
    seat(m,'3022','tan',-80,-80,0)
    seat(m,'3023b','orange',40,-30,0)
    seat(m,'3023b','tan',0,-50,0)
    seat(m,'3023b','tan',-20,-110,0)
    seat(m,'3023b','tan',-40,-90,0)
    # Deep cave: broad piers and dark recess, a genuine open arch.
    for x in (-60,60):
        seat(m,'3001','light bluish gray',x,100,-8,Y90)
        seat(m,'3001','dark bluish gray',x,100,-32,Y90)
        for z in (70,130):
            seat(m,'3245c','light bluish gray',x if z==70 else (80 if x>0 else -80),z,-56)
            seat(m,'3245c','light bluish gray',x if z==70 else (80 if x>0 else -80),z,-104)
    for floor in (-8,-32,-56,-80):
        for x in (-20,20):
            seat(m,'3002','black',x,130,floor,Y90)
    for floor in (-104,-128):
        seat(m,'2456','black',0,140,floor)
    # Arch spans both piers; two rows of stones turn its outline into rock.
    arch=seat(m,'15254','light bluish gray',0,70,-152)
    seat(m,'3034','light bluish gray',0,80,-200)
    seat(m,'3001','light bluish gray',-60,80,-208,Y90)
    seat(m,'3001','dark bluish gray',60,80,-208,Y90)
    seat(m,'3004','light bluish gray',0,70,-208)
    seat(m,'3004','light bluish gray',0,90,-208)
    # Rear lintel, supported by the back of the piers.
    seat(m,'3034','light bluish gray',0,140,-152)
    seat(m,'3001','dark tan',-40,140,-160)
    seat(m,'3001','dark tan',40,140,-160)
    seat(m,'3004','light bluish gray',-60,130,-184)
    seat(m,'3004','light bluish gray',60,130,-184)
    # Rough outer edges, with natural moss on the crown.
    for x in (-90,90):
        seat(m,'3010','light bluish gray',x,100,-8,Y90)
        seat(m,'3004','light bluish gray',x,80,-32,Y90)
        seat(m,'3004','dark bluish gray',x,120,-32,Y90)
        seat(m,'3676','dark bluish gray',x,70,-56,Y180 if x<0 else ID)
    for x in (-70,-50,50,70):
        seat(m,'3040b','green',x,90,-232)
    seat(m,'14769','dark bluish gray',0,80,-232)
    seat(m,'14769','dark bluish gray',120,-80,0)
    for x in (-90,90):
        seat(m,'85080','light bluish gray',x,70,-80,Y180 if x<0 else ID)
    seat(m,'3004','light bluish gray',100,50,-104)
    seat(m,'3004','light bluish gray',100,50,-128)
    seat(m,'85080','light bluish gray',-130,30,0)
    seat(m,'85080','light bluish gray',130,130,0)
    seat(m,'60481a','dark green',-130,110,0)
    # A bark-textured log seat, with a broad rounded top.
    seat(m,'30136','dark orange',-100,-30,-8)
    seat(m,'30136','dark orange',-60,-30,-8)
    seat(m,'3010','reddish brown',-80,-10,0)
    seat(m,'3795','reddish brown',-80,-20,-32)
    # Seated feet extend forward from the log, knees under the hide tunic.
    for x in (-90,-70):
        seat(m,'3004','medium nougat',x,-80,-8,Y90)
        seat(m,'3004','medium nougat',x,-60,-32,Y90)
    seat(m,'3003','dark tan',-80,-20,-40)
    seat(m,'3003','dark tan',-80,-20,-64)
    # One shoulder is covered by the hide, the other is bare.
    seat(m,'3040b','tan',-90,-10,-88)
    seat(m,'3005','medium nougat',-70,-10,-88)
    # Low left arm and an outstretched right forearm.
    seat(m,'3005','medium nougat',-110,-30,-40)
    seat(m,'3005','medium nougat',-110,-30,-64)
    seat(m,'3004','medium nougat',-60,-30,-88)
    m.add('3005',pose=move(-30,-112,-30),color='medium nougat')
    hand=seat(m,'3023b','tan',-40,-30,-112)
    grip = m.attach('61252', to=hand.stud[1], by=('hole',0), color='light bluish gray', orient=ID)
    stick = m.attach('3957b', to=grip.clip[0], by=('bar',0), orient=spin((0,0,1),90), slide=-30, color='light bluish gray')
    # Neck and oversized expressive face with shaggy black hair.
    seat(m,'3022','tan',-80,-20,-112)
    for x in (-90,-70):
        jaw=seat(m,'47905','black',x,-30,-120)
        m.attach('3040b',to=jaw.open[0],by=('hole',1),orient=spin((1,0,0),90),color='reddish brown')
        if x == -90:
            m.attach('85984',to=jaw.open[1],by=('hole',0),orient=spin((1,0,0),-90),color='black')
    eyes=[]
    for x in (-90,-70):
        eyeholder=seat(m,'47905','black',x,-30,-144)
        eyes.append(m.attach('98138p07',to=eyeholder.open[0],by=('tube',0),color='white'))
        if x == -90:
            m.attach('85984',to=eyeholder.open[1],by=('hole',0),orient=spin((1,0,0),-90),color='black')
    for x in (-90,-70):
        seat(m,'3040b','black',x,-10,-168)
    # Curved shaggy beard at the chin.
    # Two crossed bark logs below a many-pointed fire.
    seat(m,'30136','dark orange',20,-70,-8)
    seat(m,'30136','dark orange',60,-70,-8)
    seat(m,'3710','orange',40,-70,-32)
    seat(m,'30136','dark orange',50,-60,-40,Y90)
    m.add('30136',pose=move(50,-64,-100) @ Y90,color='dark orange')
    seat(m,'3710','orange',50,-80,-64,Y90)
    seat(m,'3941','trans orange',40,-80,-72)
    for x,z in ((30,-70),(50,-70),(50,-90)):
        seat(m,'59900','trans orange',x,z,-96)
    seat(m,'54200','trans red',30,-70,-120)
    seat(m,'54200','trans red',50,-90,-120)
    seat(m,'6141','trans orange',30,-70,-40)
    # A small silver fish clipped to the far end of the roasting rod.
    fishclip=m.attach('4081b',to=stick.bar[0],by=('clip',0), orient=ID, slide=30, color='blue')
    fishmount=m.attach('3710',to=fishclip.stud[0],by=('hole',0),orient=ID,color='blue')
    fish=m.attach('99206',to=fishmount.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    m.attach('98138p07',to=fish.open[0],by=('tube',0),color='white')
    m.attach('3040b',to=fishmount.stud[2],by=('hole',1),orient=Y90,color='white')
    # The wooden club rests at an angle on a discreet locking hinge.
    club=Assembly('Carved wooden club')
    foot=club.add('60471',color='black')
    club.attach('3010',to=foot.stud[0],by=('hole',0),orient=Y90,color='reddish brown')
    club.add('3010',pose=move(-10,-24,110) @ Y90,color='reddish brown')
    seat(club,'3710','tan',-10,70,-24,Y90)
    seat(club,'3002','reddish brown',0,120,-32,Y90)
    # Binding and a rounded grain on its heavy head.
    seat(club,'3023b','orange',10,130,-56,Y90)
    mount=seat(m,'92582','black',100,20,0)
    m.attach(club,to=mount.hinge[0],by=foot.hinge[0],orient=spin((0,0,1),70) @ Y90)
    # A few low plants soften the rocky grass apron.
    for x,z in ((-130,-90),(110,-130),(130,70)):
        seat(m,'4727','bright green',x,z,0)
    return m

if __name__ == '__main__':
    model = build()
    check(model)
    destination = Path(__file__).resolve().parent
    model.write(destination / 'model.mpd')
    view(model, destination / 'preview.png', az=25, el=22)
    view(model, destination / 'back.png', az=210, el=25)

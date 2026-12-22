from pathlib import Path

from brickagent import Assembly, ID, UP, connectors, move, spin, check, view


def build():
    m = Assembly('The Golden Window')
    placed = []

    def put(stem, color, x, y, z, rot=ID):
        pose = move(x, y, z) @ rot
        # Join through an actual underside connector whenever a stud is present.
        for hole in connectors(stem, 'hole'):
            target = pose(hole.at)
            axis = pose.dir(hole.axis)
            for lower in reversed(placed):
                for kind in ('stud', 'open'):
                    for stud in getattr(lower, kind):
                        if sum((a-b)**2 for a,b in zip(stud.at,target)) < 1e-12 and sum((a-b)**2 for a,b in zip(stud.axis,axis)) < 1e-12:
                            p = m.attach(stem, color=color, to=stud, by=(hole.type, hole.index), orient=rot)
                            placed.append(p)
                            return p
        p = m.add(stem, color=color, pose=pose)
        placed.append(p)
        return p

    def mounted(stem, color, target, by, rot=ID):
        p=m.attach(stem, color=color, to=target, by=by, orient=rot)
        placed.append(p)
        return p

    base=put('91405','bright green',0,0,0)
    # Six-stud stone tower, with a working framed entrance.
    door=put('60596','black',-40,-144,-10)
    m.attach('60623',color='yellow',to=door.hinge[0],by=('hinge',0))
    for level in range(6):
        for x in (-90,10):
            put('3005',('medium nougat' if level<2 else 'light bluish gray' if level<4 else 'medium lavender'),x,-24*(level+1),-10)
    for level in range(8):
        y=-24*(level+1)
        put('3010','bright light yellow',-60 if level%2==0 else -20,y,90)
        put('3004','medium nougat' if level<6 else 'bright light yellow',0 if level%2==0 else -80,y,90)
    for tier in range(2):
        for x in (-90,10):
            for z in (20,60):
                put('3245c','light bluish gray',x,-48*(tier+1),z,spin(UP,90))
    for level in range(4,7):
        for x in (-80,0):
            put('3001','light bluish gray' if level<6 else 'dark tan',x,-24*(level+1),40,spin(UP,90))
    for x in (-90,10): put('3010','light bluish gray',x,-192,40,spin(UP,90))
    for level in range(6,8):
        put('3010','light bluish gray',-60,-24*(level+1),-10)
        put('3004','tan',0,-24*(level+1),-10)

    # Deep projecting sill and upper floor.
    put('3034','light bluish gray',-40,-200,-20)
    put('3032','yellow',-40,-200,40)
    put('3034','light bluish gray',-40,-200,100)
    # Upper timber room with stone jambs.
    for level in range(4):
        y=-224-level*24
        for x in (-90,10):
            put('3004','tan' if level<1 else 'light bluish gray',x,y,20 if level==0 and x==10 else 0,spin(UP,90))
            if not (level==0 and x==10): put('30136','dark orange',x,y,40,spin(UP,90))
        for x in (-90,10):
            put('3005','magenta' if level<2 else 'medium lavender' if level==2 else 'white',x,y,90)
        if level==3: put('3010','reddish brown',-40,y,90)
    # Arched, latticed rear windows have an eight-LDU lower sill, and their
    # hollow top studs seat on the lintel's centre posts.
    for x in (-60,-20):
        put('3023b','tan',x,-208,90)
        window=put('30044','reddish brown',x,-272,90)
        mounted('30046','black',window.hinge[1],('hinge',0))
    for level in range(2):
        y=-320-level*24
        for x in (-90,10): put('3622','tan',x,y,30,spin(UP,90))
        put('3001','tan',-60,y,80)
        put('3003','medium nougat',0,y,80)
    put('15254','light bluish gray',-40,-344,-10)

    # The woman leans beyond the sill, with hands resting beside her shoulders.
    put('3001','bright pink',-40,-224,-20)
    put('3003','bright pink',-40,-248,-40)
    for x in (-70,-10): put('3004','medium nougat',x,-248,-40,spin(UP,90))
    face=put('30414','tan',-40,-272,-50)
    for i in (1,2): mounted('98138p0c','white',face.open[i],('tube',0),spin((1,0,0),90))
    cap=mounted('6081','yellow',face.stud[0],('hole',3),spin(UP,180))

    # A continuous golden braid on a concealed vertical plate. Alternating
    # slopes turn its studded edges into a woven zigzag, ending in a pink tie.
    anchor=put('47905','black',10,-224,-30)
    # Front-facing studs; local X is vertical and local Z is horizontal.
    hairrot=spin((0,0,1),90) @ spin((1,0,0),90)
    # Seat the long spine on the forward stud of the concealed anchor.
    spine=mounted('60479','yellow',anchor.open[0],('hole',1),hairrot)
    waves=[mounted('3001','yellow',spine.stud[0],('hole',4),hairrot)]
    for i in (2,6): waves.append(mounted('3001','yellow',spine.stud[i],('hole',0),hairrot))
    for i,wave in enumerate(waves):
        mounted('3037','yellow',wave.stud[1],('hole',6 if i==1 else 1),hairrot @ spin(UP,180) if i==1 else hairrot)
    tip=mounted('3003','yellow',spine.stud[10],('hole',0),hairrot)
    mounted('3710','magenta',tip.stud[0],('hole',1),spin((1,0,0),90))
    mounted('93273','yellow',cap.stud[0],('hole',3),spin(UP,90))

    # The visitor, in a blue tunic and dark trousers, beside the hair.
    for x in (80,120):
        put('3004','black',x,-24,-110)
        put('3004','black',x,-24,-90)
        for y in (-48,-72): put('3004','dark blue',x,y,-90)
    put('3001','dark azure',100,-96,-100)
    put('3003','blue',100,-120,-100)
    # Sleeve and hand on each shoulder; the left arm reaches toward the braid.
    put('3004','white',60,-120,-110)
    put('3005','white',130,-120,-110)
    put('3005','medium nougat',50,-144,-110)
    put('3005','medium nougat',130,-144,-110)
    put('3003','medium nougat',100,-144,-100)
    manface=put('30414','tan',100,-168,-110)
    for i in (1,2): mounted('98138p07','white',manface.open[i],('tube',0),spin((1,0,0),90))
    put('3795','reddish brown',100,-176,-100)
    for x in (70,90,110,130): put('3040b','reddish brown' if x in (70,130) else 'black',x,-200,-90)

    # Roof: wide eaves, narrowing rose-colored slopes, purple central ridge.
    put('3795','reddish brown',-40,-352,-20)
    put('3031','blue',-40,-352,40)
    put('3020','tan',-40,-352,100)
    for x in (-80,0):
        put('3037','magenta',x,-376,-10)
        put('3037','magenta',x,-376,90,spin(UP,180))
    for z in (20,60):
        put('3039','magenta',-90,-376,z,spin(UP,270))
        put('3039','magenta',10,-376,z,spin(UP,90))
    # Core supports are hidden under the roof slopes.
    for z in (20,60): put('3001','dark purple',-40,-376,z)
    for x in (-60,-20):
        put('3039','magenta',x,-400,10)
        put('3039','magenta',x,-400,70,spin(UP,180))
    for z in (30,50):
        put('3040b','magenta',-70,-400,z,spin(UP,270))
        put('3040b','magenta',-10,-400,z,spin(UP,90))
    put('3003','dark purple',-40,-400,40)
    for x in (-70,-50,-30,-10):
        put('60481a','dark purple',x,-448,50)
    ridge=put('3710','magenta',-40,-456,50)
    mounted('85984','dark purple',ridge.stud[0],('hole',0))
    mounted('85984','dark purple',ridge.stud[3],('hole',0),spin(UP,180))

    # Garden, stepping stones, and a low white fence frame the vignette.
    for x,z in [(-60,-100),(-100,-140),(-60,-140),(20,-140)]:
        put('3068b','dark tan',x,-8,z)
    for x,z in [(-130,110),(70,110),(90,10)]:
        leaf=mounted('4727','bright green',base.stud.near((x,0,z)),('tube',0))
        mounted('33291','dark pink',leaf.open[0],('tube',0))
    for x,z in [(-130,-50),(70,50)]:
        flower=mounted('98262','yellow',base.stud.near((x,0,z)),('tube',0))
        mounted('33291','bright light orange',flower.stud[0],('tube',0))
    for z in (40,120): put('15332','white',130,-48,z,spin(UP,90))
    return m


if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=20, el=18, width=1300, height=1500)
    view(model, output / 'back.png', az=210, el=23, width=1100, height=1300)

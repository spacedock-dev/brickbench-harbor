"""Brick-built western vignette: The High Desert Roper.
All coordinates are native LDraw units. Only stocked parts are used.
"""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view


def build():
    m = Assembly('The High Desert Roper')

    def put(stem, col, x, y, z, rot=ID, ground=False):
        """Seat at a designed grid position through an exact matching stud."""
        pose = move(x, y, z) @ rot
        if not ground:
            for source in connectors(stem, 'hole') + connectors(stem, 'tube'):
                pt = pose(source.at)
                for receiver in reversed(m.children):
                    for target in receiver.stud + receiver.open:
                        if compatible(target, source) and max(abs(a-b) for a,b in zip(pt,target.at)) < 1e-6:
                            occ = m.attach(stem, color=col, to=target, by=source, orient=rot)
                            if max(abs(a-b) for a,b in zip(occ.pose.t,pose.t)) > 1e-5:
                                raise ValueError(('seat',stem,pose.t,occ.pose.t))
                            return occ
            raise ValueError(('No stud at designed seat',stem,col,(x,y,z)))
        return m.add(stem, color=col, pose=pose)

    # Ochre desert plinth, with a darker sediment strip along the rear.
    for x in (-90,-30,30,90): put('3622','tan',x,0,-70,ground=True)
    for x in (-80,0,80): put('3001','dark tan',x,0,-40,ground=True)
    for x,col in ((-80,'tan'),(0,'tan'),(80,'dark tan')): put('3001',col,x,0,0,ground=True)
    for z in (30,50):
        for x in (-80,0,80): put('3010','bright light yellow',x,0,z,ground=True)
    for x in (-80,0): put('3010','bright light yellow',x,0,70,ground=True)
    for x in (60,100): put('3004','tan',x,0,70,ground=True)

    # An offset sand shelf gives the cactus its own silhouette.
    for x in (-140,-180,-220): put('3003','dark tan',x,0,-40,ground=True)
    for x in (-140,-180): put('3003','medium nougat',x,0,0,ground=True)

    # Cross-laid sand plates tie the sediment bricks into larger modules.
    for x,z in ((-100,-20),(0,-60)): put('3020','tan',x,-8,z)
    for x,z in ((-60,-60),(80,-20)): put('3022','tan',x,-8,z)
    put('3710','tan',-40,-8,30)
    put('3710','tan',110,-8,-40,spin(UP,90))
    put('3023b','tan',-190,-8,-20,spin(UP,90))
    put('3023b','tan',-200,-8,-50)

    # A low rock ledge under both front hooves, distinct from the sand.
    put('3001','light bluish gray',40,-24,20,spin(UP,90))
    # Rounded fragments and smooth stone surfaces beside the ledge.
    put('85080','light bluish gray',90,-24,30)
    put('14769','dark bluish gray',100,-32,20)

    # Four legs: the front pair are a brick shorter to match the raised rock.
    for x,level in ((-50,0),(30,-24)):
        for z in (-10,50):
            hoof=put('3004','black',x+10,level-24,z) if x < 0 else put('47905','black',x,level-24,z)
            for n in range(2 if x < 0 else 1):
                put('3005','medium nougat',x,level-48-24*n,z)
            put('3004','medium nougat',x,-96,z+10 if z<20 else z-10,spin(UP,90))
    put('3795','reddish brown',0,-104,20)
    for x in (-30,30): put('3002','reddish brown',x,-128,20)
    put('3795','reddish brown',0,-136,20)

    # Neck, cheek, long muzzle, black mane and expressive eyes on both sides.
    put('3003','medium nougat',40,-160,20)
    put('3002','reddish brown',70,-184,20)
    for z in (10,30):
        cheek=put('30414','tan',60,-208,z,ID if z==10 else spin(UP,180))
        side=cheek.open.near((70,-198,-4 if z==10 else 44))
        m.attach('98138p07',color='white',to=side,by=('tube',0))
    put('85984','black',30,-208,20,spin(UP,90))
    put('3023b','tan',90,-216,20,spin(UP,90))
    put('3069b','white',90,-224,20,spin(UP,90))
    # Two upright ears behind the brow.
    for z in (10,30): put('3062b','dark orange',70,-232,z)

    # Blue saddle blanket projects beyond the horse; oxblood saddle in the middle.
    put('3031','blue',-20,-144,20)
    # A hanging tail fastens to the back of the rump through a side stud.
    root=put('47905','black',-50,-168,10,spin(UP,90))
    m.attach('15207',color='reddish brown',to=root.open[1],by=('hole',3),orient=spin((0,0,1),-90))
    put('3003','dark red',0,-168,20)
    # Boots and bent trouser legs hang on opposite sides of the saddle.
    for z in (-10,50):
        put('3004','black',0,-168,z)
    put('3001','blue',0,-192,20,spin(UP,90))
    # Belt and a red western shirt.
    put('3003','dark red',0,-216,20)
    shoulders=[]
    for x,z in ((-10,10),(10,30)): shoulders.append(put('47905','red',x,-240,z))

    # A yellow face and an exaggerated, unmistakable wide-brimmed black hat.
    put('3003','yellow',0,-264,20)
    face=put('44728','white',10,-272,20,spin(UP,90))
    for eye in (face.open[0],face.open[1]):
        m.attach('98138p07',color='white',to=eye,by=('tube',0))
    m.attach('85984',color='black',to=face.open[2],by=('hole',0),orient=spin(UP,90) @ spin((1,0,0),90))
    put('87081','black',0,-296,20)
    for z in (10,30): put('3040b','black',-10,-320,z,spin(UP,90))

    # Raised right arm. A turned bracket makes the elbow and white cuff.
    shoulder=shoulders[0]
    arm=m.attach('3004',color='red',to=shoulder.open[0],by=('hole',0),orient=spin((1,0,0),90))
    extension=m.attach('3004',color='red',to=arm.stud[0],by=('hole',0),orient=spin((1,0,0),90))
    sleeve=m.attach('3023b',color='orange',to=extension.stud[0],by=('hole',0),orient=spin((1,0,0),90))
    cuff=m.attach('44728',color='white',to=sleeve.stud[0],by=('hole',0),orient=spin((1,0,0),90) @ spin(UP,180))
    forearm=m.attach('3004',color='red',to=cuff.open[0],by=('hole',0),orient=ID)
    hand=m.attach('3004',color='bright light yellow',to=forearm.stud[0],by=('hole',0),orient=ID)
    rope=m.attach('3062b',color='reddish brown',to=hand.stud[0],by=('tube',0),orient=ID)
    m.attach('30044',color='reddish brown',to=rope.open[0],by=('hole',1),orient=ID)

    # The other arm extends from the far shoulder, with a warm yellow hand.
    arm=m.attach('3004',color='red',to=shoulders[1].open[1],by=('hole',0),orient=spin((1,0,0),-90))
    m.attach('3004',color='bright light yellow',to=arm.stud[0],by=('hole',0),orient=spin((1,0,0),-90))

    # Saguaro: a tall centre and two different-height upturned arms.
    for y in (-24,-48): put('3003','green',-160,y,-40)
    for x in (-200,-120): put('3001','green',x,-72,-40)
    for y in (-96,-120): put('3003','green',-160,y,-40)
    put('3039','green',-160,-144,-30)
    for x,height in ((-230,2),(-90,3)):
        for n in range(height): put('3004','dark green',x,-96-24*n,-40,spin(UP,90))
        put('85984','green',x,-72-24*height,-40,spin(UP,90))

    # Sparse desert pebbles leave the silhouette and hoof contacts readable.
    for x,z in ((-80,60),(80,60),(20,-60)):
        put('3068b','dark tan',x,-16 if z==-60 else -8,z)
    return m


if __name__ == '__main__':
    from pathlib import Path

    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=35, el=20)

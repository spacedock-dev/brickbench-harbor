"""Sir Woof: an oversized suit of armour with a rather unqualified occupant."""
from brickagent import Assembly, ID, UP, at, move, spin, connectors, compatible, check, view, parts

GRAY = 'light bluish gray'
DARK = 'dark bluish gray'
BROWN = 'reddish brown'
FRONT = spin((1, 0, 0), 90)

class Builder:
    """Seat parts at specified design coordinates, recording an exact stud join."""
    def __init__(self, name):
        self.model = Assembly(name)
    def put(self, stem, x=0, y=0, z=0, color=GRAY, orient=ID, root=False):
        pose = move(x*20, y, z*20) @ orient
        source = self.model.add(stem, pose=pose, color=color) if root else None
        if root:
            return source
        # Find an actual receiving stud at one of the intended underside addresses.
        proto = Assembly('probe').add(stem, pose=pose)
        for hole in (*proto.hole, *proto.tube):
            for child in reversed(self.model.children):
                if isinstance(child.what, Assembly):
                    continue
                for stud in (*child.stud, *child.open):
                    if not compatible(stud, hole):
                        continue
                    if sum((a-b)**2 for a,b in zip(stud.at, hole.at)) < 1e-8:
                        return self.model.attach(stem, to=stud, by=(hole.type, int(hole.address.split('[')[1][:-1])), orient=orient, color=color)
        raise ValueError(f'No support for {stem} at {(x,y,z)}')


def arm_unit():
    b = Builder('arm: layered gauntlet')
    socket = b.put('14418', z=-.5, color=DARK, root=True)
    b.put('3795', x=-2, y=-8, color=DARK)
    # Two separate shells make an elbow seam.
    for x in (0, -2):
        b.put('15068', x=x, y=-8, color=GRAY, orient=spin(UP, 90))
    b.put('3022', x=-4, y=-16, color=DARK)
    hand = b.put('3003', x=-4, y=-40, color=BROWN)
    for i in (1,2,3):
        b.model.attach('98138',to=hand.stud[i],by=('tube',0),orient=ID,color=BROWN)
    tip=b.model.attach('6141',to=hand.stud[0],by=('tube',0),orient=ID,color=BROWN)
    return b.model, socket.ball[0], tip.stud[0]


def backward_shield():
    b = Builder('shield: exposed reverse and grip')
    core = b.put('3032', color=DARK, root=True)
    b.put('43722',x=-1,y=-8,z=-2.5,color=DARK)
    b.put('43723',x=1,y=-8,z=-2.5,color=DARK)
    # Outward-facing steel back, timber ribs, and a raised leather handle.
    for x in (-2.5,-1.5,-.5,.5,1.5,2.5):
        for z in (-.5,.5,1.5):
            if z==-.5 and abs(x)==.5:
                continue
            if abs(x)==2.5 and z==1.5:
                b.put('6141',x=x,y=-8,z=z,color=DARK)
                b.put('98138',x=x,y=-16,z=z,color='flat silver')
            else:
                b.put('3070b',x=x,y=-8,z=z,color='dark tan' if abs(x)==1.5 else GRAY)
        if abs(x)>1.5:
            b.put('6141',x=x,y=-8,z=-1.5,color=DARK)
            b.put('98138',x=x,y=-16,z=-1.5,color='flat silver')
    for x in (-.5,.5):
        b.put('3070b',x=x,y=-16,z=-1.5,color=GRAY)

    for x in (-.5,.5):
        b.put('3070b',x=x,y=-16,z=-2.5,color=GRAY)
        b.put('54200',x=x,y=-8,z=-3.5,color=GRAY,orient=spin(UP,90 if x<0 else -90))
    b.put('2432',y=-32,z=-.5,color='dark brown')
    return b.model, core.tube.near((0,8,-10))


def visor_unit():
    b=Builder('visor: raised slotted steel')
    hinge=b.put('4276b',x=-3.5,orient=spin(UP,90),color=DARK,root=True)
    panel=b.put('3034',y=-8,color=GRAY)
    for x in (-3,-1,1,3):
        b.put('2412b',x=x,y=-16,z=-.5,color=DARK)
        b.put('3069b',x=x,y=-16,z=.5,color=GRAY)
    return b.model,hinge.hinge[0]


def tail_unit():
    tail=Assembly('tail: curved outside the armour')
    base=tail.add('2429',color=BROWN)
    tail.attach('3069b',to=base.stud[0],by=('hole',0),orient=ID,color=BROWN)
    b=Builder('tail tip')
    hinge=b.put('2430',color=BROWN,root=True)
    extension=b.put('3710',x=2,y=-8,z=.5,color=BROWN)
    b.model.attach('24201',to=extension.hole[3],by=('open',0),orient=spin(UP,90),color=BROWN)
    b.model.attach('50950',to=extension.stud[1],by=('hole',1),orient=spin(UP,-90),color=BROWN)
    tail.attach(b.model,to=base.hinge[0],by=hinge.hinge[0],yaw=-35,color=BROWN)
    return tail,base.hole[0]


def build():
    b = Builder('SIR WOOF — the accidental knight')
    # Compact dark plinth. All four plates are tied by the paving above.
    for x in (-4,4):
        for z in (-3,3):
            b.put('3036', x=x, z=z, color='black', root=True)
    for x in (-4,4):
        b.put('3036', x=x, y=-8, color=DARK)
    for z in (-4,4):
        for x in (-4,4):
            b.put('3034', x=x, y=-8, z=z, color=DARK)
    for z in (-5.5,5.5):
        for x in (-4,4):
            b.put('3460', x=x, y=-8, z=z, color=DARK)
    # Warm paving contrasts with the steel, leaving exact boot footprints.
    paving=set((x,z) for x in range(-8,8) for z in range(-6,6))
    for x in range(-8,8):
        for z in range(-6,6):
            xx=x+.5; zz=z+.5
            if (1<=abs(xx)<=5) and (-3<zz<1):
                paving.discard((x,z))
    for x in range(-8,8,2):
        for z in range(-6,6,2):
            cells={(x,z),(x+1,z),(x,z+1),(x+1,z+1)}
            if cells<=paving:
                b.put('3068b',x=x+1,y=-16,z=z+1,color='dark tan')
                paving-=cells
    for x,z in sorted(paving):
        b.put('3070b',x=x+.5,y=-16,z=z+.5,color='dark tan')
    # Broad sabatons, narrow calves, articulated-looking knee plates.
    for x in (-3,3):
        b.put('3031', x=x, y=-16, z=-1, color=DARK)
        for dx in (-1,1):
            b.put('15068', x=x+dx, y=-16, z=-2, color=GRAY)
        for y in (-40,-64,-88):
            if y!=-64:
                b.put('3003', x=x, y=y, color=DARK)
            else:
                b.put('3004', x=x, y=y, z=.5, color=DARK)
        knee=b.put('11211', x=x, y=-64, z=-.5, color=DARK)
        kp=b.model.attach('3794b',to=knee.open[0],by=('hole',0),orient=FRONT,color=DARK)
        b.model.attach('4740',to=kp.open[0],by=('tube',0),orient=FRONT,color=GRAY)
        for dx in (-1.5,1.5):
            b.put('3069b',x=x+dx,y=-24,color=GRAY,orient=spin(UP,90))
    # Hip belt and the flared armour torso.
    b.put('3035', y=-96, color=DARK)
    for x in (-2,2):
        for z in (-1,1):
            b.put('3001', x=x, y=-120, z=z, color=DARK)
    for y in (-144,-168,-192):
        for x in (-2,2):
            front=b.put('30414' if y==-144 else '3010', x=x, y=y, z=-1.5, color=GRAY)
            if y==-144 and x==-2:
                breast=b.model.attach('3035',to=front.open[0],by=('hole',1),orient=FRONT,color=DARK)
                for i in (0,8,16,24):
                    b.model.attach('93606',to=breast.stud[i],by=('hole',4),orient=FRONT,color=GRAY)
            b.put('3001', x=x, y=y, z=0, color=GRAY)
            rear=b.put('30414' if y==-144 and x==2 else '3010',x=x,y=y,z=1.5,color=GRAY,orient=spin(UP,180) if y==-144 and x==2 else ID)
            if y==-144 and x==2:
                tail,root=tail_unit()
                spacer=b.model.attach('6141',to=rear.open[2],by=('tube',0),orient=spin((1,0,0),-90),color=BROWN)
                b.model.attach(tail,to=spacer.stud[0],by=root,orient=spin((1,0,0),-90),color=BROWN)
    b.put('3035', y=-200, color=GRAY)
    b.put('3036', y=-208, z=1, color=GRAY)
    for y in (-216,-224,-232,-240):
        b.put('3031', y=y, color='blue')
    anchors=[]
    # Helmet supported at the sides and rear; the face stays open.
    for side in (-1,1):
        for y in (-232,-256,-280):
            for z in (-1,1,3):
                if side==1 and y==-280 and z==-1:
                    earholder=b.put('11211',x=3.5,y=y,z=-1,orient=spin(UP,90),color=BROWN)
                    b.put('3004',x=2.5,y=y,z=-1,orient=spin(UP,90),color=GRAY)
                elif y==-256 and z==1:
                    hs=b.put('11211',x=side*3.5,y=y,z=1,orient=spin(UP,90 if side==1 else -90),color=GRAY)
                    b.put('3004',x=side*2.5,y=y,z=1,orient=spin(UP,90),color=GRAY)
                    faceori=spin((0,0,1),90*side)
                    sideplate=b.model.attach('3020',to=hs.open[0 if side==1 else 1],by=('hole',4 if side==1 else 2),orient=faceori,color=GRAY)
                    b.model.attach('93606',to=sideplate.stud[0 if side==1 else 6],by=('hole',6 if side==1 else 4),orient=faceori @ spin(UP,-90 if side==1 else 90),color=GRAY)
                elif y==-232 and z==-1:
                    mount=b.put('11211',x=side*3,y=y,z=-1.5,color=GRAY)
                    b.put('3004',x=side*3,y=y,z=-.5,color=GRAY)
                    anchor=b.model.attach('22890',to=mount.open[1 if side==1 else 0],by=('hole',0),orient=spin((0,0,1),45 if side==1 else 135) @ FRONT,color=DARK)
                    anchors.append((side,anchor))
                else:
                    b.put('3003', x=side*3, y=y, z=z, color=GRAY)
    for y in (-232,-256,-280):
        if y==-256:
            rearcap=b.put('30414',y=y,z=3.5,orient=spin(UP,180),color=GRAY)
            b.put('3010',y=y,z=2.5,color=GRAY)
            backori=spin((1,0,0),-90)
            panel=b.model.attach('3034',to=rearcap.open[3],by=('hole',4),orient=backori,color=GRAY)
            for i in (0,4,8,12):
                b.model.attach('2412b',to=panel.stud[i],by=('hole',0),orient=backori,color=DARK)
                b.model.attach('3069b',to=panel.stud[i+1],by=('hole',0),orient=backori,color=GRAY)
        else:
            b.put('3001', y=y, z=3, color=GRAY)
    for side,anchor in anchors:
        unit,joint,hand=arm_unit()
        orient=spin((0,0,1),-120 if side==1 else -60) @ FRONT
        placed=b.model.attach(unit,to=anchor.ball[0],by=joint,orient=orient,color=GRAY)
        if side==-1:
            shield,grip=backward_shield()
            b.model.attach(shield,to=placed.connector(hand),by=grip,orient=FRONT,color=GRAY)
    # Dog head within the shell. Two front rows carry expressive eyes and muzzle.
    for y in (-264,-288):
        for x in (-1,1):
            face=b.put('11211',x=x,y=y,z=-1.5,color=BROWN)
            if y==-288:
                b.model.attach('98138p07',to=face.open[0 if x<0 else 1],by=('tube',0),orient=FRONT,color='white')
        b.put('3001',y=y,z=0,color=BROWN)
        b.put('3010',y=y,z=1.5,color=BROWN)
    # A long snout projects through the open visor.
    lower=next(p for p in b.model.children if p.what=='11211' and p.pose.t==(-20.0,-264.0,-30.0))
    snout=b.model.attach('3020',to=lower.open[0],by=('hole',1),orient=FRONT,color='dark brown')
    jaw=b.model.attach('3001',to=snout.stud[0],by=('hole',0),orient=FRONT,color=BROWN)
    for i in (0,4):
        b.model.attach('3069b',to=jaw.stud[i],by=('hole',0),orient=FRONT,color='medium nougat')
    nose=b.model.attach('3794b',to=jaw.stud[3],by=('hole',0),orient=FRONT,color=BROWN)
    b.model.attach('1748',to=nose.open[0],by=('hole',1),orient=FRONT,color='black')
    for i in (1,7):
        b.model.attach('54200',to=jaw.stud[i],by=('hole',0),orient=FRONT @ spin(UP,90 if i==1 else -90),color=BROWN)
    # One ear escapes down the outer side of the helmet.
    ear=b.model.attach('3021',to=earholder.open[0],by=('hole',0),orient=spin((0,0,1),90),color='dark brown')
    for i in (0,1):
        b.model.attach('50950',to=ear.stud[i],by=('hole',1),orient=spin((0,0,1),90) @ spin(UP,-90),color=BROWN)
    # Roof ties the sides and makes the helmet intentionally much too large.
    for x in (-3,3):
        b.put('3795',x=x,y=-288,z=1,color=GRAY,orient=spin(UP,90))
    b.put('3020',y=-288,z=3,color=GRAY)
    b.put('3036',y=-296,z=1,color=GRAY)
    vh=b.put('4275b',x=-3.5,y=-304,z=-2,orient=spin(UP,-90),color=DARK)
    visor,joint=visor_unit()
    b.model.attach(visor,to=vh.hinge[0],by=joint,orient=spin((1,0,0),-55),color=GRAY)
    for x in (-3,-1,1,3):
        if x==-3:
            b.put('3040b',x=-2.5,y=-320,z=-.5,color=GRAY)
            b.put('3005',x=-3.5,y=-320,z=-.5,color=GRAY)
        else:
            b.put('3039',x=x,y=-320,z=-.5,color=GRAY)
        b.put('3039',x=x,y=-320,z=2.5,color=GRAY,orient=spin(UP,180))
    for x in (-2,2):
        b.put('3001',x=x,y=-320,z=1,color=GRAY)
    b.put('3034',y=-328,z=1,color=GRAY)
    for x in (-3,-1,1,3):
        b.put('3068b',x=x,y=-336,z=1,color=GRAY)
    return b.model

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('model.mpd')
    view(model,'preview.png',az=35,el=18)
    view(model,'back.png',az=145,el=20)

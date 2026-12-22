"""The Emerald Corsair: a sea serpent curls around a little pirate sloop."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view
import numpy as np


def build():
    model = Assembly('The Emerald Corsair')
    # Every grid placement is authored as an exact connector attachment.
    placed = []
    def put(stem, c, x, y, z, rot=0):
        orient = spin(UP, rot) if isinstance(rot, (int, float)) else rot
        pose = move(x*20, y, z*20) @ orient
        for typ in ('hole', 'tube'):
            for hi,h in enumerate(connectors(stem, typ)):
                point = pose(h.at)
                direction = pose.dir(h.axis)
                for p in reversed(placed):
                    for st in (*p.stud, *p.open):
                        if np.linalg.norm(np.subtract(point,st.at)) < 1e-6 and np.linalg.norm(np.subtract(direction,st.axis)) < 1e-6:
                            q = model.attach(stem, to=st, by=(typ, hi), orient=orient, color=c)
                            assert np.linalg.norm(np.subtract(q.pose.t,pose.t)) < 1e-6
                            placed.append(q)
                            return q
        raise ValueError(f'No support for {stem} at {x,y,z}')
    base = model.add('91405', color='bright green')
    placed.append(base)
    # A deep-water to turquoise mosaic, with sloping wave faces on the near edge.
    for z, cols in [(-7, ['blue']*4),(-5,['blue','blue','dark azure','dark azure']),(-3,['dark azure','dark azure','medium azure','medium azure'])]:
        for x,c in zip((-6,-2,2,6),cols): put('3001',c,x,-24,z)
    for x in (-6,-2): put('3001','medium azure',x,-24,-1)
    for x in (1.5,4.5): put('3002','blue',x,-24,-1)
    put('3003','blue',7,-24,-1)
    for x in (-6.5,-3.5): put('3002','blue',x,-24,1)
    for x in (-1,1,3): put('3003','blue',x,-24,1)
    for x in (5,7): put('3003','medium azure',x,-24,1)
    for x in (-7,-5): put('3003','medium azure',x,-24,3)
    for x in (-3,-1,1,3): put('3039','blue',x,-24,3.5)
    for x in (5,7): put('3045','medium azure',x-.5,-24,3.5)
    for x in (-7,-5): put('3045','medium azure',x-.5,-24,5.5)
    for z in (4.5,5.5):
        for j,x in enumerate((-3,-1,1,3,5,7)):
            put('3004','dark azure' if j<4 else 'medium azure',x,-24,z)
    for z in (6.5,7.5):
        for x in (-7,-5,-3,-1,1,3,5,7): put('3004','dark blue',x,-24,z)

    # The sloop: narrow keel, flared bow/stern, open deck and log-plank sides.
    for z in (1,3): put('3795','reddish brown',0,-32,z)
    for x in (-3.5,3.5): put('3710','tan',x,-32,2,90)
    for z in (1,3):
        for x in (-1.5,1.5): put('3002','reddish brown',x,-56,z)
        put('3660b','reddish brown',-3.5,-56,z,-90)
        put('3660b','reddish brown',3.5,-56,z,90)
    for x in (-2,2): put('3020','tan',x,-64,2)
    for x in (-4.5,4.5): put('3023b','tan',x,-64,2,90)
    for z in (.5,3.5):
        for x in (-3,-1,1,3): put('30136','dark orange',x,-80,z)
        put('15207','reddish brown',0,-104,z,0 if z==.5 else 180)
    for x in (-3.5,3.5): put('3010','reddish brown',x,-104,2,90)
    for z in (1.5,2.5):
        put('3040b','reddish brown',-4.5,-88,z,-90)
        put('50950','tan',-5.5,-112,z,90)
    # Raised stern, a latticed transom and a tiny cargo hatch.
    for z in (1.5,2.5): put('3005','medium nougat',4.5,-88,z)
    put('30044','reddish brown',4.5,-152,2,90)
    # The rounded stern window supplies a restrained period detail.
    win=placed[-1]
    pane=model.attach('30046',to=win.hinge[0],by=('hinge',0),color='black')
    placed.append(pane)
    put('3068b','dark tan',-1,-72,2)
    put('3023b','tan',.5,-72,2,90)
    # Mast and spar. The white sail is a thin brick-built stepped canvas.
    put('3062b','reddish brown',.5,-96,2.5)
    put('3062b','dark orange',.5,-120,2.5)
    put('3622','tan',.5,-144,2.5)
    for y,stem in [(-168,'3004'),(-192,'2877'),(-216,'3004')]:
        for x in (-1,2): put(stem,'white',x,y,2.5)
        put('3062b','dark orange' if y>-216 else 'reddish brown',.5,y,2.5)
    for x,r in [(-.5,-90),(1.5,90)]: put('60481a','white',x,-264,2.5,r)
    put('3005','white',.5,-240,2.5)
    put('3005','white',.5,-264,2.5)
    # A black pennant with a white skull: eye disks over a square jaw.
    for x in (.5,1.5):
        flag=put('47905','black',x,-288,2.5,180)
        if x == .5:
            jaw_tile=model.attach('3069b',to=flag.open[1],by=('hole',0),orient=spin((1,0,0),90),color='white')
            placed.append(jaw_tile)
    for x in (.5,1.5):
        flag=put('47905','black',x,-312,2.5,180)
        eye=model.attach('98138p07',to=flag.open[1],by=('tube',0),color='white')
        placed.append(eye)
    put('3040b','black',2.5,-336,2.5,-90)

    # Sea serpent: a broad submerged shoulder narrowing into a sweeping neck.
    put('3001','dark green',-4,-48,-3)
    put('3001','green',-4,-72,-4)
    put('3001','dark green',-4,-96,-4)
    put('3003','green',-4,-120,-3)
    for x in (-5.5,-2.5): put('3040b','green',x,-120,-3.5)
    # The pale belly uses inverted slopes to make the forward cantilever gradual.
    for y,z in [(-144,-2.5),(-168,-1.5),(-192,-.5)]:
        put('3660b','lime',-4,y,z,180)
        if y == -144:
            put('3004','dark green',-4,y,z-1)
        elif y == -168:
            for x in (-4.5,-3.5): put('3040b','green',x,y,z-1)
        else:
            put('3039','green',-4,y,z-1)
    put('3001','green',-4,-216,1,90)
    put('3039','green',-4,-240,-.5)
    put('3004','dark green',-4,-240,.5)
    # Dorsal crest follows the outside of the curve.
    for x in (-4.5,-3.5): put('3005','lime',x,-120,-4.5)
    put('3039','lime',-4,-144,-4.5)
    # A dark mouth between the jaw and snout, with two white fangs.
    put('3004','black',-4,-240,1.5)
    jaw=put('3021','green',-4,-248,2.5,90)
    for h in jaw.hole:
        if abs(h.at[2]-70)<1e-6:
            tooth=model.attach('3005',to=h,by=('stud',0),orient=ID,color='white')
            placed.append(tooth)
    for x in (-4.5,-3.5):
        for z in (1.5,2.5):
            q=put('4070','green',x,-272,z,-90 if x==-4.5 else 90)
            if z==1.5:
                eye=model.attach('98138p07',to=q.open[0],by=('tube',0),color='white')
                placed.append(eye)
    put('3039','green',-4,-296,1.5)
    put('3039','green',-4,-296,2.5,180)

    # A second emergence behind the stern completes the creature's implied body.
    put('3001','dark green',5,-48,-3)
    put('3001','dark green',6,-72,-3)
    put('3001','green',6,-96,-4)
    put('3003','green',6,-120,-4)
    put('3039','lime',4,-120,-3.5)
    put('3039','lime',5,-96,-2.5,180)
    for x in (5.5,6.5): put('60481a','dark green',x,-168,-4.5)
    # Wake curls, translucent splashes and short white foam streaks.
    for x,z,r in [(-6.5,-1.5,0),(.5,-4.5,90),(6.5,.5,0),(1.5,5.5,90)]:
        put('50950','medium azure',x,-48,z,r)
    for x,z in [(-5.5,-5.5),(.5,-1.5)]:
        put('3039','trans clear',x-.5,-48,z)
    for x,z,r in [(-6.5,2,90),(5,4.5,0)]: put('3069b','white',x,-32,z,r)
    for x,z in [(2.5,-6),(3.5,-6),(-6.5,5),(-5.5,5)]:
        put('93273','medium azure',x,-24,z)
    return model

if __name__ == '__main__':
    scene=build()
    check(scene)
    output = Path(__file__).resolve().parent
    scene.write(output / 'model.mpd')
    view(scene, output / 'preview.png', az=30, el=25)
    view(scene, output / 'back.png', az=210, el=25)

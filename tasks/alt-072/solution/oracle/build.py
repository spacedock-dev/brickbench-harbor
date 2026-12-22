"""Chimney Keeper: a brick-built stork and its two eggs above a cottage."""
from pathlib import Path

from brickagent import Assembly, Pose, UP, move, spin, connectors, placement, check, view
import numpy as np


def build():
    m = Assembly('Chimney Keeper')
    tops = []

    def remember(o):
        tops.extend(o.stud)
        tops.extend(o.open)
        return o

    def put(stem, color, x, y, z, angle=0, orient=None, direct=False):
        """Place on an exact connector; direct inserts are secured by later courses."""
        r = orient or spin(UP, angle)
        desired = move(x,y,z) @ r
        if not direct:
            for h in (*connectors(stem, 'hole'), *connectors(stem, 'tube'), *connectors(stem, 'post')):
                p = desired(h.at)
                axis = desired.dir(h.axis)
                for t in reversed(tops):
                    if np.linalg.norm(np.array(p)-t.at) < 1e-6 and np.linalg.norm(np.array(axis)-t.axis) < 1e-6:
                        try:
                            pose = placement(t,h,orient=r)
                        except ValueError:
                            continue
                        if np.linalg.norm(np.array(pose.t)-desired.t) < 1e-6:
                            return remember(m.attach(stem, to=t, by=h, orient=r, color=color))
            raise ValueError(f'No support for {stem} {color} at {(x,y,z)}')
        return remember(m.add(stem, pose=desired, color=color))

    # A compact landscaped display plinth.
    put('91405','bright green',0,0,0,direct=True)
    # Cream walls, timber bands, and two recessed side windows.
    for row in range(6):
        c = 'medium nougat' if row in (0,5) else 'bright light yellow'
        for x in (-60,60): put('3004',c,x,-24*(row+1),-50)
    door = put('60596','black',0,-144,-50)
    remember(m.attach('60623',to=door.hinge[0],by=('hinge',0),yaw=0,color='yellow'))

    for x in (-70,70):
        put('3010','bright light yellow',x,-24,0,90)
        put('3023b','orange',x,-32,-20,90)
        window=put('30044','reddish brown',x,-96,-20,90)
        remember(m.attach('30046',to=window.hinge[1 if x<0 else 0],by=('hinge',0),orient=spin(UP,90),color='black'))

        for i,y in enumerate((-48,-72,-96)):
            put('3004','tan' if i<2 else 'medium nougat',x,y,20,90)
        for y in (-120,-144): put('3010','bright light yellow',x,y,0,90)
    for row,c in enumerate(('light bluish gray','reddish brown','medium nougat','light bluish gray','dark orange','bright light yellow')):
        if c=='medium nougat':
            for x in (-60,-20,20,60): put('3004',c if x<0 else 'light bluish gray',x,-24*(row+1),50)
        elif c=='dark orange':
            put('3009',c,-20,-24*(row+1),50)
            put('3004','dark red',60,-24*(row+1),50)
        else:
            for x in (-40,40):put('3010',c,x,-24*(row+1),50)

    # Roof deck with a one-stud overhang, layered magenta tiles and dark ridge.
    for z in (-60,60):put('3034','light bluish gray',0,-152,z)
    put('3032','yellow',-20,-152,0)
    put('3020','tan',60,-152,0,90)
    for x in (-40,40):
        put('3037','magenta',x,-176,-50)
        put('3037','magenta',x,-176,50,180)
    for x in (-70,70):
        for z in (-30,30):put('3005','magenta',x,-176,z)
    for x in (-60,-20,20,60):
        put('3039','magenta',x,-200,-30)
        put('3039','magenta',x,-200,30,180)
    # The raised central strip supports the roof ridge and chimney.
    for x in (-40,40):put('3001','dark tan',x,-176,0)
    put('2456','dark red',-20,-200,0)
    put('3003','dark red',60,-200,0)
    for y,c in ((-224,'light bluish gray'),(-248,'dark red')):
        for z in (-10,10):put('3004',c,40,y,z)
    for z in (-10,10):put('3004','light bluish gray',40,-272,z)
    put('3020','tan',40,-280,0)
    # Four inverted slopes flare the nest out from the chimney cap.
    put('3660b','reddish brown',10,-304,0,270)
    put('3660b','reddish brown',70,-304,0,90)
    put('3660b','reddish brown',40,-304,-10)
    put('3660b','reddish brown',40,-304,10,180)

    # Broad timber nest: staggered floor seams, log courses and rounded corners.
    for z in (-20,20):
        put('3795','reddish brown',20,-312,z)
        put('3022','tan',100,-312,z,direct=True)
    for z in (-30,30):
        for x in (-20,20):put('30136','dark orange',x,-336,z)
        put('3010','reddish brown',80,-336,z)
    for x,z in ((-10,-30),(30,30),(90,-30)):put('6141','reddish brown',x,-344,z)
    for x in (110,):
        for z in (-10,10):put('3062b','dark orange',x,-336,z)
    for x in (40,80):
        for z in (-10,10):put('3023b','tan',x,-320,z)
        put('30367c','white',x,-344,0)

    # White belly and shoulders around two staggered side-stud wing mounts.
    put('3004','red',-10,-336,0,90)
    for z in (-10,10):
        put('47905','red',-10,-360,z,90)
        put('6141','red',-10,-368,z)
    put('3660b','white',-10,-392,0,90)
    near=put('47905','black',-10,-416,-10)
    far=put('47905','black',10,-416,10)
    put('6215','white',0,-440,0)
    for z in (-10,10):put('3040b','white',10,-464,z,90)
    for mount,idx,side in ((near,0,-1),(far,1,1)):
        r=Pose((0,0,-1, -1,0,0, 0,1,0) if side<0 else (0,0,-1, 1,0,0, 0,-1,0))
        wing=remember(m.attach('3040b',to=mount.open[idx],by=('hole',1),orient=r,color='black'))
        remember(m.attach('85984',to=wing.stud[0],by=('hole',0),orient=spin((1,0,0),90 if side<0 else -90),color='black'))
    # A thin neck and an all-white crown and cheeks.
    for y in (-464,-488,-512,-536):put('3005','white',-10,y,-10)
    face=put('47905','black',-10,-560,-10,90)
    put('3004','white',0,-560,10,direct=True)
    for z,a,eyeidx in ((-10,0,1),(10,180,0)):
        cheek=put('44728','white',-20,-568,z,a)
        remember(m.attach('98138p07',to=cheek.open[eyeidx],by=('tube',0),color='white'))
        remember(m.attach('3069b',to=cheek.open[2],by=('hole',0),color='white'))
    put('6215','white',-20,-592,0)
    # A slender red bill has a tapered profile and a stud-free tip.
    beak_r=Pose((0,1,0, 0,0,1, 1,0,0))
    base=remember(m.attach('3004',to=face.open[1],by=('hole',0),orient=beak_r,color='red'))
    taper_r=Pose((0,1,0, 0,0,-1, -1,0,0))
    bill=remember(m.attach('60481a',to=base.stud[0],by=('hole',1),orient=taper_r,color='red'))
    remember(m.attach('54200',to=bill.stud[0],by=('hole',0),orient=taper_r,color='red'))

    # Garden path, white picket rails, and flowers at the cottage corners.
    for z in (-80,-120):put('3068b','dark tan',0,-8,z)
    for x in (-110,110):put('15332','white',x,-48,-100,90)
    for x,z in ((-110,-50),(110,-50),(-110,70)):
        leaf=put('4727','bright green',x,-24,z)
        remember(m.attach('33291',to=leaf.open[0],by=('tube',0),color='dark pink'))
    return m

if __name__ == '__main__':
    folder = Path(__file__).resolve().parent
    model = build()
    check(model)
    model.write(folder / 'model.mpd')
    view(model, folder / 'preview.png', az=325, el=24)

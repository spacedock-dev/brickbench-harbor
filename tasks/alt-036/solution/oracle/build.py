"""A cheerful blue genie, emerging from an ornate lamp on a woven rug."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view
import numpy as np


def build():
    m = Assembly('Genie of the Sapphire Lamp')
    placed = []

    def put(stem, color, x, y, z, rot=ID, ground=False):
        """Seat the authored pose using an exact available stud connection."""
        pose = move(x, y, z) @ rot
        for h in connectors(stem):
            if h.type not in ('hole', 'tube', 'post'):
                continue
            hp = np.array(pose(h.at))
            for old in reversed(placed):
                for s in (*old.stud, *old.open):
                    if compatible(s, h) and np.linalg.norm(hp-np.array(s.at)) < 1e-7 and np.linalg.norm(np.array(pose.dir(h.axis))-s.axis) < 1e-7:
                        p = m.attach(stem, color=color, to=s, by=h, orient=rot)
                        placed.append(p)
                        return p
        if not ground:
            raise ValueError(f'No exact support for {stem} at {(x,y,z)}')
        p = m.add(stem, color=color, pose=pose)
        placed.append(p)
        return p

    # Two thin foundations are locked together by the rug's staggered mosaic.
    put('3028', 'bright green', 0, 0, -40, ground=True)
    put('3029', 'dark bluish gray', 0, 0, 60, ground=True)
    for z in (-90,90):
        for x in (-100,-60,-20,20,60,100):
            put('3004','dark blue',x,-24,z)
    for x in (-110,110):
        for z in (-60,-20,20,60):
            put('3004', 'dark blue' if abs(z)==60 else 'dark red', x,-24,z,spin(UP,90))
    palette = [
        ['dark purple','bright pink','dark red','bright pink','dark purple'],
        ['bright pink','orange','yellow','orange','bright pink'],
        ['bright pink','orange','yellow','orange','bright pink'],
        ['dark purple','bright pink','dark red','bright pink','dark purple'],
    ]
    for row,z in enumerate((-60,-20,20,60)):
        for col,x in enumerate((-80,-40,0,40,80)):
            put('3003',palette[row][col],x,-24,z)
    for x in (-120,120):
        for z in (-50,50):
            put('3023b','tan',x,-32,z)

    # Lamp: a low foot, curved belly, open handle, lid and long tapered spout.
    put('3032','yellow',-40,-32,0)
    put('3001','yellow',-40,-56,0)
    put('6081','yellow',-40,-72,-10)
    put('6081','yellow',-40,-72,10,spin(UP,180))
    put('3022','tan',-40,-72,0)
    flower=m.attach('98262',to=placed[-1].stud[2],by=('tube',0),color='yellow')
    placed.append(flower)
    knob=m.attach('33291',to=flower.stud[0],by=('tube',0),color='bright light orange')
    placed.append(knob)
    put('3710','tan',-100,-72,10)
    put('3004','bright light yellow',-120,-96,10)
    put('3005','yellow',-70,-96,10)
    put('3659','red',-100,-120,10)
    # The spout narrows to two studs, and also acts as the smoke's structural root.
    put('3020','tan',40,-40,0)
    put('3039','bright light orange',10,-64,0,spin(UP,90))
    put('3023b','orange',60,-48,-10)
    put('3023b','orange',60,-48,10)

    # A progressively widening, curving blue smoke column.
    # Narrow tail turns out to the right, then sweeps back toward the body.
    put('3004','medium azure',50,-72,0,spin(UP,90))
    put('3660b','medium azure',50,-96,0,spin(UP,90))
    smoke1 = [put('47905','black',x,-120,-10) for x in (50,70)]
    put('3039','blue',60,-120,30)
    put('3660b','medium azure',50,-144,0,spin(UP,-90))
    put('3003','medium azure',40,-168,0)
    put('3660b','medium azure',30,-192,0,spin(UP,-90))
    smoke2 = [put('47905','black',x,-216,-10) for x in (10,30)]
    put('3039','blue',20,-216,30)
    put('3660b','medium azure',10,-240,0,spin(UP,-90))
    for holder in smoke1 + smoke2:
        curve = m.attach('50950',to=holder.open[0],by=('hole',3),orient=spin((1,0,0),90),color='medium azure')
        placed.append(curve)
    # Waist spreads above the smoke, with a red sash.
    put('3001','blue',0,-264,0)
    put('3001','red',0,-288,0)
    # Torso grows into a broad, muscular chest.
    put('3001','blue',0,-312,0)
    put('3003','blue',0,-336,0)
    for x,r in ((-30,-90),(30,90)):
        for z in (-10,10):
            put('3665a','medium azure',x,-336,z,spin(UP,r))
    put('3002','blue',-30,-360,-20)
    put('3002','blue',30,-360,-20)
    put('3002','blue',-30,-360,20)
    put('3002','blue',30,-360,20)
    put('3001','blue',0,-384,20)
    for x in (-50,-30,-10,10,30,50):
        put('3040b','medium azure',x,-384,-10)

    # Shoulder blocks and two bent arms. The right fist is held higher than the left.
    put('3004','dark azure',-50,-384,20,spin(UP,90))
    put('3004','dark azure',50,-384,20,spin(UP,90))
    # Arms branch from the upper shoulders through overhanging plates.
    put('3020','medium azure',-80,-392,0)
    put('3020','medium azure',80,-392,0)
    put('3003','blue',-80,-416,0)
    put('3003','blue',80,-416,0)
    put('3003','yellow',-80,-440,0)
    put('3003','yellow',80,-440,0)
    put('3003','medium azure',-80,-464,0)
    put('3003','medium azure',80,-464,0)
    for x in (-90,-70):
        put('93273','medium azure',x,-456,0)
    put('3003','blue',80,-488,0)
    for x in (70,90):
        put('93273','medium azure',x,-480,0)

    # Neck, wide friendly face, ears and a black topknot.
    put('3031','blue',0,-392,0)
    for x in (-10,10):
        put('3040b','black',x,-416,-10)
    for x in (-30,30):
        put('3004','medium azure',x,-416,0,spin(UP,90))
    put('3003','medium azure',0,-416,20)
    lower=put('30414','blue',0,-440,-10)
    put('3010','medium azure',0,-440,10)
    eyes=put('30414','blue',0,-464,-10)
    put('3010','medium azure',0,-464,10)
    for i in (0,3):
        eye=m.attach('98138p07',to=eyes.open[i],by=('tube',0),orient=spin((1,0,0),90),color='white')
        placed.append(eye)
    # White smile under the eyes.
    smile=m.attach('3069b',to=lower.open[1],by=('hole',0),orient=spin((1,0,0),90),color='white')
    placed.append(smile)
    for i in (1,2):
        nose=m.attach('54200',to=eyes.open[i],by=('hole',0),orient=spin((1,0,0),90),color='medium azure')
        placed.append(nose)
    put('3710','blue',0,-472,-10)
    ear_l=put('4081b','blue',-30,-472,10,spin(UP,-90))
    ear_r=put('4081b','blue',30,-472,10,spin(UP,90))
    for ear,idx in ((ear_l,1),(ear_r,0)):
        gold=m.attach('6141',to=ear.open[idx],by=('tube',0),orient=spin((1,0,0),90),color='trans orange')
        placed.append(gold)
    for x in (-30,30):
        put('3040b','black',x,-496,10)
    for x in (-10,10):
        put('3004','black',x,-496,0,spin(UP,90))
    put('3004','black',0,-520,10)
    put('85984','black',0,-520,10)
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    from pathlib import Path
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=18, width=1400, height=1200)

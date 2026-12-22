"""Hugsy: a smiling upholstered armchair built from ordinary LEGO elements."""
from pathlib import Path

import numpy as np
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, parts, check, view

BLUE = 'blue'
TRIM = 'dark blue'
FRONT = spin((1, 0, 0), 90)


def put(a, stem, x=0, y=0, z=0, color=BLUE, rot=ID, loose=False):
    """Seat an element at a planned grid location using a real exposed connector."""
    desired = move(x, y, z) @ rot
    source = a.add(stem, pose=desired, color=color) if loose else None
    if source is not None:
        return source
    # Exact matching is deliberate: no connector tolerance is used to author the build.
    mat = desired.matrix
    for typ in ('hole', 'tube', 'post'):
        for c in connectors(stem, typ):
            pt = mat[:3, :3] @ np.array(c.at) + mat[:3, 3]
            axis = mat[:3, :3] @ np.array(c.axis)
            for p in reversed(a.children):
                if isinstance(p.what, Assembly):
                    continue
                for st in ('stud', 'open'):
                    for t in p.connectors(st):
                        if np.linalg.norm(pt - np.array(t.at)) < 1e-7 and abs(np.dot(axis, t.axis)) > .999999 and compatible(t, c):
                            return a.attach(stem, to=t, by=c, orient=rot, color=color)
    raise ValueError(f'No support for {stem} at {x,y,z}')


def foundation(a, y, loose=False):
    for x in (-80, 80):
        put(a, '3028', x, y, 0, rot=spin(UP, 90), loose=loose)
    put(a, '3034', 0, y, -40, rot=spin(UP, 90), loose=loose or y == -8)
    put(a, '3020', 0, y, 80, rot=spin(UP, 90), loose=loose or y == -8)


def face():
    a = Assembly('expressive_backrest')
    bottom = put(a, '3030', z=-40, loose=True)
    put(a, '3030', z=40, loose=True)
    # Vertical padded edge rolls.
    for side in (-1, 1):
        put(a, '3034', x=side*120, rot=spin(UP, 90), loose=True)
        for zz in (-60, -20, 20, 60):
            put(a, '15068', side*120, 0, zz, rot=spin(UP, -side*90))
    # A tile mosaic makes an open smile with raised corners and a round lower edge.
    # The black opening has a broad tooth band and a little tongue at the bottom.
    mouth = {(xx,zz) for xx in (-70,-50,-30,-10,10,30,50,70) for zz in (-10,10,30)}
    for xx in (-90,-70,-50,-30,-10,10,30,50,70,90):
        for zz in (-70,-50,-30,-10,10,30,50,70):
            if (xx, zz) in mouth or zz in (-50,-30):
                continue
            # Plates behind the eyes are covered by the white dishes.
            if zz == 70 and xx in (-50, 50):
                continue
            put(a, '3070b', xx, -8, zz)
    for xx in (-80,-40,0,40,80):
        put(a,'15068',xx,0,-40)
    for xx in (-30,-10,10,30):
        for zz in (-10,10):
            if zz==-10 and abs(xx)==10:
                continue
            put(a,'3070b',xx,-8,zz,color='black')
    put(a,'6636',0,-8,30,color='white')
    for xx in (-70,70):
        put(a,'3070b',xx,-8,30,color='black')
    put(a,'27925',50,-8,10,color='black')
    put(a,'27925',-50,-8,10,color='black',rot=spin(UP,-90))
    put(a,'25269',50,-8,10,color='black')
    put(a,'25269',-50,-8,10,color='black',rot=spin(UP,-90))
    tongue=put(a,'3023',0,-8,-10,color='black')
    a.attach('1748',to=tongue.stud[0],by=('hole',0),orient=ID,color='bright pink')
    # Eyes: convex white domes, black pupils and bright catchlights.
    for ex in (-50, 50):
        ext = a.attach('3623', to=a.children[1].stud.near((ex,0,70)), by=('hole',0), orient=spin(UP,90), color=BLUE)
        # Explicit connector selection keeps the eye centered above the backrest.
        rim = a.attach('60474', to=ext.stud.near((ex,-8,90)), by=('tube',4), orient=ID, color='black')
        offset = a.attach('18674', to=rim.stud.near((ex-10,-16,80)), by=('hole',0), orient=ID, color='black')
        offset2 = a.attach('6141', to=offset.open[0], by=('tube',0), orient=ID, color='black')
        offset3 = a.attach('6141', to=offset2.stud[0], by=('tube',0), orient=ID, color='black')
        offset4 = a.attach('6141', to=offset3.stud[0], by=('tube',0), orient=ID, color='black')
        offset5 = a.attach('6141', to=offset4.stud[0], by=('tube',0), orient=ID, color='black')
        eye = a.attach('3960', to=offset5.stud[0], by=('tube',0), orient=ID, color='white')
        pupil = a.attach('4740', to=eye.stud[0], by=('tube',0), orient=ID, color='black')
        a.attach('98138', to=pupil.open[0], by=('tube',0), orient=ID, color='white')
        mirrored = ex > 0
        for dx, dz, angle in ((-30,10,-65),(10,30,-90),(30,10,-115)):
            if mirrored:
                dx, angle = -dx, -angle
            top = rim.stud.near((ex+dx,-16,90+dz))
            for _ in range(1 if dz==30 else 3):
                spacer = a.attach('3024',to=top,by=('hole',0),orient=ID,color='black')
                top=spacer.stud[0]
            clip = a.attach('4081b', to=top, by=('hole',0), orient=spin(UP,angle), color='black')
            a.attach('13564', to=clip.open[1 if mirrored else 0], by=('post',0), orient=spin(UP,angle+180 if mirrored else angle), color='black')
    return a, bottom.hole[0]


def pillow():
    a=Assembly('red_throw_pillow')
    p=put(a,'3020',0,0,-10,color='dark red',loose=True)
    put(a,'3710',0,0,20,color='dark red',loose=True)
    straps=[]
    for hi in (2,4):
        straps.append(a.attach('3623',to=p.hole[hi],by=('stud',0),orient=spin(UP,90),color='dark red'))
    for zz in (-20,0,20):
        put(a,'93273',0,0,zz,color='red',rot=spin(UP,90))
    for zz in (-20,20):
        put(a,'3069b',0,-8,zz,color='red')
    return a,straps[0].hole[0]


def build():
    a=Assembly('Hugsy the blue armchair')
    # Four compact feet; subsequent crossing plates lock the frame together.
    for x in (-110,110):
        for z in (-90,90):
            put(a,'3941',x,0,z,color=TRIM,loose=True)
    foundation(a,-8)
    for y,sgn in ((-32,-1),(-56,1)):
        for zz in (-100,-60,-20,20,60,100):
            put(a,'3006',sgn*40,y,zz)
            put(a,'3001',-sgn*100,y,zz)
    foundation(a,-64)
    # Seat cushion core.
    for xx in (-40,40):
        for zz in (-80,-40,0,40):
            put(a,'3001',xx,-88,zz)
    for xx in (-40,40):
        put(a,'88930',xx,-88,-80,rot=spin(UP,180))
        put(a,'88930',xx,-88,40)
        put(a,'87079',xx*1.5,-96,-20,rot=spin(UP,90))
        put(a,'2431',xx*.75,-96,-20,rot=spin(UP,90))
    put(a,'3068b',0,-96,-40)
    put(a,'3069b',0,-96,10)
    for py in (-96,-104):
        put(a,'3023',0,py,-10)
    anchor=put(a,'11211',0,-128,-10)
    cushion,cushion_ref=pillow()
    a.attach(cushion,to=anchor.open[0],by=cushion_ref,orient=FRONT)
    # A rolled front apron continues the upholstery down the plinth.
    for xx in (-100,-20,60):
        put(a,'30414',xx,-88,-110)
        put(a,'2431',xx,-96,-110)
    put(a,'11211',120,-88,-110)
    put(a,'3069b',120,-96,-110)
    for xx in (-120,-80,-40,0,40,80,120):
        put(a,'93606',xx,-48,-144,rot=FRONT @ spin(UP,180))
    # A raised backrest foot establishes the five-plate SNOT module grid.
    for yy in (-72,-80,-88,-96):
        put(a,'3832',-40,yy,100)
        put(a,'3020',100,yy,100)
    for yy in (-136,-176,-216,-256):
        for xx in (-120,-80,-40,0,40,80,120):
            put(a,'22885',xx,yy,90)
        # Rear spine uses brick-and-plate courses, concealing all SNOT mechanics.
        put(a,'3008',-60,yy+16,110)
        put(a,'3009',80,yy+16,110)
        for py in (yy+8,yy):
            put(a,'3460',-60,py,110)
            put(a,'3666',80,py,110)
    # Arms rise from the broad upholstered plinth.
    for side in (-1,1):
        for yy in (-88,-112,-136):
            put(a,'3001',side*120,yy,-60,rot=spin(UP,90))
            put(a,'3002',side*120,yy,10,rot=spin(UP,90))
        # A rounded L-shaped armrest turns toward the pillow.
        put(a,'37352',side*120,-160,-90)
        put(a,'6192a',side*120,-160,0,rot=spin(UP,90))
        reach=put(a,'6192a',side*100,-160,-60)
        # An underside plate supports the softly rounded inward end.
        if side==1:
            a.attach('3022',to=reach.hole[0],by=('stud',2),orient=ID,color=BLUE)
        else:
            a.attach('3022',to=reach.hole[6],by=('stud',0),orient=ID,color=BLUE)
        put(a,'37352',side*50,-160,-60,rot=spin(UP,90))
    for xx in (-120,-80,-40,0,40,80,120):
        put(a,'3022',xx,-264,100)
        put(a,'15068',xx,-264,100)
    put(a,'4162',-60,-272,110)
    put(a,'6636',80,-272,110)
    f,ref=face()
    # Locate the face via its bottom-left grid point.
    target=min((c for p in a.children if not isinstance(p.what,Assembly) for c in p.connectors('open')),key=lambda c: np.linalg.norm(np.array(c.at)-np.array((-90,-106,80))))
    a.attach(f,to=target,by=ref,orient=FRONT)
    return a


if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    assert len(parts(model)) <= 400
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=20)

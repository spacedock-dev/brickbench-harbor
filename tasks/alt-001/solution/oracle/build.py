"""The Blue Knight and the Great Garden Snail."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view


def builder(model):
    """Seat parts using exact matching stud positions in this assembly."""
    def put(stem, color, x, y, z, orient=ID):
        pose = move(x, y, z) @ orient
        for source in connectors(stem):
            if source.kind != 'hole':
                continue
            p = pose(source.at)
            axis = pose.dir(source.axis)
            for old in reversed(model.children):
                if isinstance(old.what, Assembly):
                    continue
                for target in (*old.stud, *old.open):
                    if compatible(target, source) and max(abs(a-b) for a,b in zip(p,target.at)) < 1e-7 and max(abs(a-b) for a,b in zip(axis,target.axis)) < 1e-7:
                        return model.attach(stem, to=target, by=(source.type,source.index), orient=orient, color=color)
        return model.add(stem, pose=pose, color=color)
    return put


def snail():
    m = Assembly('Great golden-shell snail')
    p = builder(m)
    # A low, long foot, with a broad head and a tapering tail.
    p('3001','lime',-70,-24,0,spin(UP,90))
    p('3002','lime',-20,-24,0)
    p('3002','lime',40,-24,0)
    for z in (-10,10):
        p('50950','tan',100,-24,z,spin(UP,90))
    p('3020','tan',-50,-32,0)
    p('3020','tan',30,-32,0)
    # Narrow shell foot and expanded lower corners.
    body_put=p
    p=lambda stem,col,x,y,z,orient=ID: body_put(stem,col,x-10,y,z,orient)
    p('3001','yellow',20,-56,0)
    p('3660b','tan',-10,-80,0,spin(UP,-90))
    p('3003','yellow',20,-80,0)
    p('3660b','tan',50,-80,0,spin(UP,90))
    # Orange path: enter at upper left, coil clockwise, curl back into center.
    rows = [
        [('3004','bright light yellow',-40),('3009','dark orange',40)],
        [('3004','bright light yellow',-40),('30136','dark orange',0),('3004','bright light yellow',40),('30136','dark orange',80)],
        [('3004','bright light yellow',-40),('3004','bright light yellow',0),('3004','bright light yellow',40),('30136','dark orange',80)],
        [('30136','dark orange',0),('30136','dark orange',40)],
    ]
    for i,row in enumerate(rows):
        y=-104-24*i
        for stem,col,x in row: p(stem,col,x,y,-10)
        back_colors=[['medium nougat','orange','orange','orange'],['medium nougat','orange','medium nougat','orange'],['medium nougat','medium nougat','medium nougat','orange'],[None,'orange','orange',None]][i]
        for x,col in zip((-40,0,40,80),back_colors):
            if col:p('3004',col,x,y,10)
        if i==3:
            for z,col in ((-10,'reddish brown'),(10,'tan')):
                p('3040b',col,-30,y,z,spin(UP,-90))
                p('3040b',col,70,y,z,spin(UP,90))
    # Sloped crown softens the shell's silhouette.
    for z,col in ((-10,'medium nougat'),(10,'tan')):
        p('3040b',col,-10,-200,z,spin(UP,-90))
        p('3040b',col,50,-200,z,spin(UP,90))
    p('3003','yellow',20,-200,0)
    for z in (-10,10):p('93273','yellow',20,-200,z,spin(UP,90))
    # Two separated, raised eye stalks look toward the knight.
    p=body_put
    for z in (-30,30):
        p('3005','lime',-80,-48,z)
        p('3005','lime',-80,-72,z)
        stalk=p('4070','green',-80,-96,z,spin(UP,-90))
        m.attach('98138p07',to=stalk.open[0],by=('tube',0),color='white')
        p('33291','bright green',-80,-104,z)
    return m


def knight():
    m=Assembly('Sir Azure, braced behind his shield')
    p=builder(m)
    for z in (-10,10):p('3040b','medium azure',-10,-24,z,spin(UP,90))
    p('3022','tan',0,-32,0)
    # A side stud carries the shield; the other side carries the lance hand.
    p('3005','light bluish gray',-10,-56,10)
    shoulder=p('47905','black',10,-56,-10,spin(UP,90))
    p('3005','light bluish gray',10,-56,10)
    # A horizontal hand clip holds the level lance clear of the armor.
    hand=p('4081b','blue',10,-64,-10)
    m.attach('3957b',to=hand.clip[0],by=('bar',0),orient=spin((0,0,1),90),color='light bluish gray')
    p('3023b','dark azure',-10,-64,0,spin(UP,90))
    p('3004','dark blue',-10,-88,0,spin(UP,90))
    p('3004','black',10,-88,0,spin(UP,90))
    p('3039','blue',-10,-112,0,spin(UP,90))
    # Shield: a rigid blue panel with a white heraldic band.
    shield=Assembly('Azure shield with white heraldry')
    q=builder(shield)
    base=q('3020','medium azure',0,0,0)
    for z in (-10,10):
        q('3069b','white',0,-8,z)
    # Blue border around the white band comes from the backing plate.
    m.attach(shield,to=shoulder.open[0],by=base.hole[4],orient=spin((0,0,1),90))
    return m


def build():
    scene=Assembly('A small matter of chivalry')
    p=builder(scene)
    ground=p('91405','bright green',0,0,0)
    scene.add(snail(),pose=move(50,0,0))
    scene.add(knight(),pose=move(-100,0,0))
    # Low grassy hummocks and flowers frame the encounter.
    for x,z,rot in [(-110,110,0),(110,-110,180),(-70,-110,90),(90,110,-90)]:
        scene.attach('3039',to=ground.stud.near((x,0,z)),by=('hole',0),orient=spin(UP,rot),color='green')
    for x,z in [(-130,-50),(-30,110),(130,-70)]:
        leaf=scene.attach('4727',to=ground.stud.near((x,0,z)),by=('tube',0),orient=ID,color='bright green')
        scene.attach('33291',to=leaf.open[0],by=('tube',0),color='dark pink')
    for x,z in [(-30,-70),(50,110)]:
        bloom=scene.attach('98262',to=ground.stud.near((x,0,z)),by=('tube',0),orient=ID,color='yellow')
        scene.attach('6141',to=bloom.stud[0],by=('tube',0),color='trans orange')
    for x,z in [(-10,-110),(10,110)]:
        scene.attach('3068b',to=ground.stud.near((x,0,z)),by=('hole',0),orient=ID,color='lime')
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=330, el=20)

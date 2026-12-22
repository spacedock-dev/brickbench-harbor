"""A buildable reef diorama with a low stone arch and opposed fish."""

from pathlib import Path

from brickagent import Assembly, ID, UP, at, spin, check, view


def fish_unit(title, reverse=False):
    f = Assembly(title)
    body = f.add('30414', color='blue')
    head, tail, middle = (3,0,2) if reverse else (0,3,1)
    turn = 270 if reverse else 90
    capturn = 90 if reverse else 270
    f.attach('98138p07',to=body.open[head],by=('tube',0),color='white')
    f.attach('3023b',to=body.open[1],by=('hole',0),orient=spin((1,0,0),90),color='orange')
    f.attach('50950',to=body.stud[head],by=('hole',1),orient=spin(UP,capturn),color='medium azure')
    f.attach('3665a',to=body.stud[tail],by=('hole',0),orient=spin(UP,turn),color='medium azure')
    f.attach('3040b',to=body.hole[tail],by=('stud',0),orient=spin(UP,turn),color='medium azure')
    f.attach('3665a',to=body.hole[middle],by=('open',0),orient=spin(UP,turn),color='medium azure')
    return f, body.hole[1 if reverse else 2]


def build():
    m = Assembly('Coral Garden — the low arch')
    front = m.add('3028', pose=at(z=2), color='bright green')
    back = m.add('3029', pose=at(z=-3), color='dark bluish gray')
    def on(part, x, z, color, base=front, orientation=ID, by=('hole',0)):
        return m.attach(part, to=base.stud.near((x,0,z)), by=by, orient=orientation, color=color)
    # A continuous blue seabed with a sandy strip at the rock's feet.
    water=[]
    for x in (-80,0,80):
        water.append(on('3031',x-30,30,'blue'))
    sand=[]
    for x in (-80,80):
        sand.append(on('3020',x-30,-10,'tan'))
    for x in (-20,20):
        sand.append(on('3022',x-10,-10,'tan'))
    foundations=[]
    for x in (-80,0,80):
        lock=on('3710',x-30,-30,'blue',base=back)
        if x != 0:
            foundations.append(m.attach('3020',to=lock.stud[0],by=('hole',0),orient=ID,color='medium azure'))
    backwater=[]
    for x in (-80,80):
        backwater.append(on('3020',x-30,-70,'medium azure',base=back))
    # Low rock arch, with chunky feet and a layered stone crown.
    arch = m.attach('15254',to=foundations[0].stud.near((-50,-16,-30)),by=('hole',0),orient=ID,color='light bluish gray')
    crown = m.attach('3034',to=arch.stud[0],by=('hole',2),orient=ID,color='light bluish gray')
    m.attach('85080',to=crown.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    m.attach('85080',to=crown.stud[14],by=('hole',0),orient=spin(UP,90),color='light bluish gray')
    m.attach('87079',to=crown.stud[4],by=('hole',0),orient=ID,color='light bluish gray')
    # Rounded rubble softens the arch's feet; tiled stone forms the display edge.
    for x in (-60,60):
        rubble=on('85080',x-10,-70,'light bluish gray',base=backwater[0 if x<0 else 1])
        m.attach('14769',to=rubble.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    for x in (-80,80):
        on('2431',x-30,-90,'light bluish gray',base=back)
    on('87079',-30,-90,'light bluish gray',base=back)
    # Red branching coral: unequal upright fingers on a horizontal branch.
    red=on('3003',-70,10,'red',base=sand[0])
    red=m.attach('3003',to=red.stud[0],by=('hole',0),orient=ID,color='red')
    branch=m.attach('3009',to=red.stud[0],by=('hole',2),orient=ID,color='red')
    for idx, angle, extension in [(0,270,False),(2,180,True),(5,90,False)]:
        target=branch.stud[idx]
        if extension:
            t=m.attach('3004',to=target,by=('hole',0),orient=spin(UP,90),color='red')
            target=t.stud[0]
        tip=m.attach('60481a',to=target,by=('hole',2),orient=spin(UP,angle),color='red')
        m.attach('6141',to=tip.stud[0],by=('tube',0),orient=ID,color='red')
    # Purple coral has a rounded stalk and lavender fork joints.
    purple=on('3941',70,10,'dark purple',base=sand[1])
    purple=m.attach('3941',to=purple.stud[0],by=('hole',0),orient=ID,color='dark purple')
    fork=m.attach('15397',to=purple.stud[0],by=('hole',2),orient=ID,color='medium lavender')
    for idx,angle,rise in [(0,270,0),(4,90,1),(3,180,0)]:
        target=fork.stud[idx]
        if rise:
            stalk=m.attach('3005',to=target,by=('hole',0),orient=ID,color='medium lavender')
            target=stalk.stud[0]
        tip=m.attach('60481a',to=target,by=('hole',2),orient=spin(UP,angle),color='dark purple')
        m.attach('6141',to=tip.stud[0],by=('tube',0),orient=ID,color='dark purple')
    # Golden branching coral between the arch and the seaweed.
    gold=on('3003',-10,50,'yellow',base=water[1])
    gold=m.attach('3003',to=gold.stud[0],by=('hole',0),orient=ID,color='yellow')
    bar=m.attach('3010',to=gold.stud[0],by=('hole',1),orient=ID,color='bright light yellow')
    for idx in (0,3):
        target=bar.stud[idx]
        if idx==3:
            t=m.attach('3004',to=target,by=('hole',0),orient=ID,color='bright light yellow')
            target=t.stud[0]
        for k in range(2):
            stem=m.attach('3005',to=target,by=('hole',0),orient=ID,color='yellow')
            target=stem.stud[0]
        m.attach('6141',to=target,by=('tube',0),orient=ID,color='trans orange')
    mid=m.attach('3004',to=bar.stud[1],by=('hole',0),orient=ID,color='bright light yellow')
    m.attach('6141',to=mid.stud[0],by=('tube',0),orient=ID,color='trans orange')
    # Green seaweed on the far side of the coral from the arch.
    for x,height,angle in [(-30,2,270),(10,3,180),(50,2,90)]:
        target=water[1 if x<40 else 2].stud.near((x,-8,90))
        for k in range(height):
            weed=m.attach('3004',to=target,by=('hole',0),orient=spin(UP,90),color='dark green')
            target=weed.stud[0]
        leaves=m.attach('4727',to=target,by=('tube',0),orient=ID,color='bright green')
        target=leaves.open[0]
        blade=m.attach('60481a',to=target,by=('hole',2),orient=spin(UP,angle),color='dark green')
    # Small yellow reef polyps at the two outer edges.
    for x,i in [(-110,0),(110,2)]:
        on('98262',x,50,'yellow',base=water[i],by=('tube',0))
    # Transparent stands put the fish on either side of the arch.
    for x,reverse in [(-90,False),(90,True)]:
        stand=on('87544',x,-70,'trans clear',base=backwater[0 if x<0 else 1],orientation=spin(UP,90))
        f,mount_hole=fish_unit('Left fish' if not reverse else 'Right fish', reverse)
        m.attach(f,to=stand.open[0],by=mount_hole,orient=ID)
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=20, el=35)
    view(model, output / 'back.png', az=210, el=35)

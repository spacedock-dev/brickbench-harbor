"""Castle courtyard chase, built exclusively from the supplied inventory."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, connectors


def chicken(label, eye='98138p07', beak='3023b'):
    a = Assembly(label)
    feet = a.add('3004', color='orange')
    body = a.attach('6215', to=feet.stud[0], by=('hole', 0), orient=ID, color='white')
    if beak == '3023b':
        bill = a.attach(beak, to=body.stud[0], by=('hole', 1), orient=ID, color='orange')
    else:
        bill = a.attach('33291', to=body.stud[0], by=('tube', 0), orient=spin(UP, 45), color='bright light orange')
    head = a.attach('47905', to=(bill.stud[1] if beak == '3023b' else bill.open[0]), by=('hole', 0), orient=ID, color='black')
    a.attach(eye, to=head.open[0], by=('tube', 0), color='white')

    if eye != '98138p0c':
        a.attach('98138p0c', to=head.open[1], by=('tube', 0), color='white')
    if beak == '3023b':
        crown = a.attach('6141',to=head.stud[0],by=('tube',0),color='red')
        mask = a.attach('44728',to=crown.stud[0],by=('hole',1),orient=spin(UP,-90),color='white')
        a.attach('54200',to=mask.stud[1],by=('hole',0),orient=ID,color='red')
        a.attach('3069b',to=mask.open[0],by=('hole',0),color='white')
    else:
        dome = a.attach('30367c',to=head.stud[0],by=('hole',0),orient=ID,color='white')
        a.attach('54200',to=dome.open[0],by=('hole',0),orient=ID,color='red')
    tail = a.attach('3660b',to=body.stud[2],by=('hole',0),orient=spin(UP,90),color='white')
    # Two birds have exposed studs suggesting raised tail feathers.
    if beak != '3023b':
        a.attach('3069b',to=tail.open[0],by=('hole',0),orient=spin(UP,90),color='white')
    return a, feet.hole[0]



def seated(a, stem, x, y, z, color, rotation=ID):
    """Seat a known grid position through an exact connector, including spanning bricks."""
    pose = move(x,y,z) @ rotation
    for typ in ('hole','tube'):
        for k, hole in enumerate(connectors(stem,typ)):
            wanted = pose(hole.at)
            for child in reversed(a.children):
                if isinstance(child.what, Assembly):
                    continue
                for stud in (*child.stud, *child.open):
                    if sum((u-v)**2 for u,v in zip(stud.at,wanted)) < 1e-12:
                        return a.attach(stem, to=stud, by=(typ,k), orient=rotation, color=color)
    raise ValueError(f'No support for {stem} at {x,y,z}')


def castle(m):
    # Offset courses, two stud depth, and a broad, clear central opening.
    for y, col in [(-24,'dark bluish gray'),(-48,'dark tan'),(-72,'light bluish gray')]:
        for x in (-80,80):
            seated(m,'3001',x,y,80,col)
    for y in (-120,-168):
        for x in (-100,-60,60,100):
            seated(m,'3245c',x,y,70,'light bluish gray')
    for y in (-96,-120):
        for x in (-80,80):
            seated(m,'3010',x,y,90,'light bluish gray')
    for y in (-144,-168):
        for x in (-100,-60,60,100):
            seated(m,'3004',x,y,90,'light bluish gray')
    for x in (-100,100):
        seated(m,'90195',x,-216,70,'light bluish gray')
    for y in (-192,-216):
        for x in (-70,70):
            seated(m,'3005',x,y,70,'light bluish gray')
    seated(m,'15254',0,-216,70,'light bluish gray')
    for x in (-80,80):
        seated(m,'3710',x,-224,70,'tan')
        seated(m,'87079',x,-176,100,'light bluish gray')
    seated(m,'87079',0,-224,80,'light bluish gray')
    for x in (-110,-50,50,110):
        seated(m,'3005',x,-248,70,'dark red')
    for x in (-110,110):
        pole = seated(m,'3957b',x,-256,70,'blue')
        flagrot = spin(UP,-60) @ spin((0,0,1),90)
        clip = m.attach('4081b',to=pole.bar[0],by=('clip',0),orient=flagrot,slide=25,color='blue')
        m.attach('85984',to=clip.stud[0],by=('hole',0),orient=flagrot @ spin(UP,90),color='red')


def shield():
    a = Assembly('Blue shield with steel boss and red crest')
    face = a.add('3031',color='blue')
    a.attach('14769',to=face.stud[5],by=('hole',0),orient=ID,color='dark bluish gray')
    a.attach('85984',to=face.stud[7],by=('hole',0),orient=ID,color='red')
    return a, face.hole[13]


def swordsman():
    a = Assembly('Blond green swordsman running')
    boot = a.add('3002',color='reddish brown',pose=spin(UP,90))
    ankle = a.attach('92582',to=boot.stud[0],by=('hole',0),orient=spin(UP,90),color='black')
    lean = spin((1,0,0),20)
    shin = a.attach('60471',to=ankle.hinge[0],by=('hinge',0),orient=lean,color='black')
    leg = a.attach('3003',to=shin.stud[0],by=('hole',0),orient=lean,color='dark tan')
    hip = a.attach('3021',to=leg.stud[0],by=('hole',0),orient=lean,color='green')
    # The second leg swings independently from the hip.
    rearhip = a.attach('60471',to=hip.hole[4],by=('stud',0),orient=lean,color='black')
    rearrot = spin((1,0,0),-70)
    rearankle = a.attach('92582',to=rearhip.hinge[0],by=('hinge',0),orient=rearrot @ spin(UP,90),color='black')
    rearleg = a.attach('3004',to=rearankle.hole[0],by=('stud',0),orient=rearrot,color='tan')
    # A raised forward boot, with a long toe, emphasizes the stride.
    a.attach('3002',to=rearleg.hole[0],by=('stud',0),orient=rearrot @ spin(UP,90),color='reddish brown')
    belly = a.attach('3001',to=hip.stud[0],by=('hole',0),orient=lean,color='green')
    chest = a.attach('3003',to=belly.stud[2],by=('hole',0),orient=lean,color='green')
    # Head: warm yellow chin, pale blond hair, and two expressive printed eyes.
    chin = a.attach('3003',to=chest.stud[0],by=('hole',0),orient=lean,color='yellow')
    eyes = a.attach('99206',to=chin.stud[0],by=('hole',0),orient=lean,color='light bluish gray')
    for stud in eyes.open:
        a.attach('98138p07',to=stud,by=('tube',0),orient=lean @ spin((1,0,0),90),color='white')
    fringe = a.attach('3004',to=eyes.stud[0],by=('hole',0),orient=lean,color='bright light yellow')
    # An elongated, tapered cap: the tall slopes lie horizontally behind the head.
    hat_front = []
    for stud in fringe.stud:
        hat_front.append(a.attach('4070',to=stud,by=('hole',1),orient=lean @ spin(UP,180),color='green'))
    cap = Assembly('Pointed green cap')
    left = cap.add('60481a',pose=move(-10,0,0),color='dark green')
    right = cap.add('60481a',pose=move(10,0,0),color='dark green')
    cap.attach('85984',to=left.stud[0],by=('hole',0),orient=ID,color='green')
    brim_mount = a.attach('6141',to=hat_front[0].open[0],by=('tube',0),color='dark bluish gray')
    a.attach(cap,to=brim_mount.stud[0],by=left.hole[0],orient=lean @ spin((1,0,0),-90))
    # Rounded hands, with a flat silver blade and a compact crossguard.
    for index, turn in [(0,-90),(6,90)]:
        shoulder = a.attach('4070',to=belly.stud[index],by=('hole',1),orient=lean @ (spin(UP,turn) if index == 0 else ID),color='green')
        handrot = lean @ (spin((0,0,1),-90) if index == 0 else spin((1,0,0),90) @ spin(UP,90))
        hand = a.attach('33291',to=shoulder.open[0],by=('tube',0),orient=handrot,color='bright light orange')
        if index == 6:
            guard = a.attach('61252',to=hand.open[0],by=('hole',0),orient=handrot,color='light bluish gray')
            grip = a.attach('6141',to=guard.stud[0],by=('tube',0),orient=handrot,color='reddish brown')
            a.attach('2431',to=grip.stud[0],by=('hole',0),orient=lean @ spin((0,0,1),35) @ spin((1,0,0),90) @ spin(UP,90),color='light bluish gray')
    back = a.attach('47905',to=belly.stud[7],by=('hole',0),orient=lean @ spin(UP,180),color='black')
    blue, mount = shield()
    a.attach(blue,to=back.open[0],by=mount,orient=lean @ spin((1,0,0),-90))
    return a, boot.hole[0]


def build():
    m = Assembly('Castle chicken chase')
    base = m.add('91405', color='bright green')
    path = seated(m,'3029',0,-8,-20,'dark bluish gray',spin(UP,90))
    castle(m)
    for x in (-20,20):
        for z in (-100,60):
            seated(m,'3068b',x,-16,z,'dark tan')
    hero, foot = swordsman()
    pedestal = m.attach('6141',to=path.stud.near((-10,-8,-50)),by=('tube',0),color='reddish brown')
    m.attach(hero,to=pedestal.stud[0],by=foot,orient=ID)
    for i, (x,z,eye,bill) in enumerate([(110,-10,'98138p07','3023b'),(-110,-30,'98138p07','3023b'),(10,90,'98138p0c','33291')]):
        bird, foot = chicken('Cucco %d' % (i+1), eye, bill)
        floor = path if i == 2 else base
        m.attach(bird, to=floor.stud.near((x,0,z)), by=foot, orient=spin(UP,90))
    for i,(x,z) in enumerate([(130,-130),(130,130),(-130,130)]):
        plant = m.attach('4727',to=base.stud.near((x,0,z)),by=('tube',0),color='bright green')
        if i < 2:
            bloom = m.attach('98262',to=plant.open[0],by=('tube',0),color='yellow')
            m.attach('6141',to=bloom.stud[0],by=('tube',0),color='red' if i == 0 else 'dark bluish gray')
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=30, el=25)

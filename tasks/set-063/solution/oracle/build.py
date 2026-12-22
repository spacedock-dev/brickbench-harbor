"""Painting the Roses Red — a brick-built Wonderland garden tableau.
All dimensions use native LDraw units; front is -Z.
"""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, parts

FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)


def put(a, stem, x=0, y=0, z=0, color='white', rot=ID):
    return a.add(stem, pose=move(x, y, z) @ rot, color=color)


def rose(kind):
    """Layered eight-petal roses, with a literally split red/white variant."""
    a = Assembly('Rose_' + kind)
    base = put(a, '3031', color='dark green')  # 4x4 backing, center tube mount
    def shade(x):
        return 'red' if kind == 'red' or (kind == 'half' and x >= 0) else 'white'
    # Four broad outer petals and four rounded corner petals form a rosette.
    for x in (-30,30):
        for z in (-30,30):
            a.attach('98138', to=base.stud.near((x,0,z)), by=('tube',0), orient=ID, color=shade(x))
        a.attach('1748', to=base.stud.near((x,0,-10)), by=('hole',0), orient=TURN, color=shade(x))
    for z in (-30,30):
        if kind == 'half':
            for x in (-10,10):
                a.attach('98138', to=base.stud.near((x,0,z)), by=('tube',0), orient=ID, color=shade(x))
        else:
            a.attach('1748', to=base.stud.near((-10,0,z)), by=('hole',0), orient=ID, color=shade(0))
    if kind == 'half':
        core = a.attach('4032a', to=base.stud.near((-10,0,-10)), by=('hole',0), orient=ID, color='white')
        for stud in core.stud:
            x = stud.at[0]
            bud = a.attach('24866', to=stud, by=('tube',0), orient=ID, color=shade(x))
            a.attach('24866', to=bud.open[0], by=('tube',0), orient=ID, color=shade(x))
    else:
        core = a.attach('87580', to=base.stud.near((-10,0,-10)), by=('hole',0), orient=ID, color=shade(0))
        pin = a.attach('6141', to=core.open[0], by=('tube',0), orient=ID, color=shade(0))
        cup = a.attach('43898', to=pin.stud[0], by=('tube',0), orient=ID, color=shade(0))
        inner = a.attach('4740', to=cup.open[0], by=('tube',0), orient=ID, color=shade(0))
        a.attach('24866', to=inner.open[0], by=('tube',0), orient=ID, color=shade(0))
    return a, base.tube.near((0, 8, 0))


def card_face(rank, task):
    a = Assembly('Card_face_' + str(rank))
    back = put(a, '3036', rot=TURN)
    # Seven of spades, five of spades, two of spades — the original gardeners.
    positions = {2: [(-10, 30), (10, -30)],
                 5: [(-30, 30), (30, 30), (0, 0), (-30, -30), (30, -30)],
                 7: [(-30, 40), (30, 40), (-30, 0), (30, 0), (-30, -40), (30, -40), (0, 20)]}[rank]
    # Inverted heart tiles form raised black spade pips on smooth white cards.
    # Offset central pips through jumper plates where needed.
    pipcells = set()
    for x, z in positions:
        # nearest regular cell is used for the underlying white plate
        cx = x if x % 20 == 10 else x + 10
        cz = z if z % 20 == 10 else z + 10
        pipcells.add((cx, cz))
    for x in range(-50, 51, 20):
        for z in range(-70, 71, 20):
            if abs(x) == 50 and z == (50 if task == 'ladder' else 10):
                continue
            stud = back.stud.near((x, 0, z))
            if (x, z) in pipcells:
                a.attach('3024', to=stud, by=('hole', 0), color='white', orient=ID)
            else:
                stem = '3070b'
                c = 'white'
                if (x, z) in [(-50, 70), (50, -70)]:
                    stem = '3070bpv' + str(rank)
                    c = 'black'
                a.attach(stem, to=stud, by=('hole', 0), color=c, orient=ID)
    for x, z in sorted(pipcells):
        mount = next(p for p in a.children if p.what == '3024' and abs(p.pose.t[0]-x)<.1 and abs(p.pose.t[2]-z)<.1)
        pipseat=mount.stud[0]
        if rank==7 and (x,z)==(30,10):
            offset=a.attach('3794b',to=pipseat,by=('hole',1),orient=ID,color='white')
            pipseat=offset.open[0]
        a.attach('39739', to=pipseat, by=('hole', 0), color='black', orient=spin(UP, 135))
    return a, back.hole.near((-30, 8, -50))


def gardener(rank, task):
    a = Assembly(f'Gardener_{rank}_{task}')
    feet = put(a, '3020', y=-8, color='black')
    # Rounded black toes and separate narrow legs.
    for x in (-30, 30):
        a.attach('98138', to=feet.stud.near((x, -8, -10)), by=('tube', 0), orient=ID, color='black')
        leg = a.attach('3005', to=feet.stud.near((x, -8, 10)), by=('hole', 0), orient=ID, color='black')
        a.attach('3005', to=leg.stud[0], by=('hole', 0), orient=ID, color='black')
    # Slim white spine, behind the broad, flat card.
    mounts = {}
    for y in (-80, -104, -128, -152, -176, -200):
        if y in (-80, -200):
            for x in (-30, -10, 10, 30):
                p = put(a, '87087', x, y, 10, 'white')
                mounts[(x, y)] = p
        else:
            put(a, '3010', 0, y, 10, 'white')
    face, seat = card_face(rank, task)
    a.attach(face, to=mounts[(-30, -80)].open[0], by=seat, orient=FRONT)
    # Heads are two studs wide: deliberately small relative to the cards.
    eyes = None
    for y in (-224, -248):
        f = put(a, '11211', 0, y, 10, 'tan')
        put(a, '3004', 0, y, 30, 'tan')
        if y == -248:
            eyes = f
        else:
            if task == 'spill':
                m = a.attach('3794b', to=f.open[0], by=('hole', 0), orient=FRONT, color='tan')
                a.attach('98138', to=m.open[0], by=('tube', 0), orient=FRONT, color='black')
            else:
                a.attach('1748', to=f.open[0], by=('hole', 0), orient=FRONT, color='black')
    for s in eyes.open:
        a.attach('98138p07', to=s, by=('tube', 0), orient=FRONT, color='white')
    cap = put(a, '87580', 0, -256, 20, 'black')
    spacer = a.attach('6141', to=cap.open[0], by=('tube',0), orient=ID, color='black')
    brim = a.attach('43898', to=spacer.stud[0], by=('tube', 0), orient=ID, color='black')
    a.attach('15395', to=brim.open[0], by=('tube', 0), orient=ID, color='red' if rank == 2 else 'black')
    # Flat plate arms extend from the sides of the card.
    # One arm reaches high with a brush; another supports a paint pail.
    armz = 50 if task == 'ladder' else 10
    hands = []
    # face backplate reference is the first occurrence inside the face definition
    plate = face.children[0]
    facecopy = next(p for p in a.children if p.what is face)
    for side in (-1, 1):
        target = facecopy.connector(plate.stud.near((side*50, 0, armz)))
        armrot=FRONT
        if task=='spill' and side==1:
            shoulder=a.attach('3024',to=target,by=('hole',0),orient=FRONT,color='white')
            shoulder=a.attach('3024',to=shoulder.stud[0],by=('hole',0),orient=FRONT,color='white')
            target=shoulder.stud[0]
            armrot=FRONT @ spin(UP,45)
        arm = a.attach('3623', to=target, by=('hole', 0 if side == 1 else 2), orient=armrot, color='black')
        end = arm.stud[2 if side == 1 else 0]
        handrot = FRONT @ (TURN if side == 1 else spin(UP, -90))
        if task == 'bucket' and side == 1:
            handrot = FRONT
        handseat=end
        if task=='spill' and side==1:
            wrist=a.attach('6141',to=end,by=('tube',0),orient=FRONT,color='tan')
            handseat=wrist.stud[0]
        hand = a.attach('61252', to=handseat, by=('hole', 0), orient=handrot, color='tan')
        hands.append(hand)
        for s in arm.stud[1:2]:
            if s.address != end.address:
                a.attach('98138', to=s, by=('tube', 0), orient=FRONT, color='black')
    if task == 'ladder':
        a.attach('93552', to=hands[1].clip[0], by=('bar', 0), orient=ID, color='red')
    elif task == 'bucket':
        # The raised bucket handle clips directly into the gardener's glove.
        pail, grip = filled_bucket()
        a.attach(pail, to=hands[1].clip[0], by=grip, orient=ID)
        a.attach('93552', to=hands[0].clip[0], by=('bar', 0), orient=ID, color='red')
    else:
        a.attach('93552', to=hands[0].clip[0], by=('bar', 0), orient=spin((1,0,0),180), color='red')
    return a, feet.hole[0]


def filled_bucket():
    a = Assembly('Bucket_of_red_paint')
    pail = put(a, '48245c01', color='light bluish gray')
    # Paint insert rests on the bucket's inner floor.
    foot = put(a, '6141', y=58.25, color='red')
    riser = a.attach('3062b', to=foot.stud[0], by=('tube',0), orient=ID, color='red')
    a.attach('14769', to=riser.open[0], by=('tube',0), orient=ID, color='red')
    return a, pail.bar[0]


def tree():
    a = Assembly('Rose_tree')
    foot = put(a, '4032a', y=-8, color='reddish brown')
    last = foot
    # Round, knotted trunk supporting three staggered boughs.
    for i in range(10):
        last = a.attach('3941', to=last.stud[0], by=('hole', 0), orient=ID, color='reddish brown' if i%3 else 'dark brown')
    # First branch deck above the bare lower trunk.
    low = a.attach('4282', to=last.stud[0], by=('hole', 14), orient=ID, color='reddish brown')
    # Central trunk through the canopy, with a bough resting over the ladder.
    last = a.attach('3941', to=low.stud.near((-10, 0, -10)), by=('hole', 0), orient=ID, color='reddish brown')
    for i in range(4):
        target=rest.stud.near((-10,-336,-10)) if i==2 else last.stud[0]
        last = a.attach('3941', to=target, by=('hole', 0), orient=ID, color='reddish brown')
        if i==1:
            rest=a.attach('60479',to=last.stud[0],by=('hole',10),orient=ID,color='reddish brown')
            for x, angle in [(-190,-20),(-70,-10)]:
                holder=a.attach('87087',to=rest.stud.near((x,-336,-10)),by=('hole',0),orient=spin(UP,180),color='dark green')
                a.attach('2423',to=holder.open[0],by=('tube',1),orient=spin((1,0,0),-90) @ spin(UP,180+angle),color='green')
    high = a.attach('4282', to=last.stud[0], by=('hole', 14), orient=ID, color='reddish brown')
    specs = [(low, [-60,40,140], ['half','white','red']),
             (high, [-120,0,120], ['white','red','white'])]
    for branch, xs, colors in specs:
        for x, kind in zip(xs, colors):
            # The branch spans horizontally; a jumper centers each blossom.
            point = branch.stud.near((x-10, branch.pose.t[1], -10))
            jump = a.attach('3794b', to=point, by=('hole', 0), orient=ID, color='reddish brown')
            holder = a.attach('87087', to=jump.open[0], by=('hole', 0), orient=ID, color='dark green')
            leaf = a.attach('2417', to=holder.open[0], by=('tube', 3), orient=FRONT, color='dark green')
            flower, socket = rose(kind)
            peg=a.attach('3062b',to=leaf.open[7],by=('tube',0),orient=FRONT,color='dark green')
            a.attach(flower, to=peg.open[0], by=socket, orient=FRONT)
        # Airy leaf sprays behind the upright flowers.
        for x in (-130,-70,70,130):
            target = branch.stud.near((x, branch.pose.t[1], 10))
            leaf = a.attach('2423', to=target, by=('tube', 1), orient=spin(UP,180), color='green')
            for j in (0,2,5):
                a.attach('24866', to=leaf.open[j], by=('tube',0), orient=ID, color='white' if x<0 else 'red')
    return a, foot.hole[0]


def build():
    a = Assembly('Painting_the_Roses_Red')
    # A sturdy 32 x 24 stud display plinth: offset plate layers and tie beams.
    for x in (-160,160):
        for z in (-160,0,160):
            put(a,'92438',x,8,z,'dark green')
    for x in (-240,-80,80,240):
        for z in (-160,0,160):
            put(a,'41539',x,0,z,'dark green')
    for z in (-150,10,170):
        put(a,'3004',0,16,z,'black')
    for x in (-240,-80,80,240):
        for z in (-80,80):
            put(a,'3007',x,16,z,'black',TURN)
    for x in (-240,-80,80,240):
        for z in (-230,230):
            put(a,'3008',x,16,z,'black')
    for x in (-310,310):
        for z in (-140,20):
            put(a,'3008',x,16,z,'black',TURN)
        put(a,'3009',x,16,160,'black',TURN)
    # Smooth ornamental border, with a sand-gold inner line.
    for x in range(-310,311,20):
        for z in (-230,230):
            put(a,'3070b',x,-8,z,'black')
    for x in (-310,310):
        for z in range(-210,211,20):
            put(a,'3070b',x,-8,z,'black')
    for x in range(-280,281,40):
        for z in (-210,210):
            put(a,'3069b',x,-8,z,'tan')
    # Pale stone path, curving into the garden and toward the ladder.
    for x in range(-280,281,40):
        for z in range(-180,181,40):
            onpath = z<=-60 or (-160<=x<=0 and z<=100)
            clear = any(abs(x-fx)<60 and abs(z-fz)<40 for fx,fz in [(-200,-120),(180,-120)])
            clear = clear or (abs(x-100)<=40 and abs(z+140)<=40) or (x==160 and z==-180) or (x==-80 and z==-20)
            if onpath and not clear:
                c = ['light bluish gray','light bluish gray','dark bluish gray','light gray'][(x//40+z//40)%4]
                put(a,'3068b',x,-8,z,c)
    # Ground-level bucket bearer and startled spiller.
    bucket, socket = gardener(5,'bucket')
    put(a,bucket,-200,0,-120)
    spiller, socket = gardener(7,'spill')
    put(a,spiller,180,0,-120)
    # Ladder secured to the base through a discrete dark foot bracket.
    baseholder = put(a,'3005',-90,-24,-10,'dark brown')
    b = a.attach('3005',to=baseholder.stud[0],by=('hole',0),orient=ID,color='dark brown')
    brace=a.attach('3623',to=b.stud[0],by=('hole',0),orient=TURN,color='dark brown')
    clip=a.attach('60897',to=brace.stud[2],by=('hole',0),orient=spin(UP,180),color='dark brown')
    ladder=a.attach('11299',to=clip.clip[0],by=('bar',0),orient=FRONT@TURN,slide=108,color='tan')
    shelf=a.attach('60897',to=ladder.bar[0],by=('clip',0),orient=spin(UP,180),slide=64,color='tan')
    painter, socket = gardener(2,'ladder')
    # Right rear shoe connector seats on the shelf's stud.
    shoe=painter.children[0]
    a.attach(painter,to=shelf.stud[0],by=shoe.hole[7],orient=ID)
    plant, socket=tree()
    put(a,plant,80,0,100)
    # Low formal hedges frame the back of the garden, without obscuring the story.
    for x in range(-260,261,40):
        for z in (170,190):
            # leave room for the roots and trunk
            if 20<=x<=140 and z==170:
                continue
            hedge=put(a,'3004',x,-24,z,'green')
            for s in hedge.stud:
                a.attach('6141',to=s,by=('tube',0),orient=ID,color='green')
    for x in (-270,270):
        for z in (0,40,80,120):
            h=put(a,'3004',x,-24,z,'green',TURN)
            for s in h.stud:
                a.attach('6141',to=s,by=('tube',0),orient=ID,color='green')
    # Tipped pail and paint spill; red tiles replace stones on the same level.
    # A studded stone supports the pail, so its connection is fully authored.
    # Build the spill over a six-stud square of pale stone, clear below.
    paintcells={(70,-170),(90,-170),(110,-170),(70,-150),(90,-150),(110,-150),(130,-150),(90,-130),(110,-130),(130,-130),(110,-110),(150,-170),(170,-170),(130,-190)}
    paving={(x,z) for x in (70,90,110,130) for z in (-190,-170,-150,-130,-110,-90)}
    paving.update((x,z) for x in (150,170) for z in (-190,-170))
    for x,z in sorted(paving):
        if (x,z) in paintcells:
            stone=put(a,'3024',x,-8,z,'light bluish gray')
            stem='3070b' if (x,z) in {(90,-150),(110,-150),(110,-130)} else '98138'
            a.attach(stem,to=stone.stud[0],by=('hole',0) if stem=='3070b' else ('tube',0),orient=ID,color='red')
        elif (x,z)==(70,-130):
            stone=put(a,'3024',x,-8,z,'light bluish gray')
            riser=a.attach('3024',to=stone.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
            support=a.attach('87087',to=riser.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
            a.attach('95343',to=support.open[0],by=('hole',0),orient=FRONT,color='light bluish gray')
        else:
            put(a,'3070b',x,-8,z,'light bluish gray')
    # Garden flowers and roots occupy the remaining studded lawn.
    for x,z in [(-230,110),(-190,130),(-230,50),(-150,150),(210,130),(230,70),(170,30),(10,130)]:
        stem=put(a,'3062b',x,-24,z,'green')
        leaf=a.attach('24866',to=stem.open[0],by=('tube',0),orient=ID,color='white' if x<0 else 'red')
    return a


if __name__ == '__main__':
    model = build()
    check(model)
    assert 400 <= len(parts(model)) <= 4000
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=25, width=1600, height=1200)

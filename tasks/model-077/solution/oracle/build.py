"""Serenity in turquoise: a brick-built squid portrait bust."""
from brickagent import Assembly, ID, move, spin, connectors, check, view, parts

AQUA = 'light turquoise'
FRONT = spin((1, 0, 0), 90)
TURN = spin((0, 1, 0), 90)


def seated(model, stem, x, y, z, color=AQUA, orient=ID):
    """Use an actual stud connection for every supported grid placement."""
    desired = move(x, y, z) @ orient
    sources = connectors(stem, 'hole') + connectors(stem, 'tube')
    cache = getattr(model, '_seat_cache', {})
    scanned = getattr(model, '_seat_scanned', 0)
    def key(p, axis):
        return tuple(round(v, 6) for v in (*p, *axis))
    for child in model.children[scanned:]:
        if not isinstance(child.what, Assembly):
            for target in child.stud + child.open:
                cache[key(target.at,target.axis)] = target
    model._seat_cache = cache
    model._seat_scanned = len(model.children)
    for source in sources:
        target = cache.get(key(desired(source.at),desired.dir(source.axis)))
        if target is not None:
            return model.attach(stem, to=target, by=(source.type, source.index), orient=orient, color=color)
    return model.add(stem, pose=desired, color=color)


def make_head():
    head = Assembly('Sculpted squid head')
    foundation = head.add('3028', pose=move(0,40,0), color=AQUA)
    face_studs = {}
    side_studs = {-1: {}, 1: {}}
    rear_studs = {}
    for level in range(6):
        top = -40 * level
        # A two-row SNOT lattice, with all face studs on a 20 LDU pitch.
        for x in range(-100,101,40):
            b = seated(head,'22885',x,top,-50)
            for s in b.open:
                face_studs[tuple(round(v,6) for v in s.at)] = s
        # Interlocked solid core, five studs deep behind the face lattice.
        for z in (-20,20):
            seated(head,'2456',-40,top+16,z)
            seated(head,'3001',60,top+16,z)
            for side in (-1,1):
                b = seated(head,'22885',110*side,top,z,orient=spin((0,1,0),-90*side))
                for c in b.open:
                    side_studs[side][tuple(round(v,6) for v in c.at)] = c
        for x in range(-100,101,40):
            b = seated(head,'22885',x,top,50,orient=spin((0,1,0),180))
            for c in b.open:
                rear_studs[tuple(round(v,6) for v in c.at)] = c
        for dy in (8,0):
            seated(head,'3030',0,top+dy,0)

    def skin(stem,x,y,color=AQUA,orient=FRONT,by=('hole',0)):
        c = connectors(stem,by[0])[by[1]]
        offset = orient(c.at)
        target = face_studs[(round(x+offset[0],6),round(y+offset[1],6),-60.0)]
        return head.attach(stem,to=target,by=by,orient=orient,color=color)

    # Six broad chin segments curve into the bottom of an enormous squared jaw.
    for x in range(-100,101,40):
        skin('15068',x,20,orient=FRONT @ spin((0,1,0),180),by=('hole',2))
    # Wide planar jaw, with a projecting, pursed mouth at the center.
    for x in (-100,-60,60,100):
        skin('3068b',x,-20)
    # The lip seam is a real, eight-LDU plate edge between two soft turquoise forms.
    lip_mount = skin('3710',0,-10)
    for _ in range(3):
        lip_mount = head.attach('3710',to=lip_mount.stud[0],by=('hole',0),orient=FRONT,color=AQUA)
    mouths = []
    for c in lip_mount.stud:
        mouths.append(head.attach('4070',to=c,by=('hole',0),orient=ID,color=AQUA))
    for i in (0,2):
        head.attach('1748',to=mouths[i].open[0],by=('hole',0),orient=FRONT,color=AQUA)
    seam = head.attach('3710',to=mouths[0].stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    for i in (0,2):
        head.attach('15068',to=seam.stud[i],by=('hole',2),orient=ID,color=AQUA)
    # Cover the unobtrusive support above the lip module.
    skin('3069b',0,-30)

    # Sculpted cheeks turn away toward the temples.
    for x,turn in ((-80,90),(80,-90)):
        for dx, count in ((30,2),(10,1)):
            filler = skin('3023',x + dx*(1 if x<0 else -1),-60,orient=FRONT @ TURN)
            for _ in range(count-1):
                filler = head.attach('3023',to=filler.stud[0],by=('hole',0),orient=FRONT @ TURN,color=AQUA)
        skin('93606',x,-60,orient=FRONT @ spin((0,1,0),turn),by=('hole',4))
    for sgn in (-1,1):
        skin('3069b',sgn*40,-90)
        skin('63864',sgn*90,-90)
        skin('3069b',sgn*30,-60,orient=FRONT @ TURN)
    # Three-stud, half-closed eyes under the broad smooth forehead.
    for sgn in (-1,1):
        for x in (30,50,70):
            eye = skin('3024' if x==50 else '3070b',sgn*x,-110,color='white')
            if x == 50:
                head.attach('98138p2g',to=eye.stud[0],by=('tube',0),orient=FRONT @ spin((0,1,0),180),color='white')
    # Outer corners of the eye line and nasal bridge.
    for x in (-110,-90,90,110):
        skin('3070b',x,-110)
    # Forehead: long curved surfaces recede into a bald crown.
    for x in range(-100,101,40):
        skin('93606',x,-160,by=('hole',4))
    skin('3069b',0,-50)
    # Nose bridge and its long, softly curved projecting tip.
    nose = skin('3002',0,-90,orient=FRONT @ TURN)
    head.attach('24309',to=nose.stud[4],by=('hole',2),orient=FRONT,color=AQUA)
    # Broad smooth panels close the back of the portrait.
    back = spin((1,0,0),-90)
    for x in (-80,0,80):
        for y in (0,-80,-160):
            source = connectors('1751','hole')[0]
            off = back(source.at)
            target = rear_studs[(round(x+off[0],6),round(y+off[1],6),60.0)]
            head.attach('1751',to=target,by=('hole',0),orient=back,color=AQUA)
    # Clean side walls, with a softened bevel on the broad lower jaw.
    for side in (-1,1):
        orient = spin((0,1,0),-90*side) @ FRONT
        def side_skin(stem, cy, cz, rotation, by=('hole',0)):
            source = connectors(stem,by[0])[by[1]]
            off = rotation(source.at)
            target = side_studs[side][(120.0*side,round(cy+off[1],6),round(cz+off[2],6))]
            return head.attach(stem,to=target,by=by,orient=rotation,color=AQUA)
        for cz in (-20,20):
            for cy in (-80,-160):
                side_skin('87079',cy,cz,orient @ TURN)
            side_skin('3068b',-20,cz,orient)
            seated(head,'3023',128*side,30,cz,orient=orient)
            side_skin('15068',20,cz,orient @ spin((0,1,0),180),by=('hole',2))
    # A bald crown with a tiled center and curved, rounded outer edges.
    for y in (-208,-216):
        seated(head,'3036',0,y,0)
    for x in (-40,40):
        for z in (-40,0,40):
            seated(head,'87079',x,-224,z)
    for side in (-1,1):
        seated(head,'3666',90*side,-208,0,orient=TURN)
        for z in (-40,0,40):
            seated(head,'15068',100*side,-200,z,orient=spin((0,1,0),-90*side))
    return head, foundation.hole.near((-50,48,-30))


def build():
    scene = Assembly('SERENITY - Turquoise squid portrait')
    # Thin 16 x 16 display plinth. Crossed courses lock the four quadrants.
    for x in (-80,80):
        for z in (-80,80):
            seated(scene,'41539',x,0,z,color='black')
    for z in (-80,80):
        seated(scene,'92438',0,-8,z,color='black')
    for x in (-80,80):
        for z in (-80,80):
            seated(scene,'41539',x,-16,z,color='black')
    # An entirely flat tiled border, with a small brass portrait plaque.
    for z in (-140,100,140):
        for x in (-120,-40,40,120):
            seated(scene,'87079',x,-24,z,color='black')
    for x in (-120,120):
        seated(scene,'87079',x,-24,-100,color='black')
    for x in (-60,60):
        seated(scene,'3068b',x,-24,-100,color='black')
    seated(scene,'87079',0,-24,-100,color='pearl gold')
    for z in (-70,70):
        for x in (-80,80):
            seated(scene,'4162',x,-24,z,color='black')
    for x in (-150,150):
        seated(scene,'6636',x,-24,0,color='black',orient=TURN)
    seated(scene,'3028',-20,-24,0,color='reddish brown')
    seated(scene,'3795',120,-24,0,color='reddish brown',orient=TURN)
    # Brown shoulders; the outer slopes taper toward the neck.
    for y in (-48,-72):
        for z in (-40,0,40):
            for x in (-80,40):
                seated(scene,'2456',x,y,z,color='reddish brown')
            seated(scene,'3003',120,y,z,color='reddish brown')
    for z in (-40,0,40):
        seated(scene,'2456',-40,-96,z,color='reddish brown')
        seated(scene,'3001',60,-96,z,color='reddish brown')
        seated(scene,'3039',-110,-96,z,color='reddish brown',orient=spin((0,1,0),90))
        seated(scene,'3039',110,-96,z,color='reddish brown',orient=spin((0,1,0),-90))
    # The shirt has a dark folded collar, sloped tips and a center opening.
    for z in (-40,40):
        seated(scene,'3030',0,-104,z,color='dark brown')
    for x in (-80,80):
        seated(scene,'87079',x,-112,0,color='reddish brown',orient=TURN)
        for z in (-60,60):
            seated(scene,'3068b',x,-112,z,color='reddish brown')
    seated(scene,'69729',0,-112,60,color='reddish brown')
    seated(scene,'3068b',0,-112,-60,color='dark brown')
    for x in (-40,40):
        seated(scene,'3039',x,-128,-70,color='reddish brown')
        seated(scene,'3069b',x,-136,-70,color='dark brown')
    for x in (-110,110):
        seated(scene,'6636',x,-104,0,color='reddish brown',orient=TURN)
    # Thick neck: six studs wide, four deep, solidly bonded to the shoulders.
    neck = None
    for y in (-128,-152):
        if y == -152:
            for x in (-40,0,40):
                holder = seated(scene,'11211',x,y,-30)
                scene.attach('15068',to=holder.open[1],by=('hole',2),orient=FRONT @ spin((0,1,0),180),color=AQUA)
            seated(scene,'3009',0,y,-10)
            seated(scene,'2456',0,y,20)
        else:
            for z in (-20,20):
                neck = seated(scene,'2456',0,y,z)
    for z in (-20,20):
        seated(scene,'3795',0,-160,z)
    for z in (-20,20):
        cap = seated(scene,'3795',0,-168,z)
        if z == -20:
            neck = cap
    head, anchor = make_head()
    scene.attach(head,to=neck.stud.near((-50,-168,-30)),by=anchor,orient=ID)
    return scene


if __name__ == '__main__':
    model = build()
    print('Pieces:',len(parts(model)))
    from pathlib import Path
    destination = Path(__file__).resolve().parent
    assert len(parts(model)) <= 400
    check(model)
    model.write(destination / 'model.mpd')
    view(model,destination / 'preview.png',az=22,el=16)

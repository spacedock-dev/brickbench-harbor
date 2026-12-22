"""Spotted Cap Cottage: a woodland LEGO vignette built from the supplied stock."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    model = Assembly('Spotted Cap Cottage')
    tops = {}

    def key(p):
        return tuple(round(float(v), 7) for v in p)

    def remember(o):
        for typ in ('stud', 'open'):
            for c in o.connectors(typ):
                tops[key(c.at)] = c
        return o

    def place(stem, color, x, y, z, turn=0):
        """Seat a planned grid position through an available underside connector."""
        orient = spin(UP, turn) if turn else ID
        pose = move(x, y, z) @ orient
        for typ in ('hole', 'tube'):
            for i, c in enumerate(connectors(stem, typ)):
                target = tops.get(key(pose(c.at)))
                if target is not None:
                    return remember(model.attach(stem, color=color, to=target,
                                                 by=(typ, i), orient=orient))
        return remember(model.add(stem, color=color, pose=pose))

    place('91405', 'bright green', 0, 0, 0)

    # The stalk's cream walls, with a darker organic foundation course.
    door = place('60599', 'white', 0, -144, 0)
    leaf = model.attach('60623', color='yellow', to=door.hinge[0],
                        by=('hinge', 0), orient=ID)
    model.attach('6141', color='reddish brown', to=leaf.open[0], by=('tube', 0))
    for x in (-60, 60):
        place('3004', 'bright light yellow', x, -24, -10)
        win = place('30044', 'reddish brown', x, -88, -10)
        model.attach('30046', color='black', to=win.hinge[0],
                     by=('hinge', 0), orient=ID)
        place('3004', 'bright light yellow', x, -112, -10)
        place('3004', 'bright light yellow', x, -136, -10)
        place('3023b', 'tan', x, -144, -10)

    for x in (-70, 70):
        for y in (-24, -48):
            for z in (20, 60):
                place('3004', 'medium nougat', x, y, z, 90)
        for y in (-72, -96, -120, -144):
            place('3010', 'bright light yellow', x, y, 40, 90)
    for y in (-24, -48):
        for x in (-60,-20,20,60):
            place('3003', 'medium nougat', x, y, 100)
    for x in (-40,40):
        place('3001','tan',x,-72,100)
    for x,c in ((-60,'tan'),(-20,'bright light yellow'),
                (20,'bright light yellow'),(60,'tan')):
        place('3004',c,x,-96,90)
    for y in (-120, -144):
        place('3622', 'tan', -50, y, 90)
        place('3004', 'tan', 0, y, 90)
        place('3622', 'tan', 50, y, 90)

    # Tie the wall tops together beneath the removable-looking cap.
    for x in (-40, 40):
        place('3710', 'tan', x, -152, -10)
    for x in (-70, 70):
        place('3023b', 'tan', x, -152, 20, 90)
    for x in (-60, 60):
        place('3022', 'tan', x, -152, 80)
    place('3031', 'blue', 0, -152, 40)
    for x in (-20, 20):
        for z in (20, 60):
            place('3003', 'dark tan', x, -176, z)
    for x in (-40, 40):
        place('3660b', 'white', x, -176, -10)
        place('3660b', 'white', x, -176, 90, 180)
    place('3660b', 'tan', -70, -176, 40, -90)
    place('3660b', 'tan', 70, -176, 40, 90)

    # Broad oval brim, clipped at all four corners. Hidden cores connect the
    # concentric tiers; the exterior uses only red and creamy white.
    for x in (-60, -20, 20, 60):
        for z in (10, 70):
            place('3002', 'black', x, -200, z, 90)
    for x, z in ((40,-40), (-40,120)):
        place('3001', 'red', x, -200, z)
    # A large smooth white patch is integrated into the brim itself.
    place('6215', 'white', -60, -200, -40)
    place('3004', 'red', -10, -200, -40, 90)
    place('3001', 'red', 40, -200, 120)
    for x in (-100, 100):
        place('3001', 'red', x, -200, 20, 90)
        place('3003', 'red', x, -200, 80)

    # The second cap tier shrinks to a rounded ten-by-eight-stud outline.
    for x in (-30, 30):
        for z in (20, 60):
            place('3002', 'reddish brown', x, -224, z)
    place('3009', 'red', 0, -224, -30)
    place('3659', 'red', -20, -224, -10)
    place('3004', 'red', 40, -224, -10)
    place('3009', 'red', 0, -224, 110)
    place('3659', 'red', 20, -224, 90)
    place('3004', 'red', -40, -224, 90)
    for x,turn in ((-70,-90),(70,90)):
        for j,z in enumerate((10,30,50,70)):
            place('60481a', 'white' if j in (1,3) else 'red', x, -248, z, turn)
    # Red round studs cover the small exposed corners of the inner core.
    for x in (-70,70):
        place('6141','red',x,-208,-10)
        place('3005','dark red',x,-224,90)
    # Raised white speckles along the visible skirt of the cap.
    for x in (-110, 110):
        for z in (20, 60):
            place('3004', 'white', x, -224, z, 90)

    # Rounded crown, patterned with two larger white spots.
    place('6215', 'white', -40, -248, 20)
    place('3003', 'red', 20, -248, 20)
    place('3004', 'red', 50, -248, 20, 90)
    place('6215', 'white', 20, -248, 60)
    place('3003', 'red', -40, -248, 60)
    place('3004', 'red', -10, -248, 60, 90)
    for x in (10,30):
        place('6091','red',x,-264,10)
    # Small slopes roll the front edge down toward the broad brim.
    for x in (-60,-20,20,60):
        place('85984','red',x,-200,-50)
    for x in (-50,10,50):
        place('54200','red',x,-200,130,180)

    # A sinuous stepping-stone trail, with round stones at the bends.
    for x,z in ((0,-40),(-20,-80),(0,-120),(40,-140)):
        place('3068b', 'dark tan', x, -8, z)
    for x,z in ((-60,-40),(60,-100)):
        place('14769', 'dark bluish gray', x, -8, z)

    # Two companion mushrooms, different heights, standing beside the trail.
    for x,z,tall in ((-110,-110,True),(100,-80,False)):
        if tall:
            stem = place('3005', 'white', x, -24, z)
            stalk = remember(model.attach('30367c', color='white',
                             to=stem.stud[0], by=('tube', 0), orient=ID))
        else:
            stalk = place('30367c', 'white', x, -24, z)
        cap = remember(model.attach('30165', color='red', to=stalk.open[0],
                       by=('tube', 0), orient=ID))
        remember(model.attach('3069b', color='white', to=cap.open[0],
                             by=('hole', 0), orient=ID))

    # Woodland flowers and low foliage keep the base from looking empty.
    for x,z,c in ((-130,-30,'dark pink'),(110,-130,'bright light orange'),
                  (-110,110,'dark pink')):
        plant = place('4727', 'bright green', x, -24, z)
        model.attach('33291', color=c, to=plant.open[0], by=('tube',0), orient=ID)
    for x,z in ((-130,30),(130,70),(90,-150)):
        place('33291','bright green',x,-8,z)
    place('3040b','green',-130,-24,-130)
    place('3040b','green',130,-24,130,180)
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=25, el=25)

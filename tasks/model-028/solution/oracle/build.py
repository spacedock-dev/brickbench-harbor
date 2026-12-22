"""The Azure Lion: a compact blue-and-gold 0-4-0 steam engine on display rails."""

from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

GOLD = 'pearl gold'
BLUE = 'blue'
DARK = 'dark blue'
ZTURN = spin((0, 0, 1), 90)  # boiler studs face forwards, along +X
FRONT = spin(UP, -90)


def engineer():
    fig = Assembly('Green-clad engineer')
    hips = fig.add('3815b', color='dark green')
    right = fig.attach('3816c', to=hips.hinge[0], by=('hinge', 0), color='dark green')
    fig.attach('3817c', to=hips.hinge[1], by=('hinge', 0), color='dark green')
    torso = fig.attach('973p1j', to=hips.fixed[1], by=('fixed', 0), color='green')
    for stem, shoulder, angle in [('3818', 0, 235), ('3819', 1, 220)]:
        arm = fig.attach(stem, to=torso.hinge[shoulder], by=('hinge', 0), yaw=angle, color='green')
        fig.attach('3820', to=arm.hinge[1], by=('hinge', 0), color='yellow')
    head = fig.attach('3626bpa3', to=torso.pin[0], by=('socket', 0), yaw=-15, color='yellow')
    fig.attach('2514', to=head.open[0], by=('tube', 0), color='dark green')
    return fig, right.hole[2]


def locomotive():
    m = Assembly('The Azure Lion steam locomotive')
    deck = m.add('3028', color='black')
    floor = m.attach('3028', to=deck.stud[0], by=('hole', 0), orient=ID, color=GOLD)

    wheels = {}
    # Technic bearing blocks under a stiff two-layer deck.
    for x in [-60, 40]:
        bearings = []
        for z in [-30, 30]:
            bearing = m.attach('3700', to=deck.hole.near((x-10,8,z)), by=('open',0), orient=ID, color='black')
            bearings.append(bearing)
        axle = m.attach('60485', to=bearings[0].socket[0], by=('axle',0), orient=spin(UP,90), slide=-30, color='black')
        for z in [-70,70]:
            # The flange faces the centre of the track.
            orient = spin((0,0,1),180) if z < 0 else spin(UP,180) @ spin((0,0,1),180)
            wheel = m.attach('85489a', to=axle.axle[0], by=('cross',0), orient=orient, slide=-z, color='black')
            wheels[x,z] = wheel
            bush = m.attach('32123a', to=axle.axle[0], by=('cross',0), orient=ID, slide=-z-(15 if z>0 else -15), color=GOLD)

    # Crank pins and slender coupling rods link each pair of drivers.
    rod_orientation = spin((0,0,1),90) @ spin((1,0,0),90)
    for z in [-70,70]:
        pins = []
        for x in [-60,40]:
            pin_orientation = spin(UP,-90) if z < 0 else spin(UP,90)
            pins.append(m.attach('32002', to=wheels[x,z].socket[0], by=('pin',0), orient=pin_orientation, seat='center', color=GOLD))
        m.attach('32063', to=pins[0].pin[1], by=('socket',0), orient=rod_orientation, seat='center', color='light bluish gray')

    # Blue running boards, leaving room for the wheel flanges.
    for z in [-50,50]:
        board = m.attach('3460', to=floor.stud.near((-10,-8,z)), by=('hole',0), orient=ID, color=BLUE)
        for x in [0,40,80]:
            m.attach('3069b', to=board.stud.near((x-10,-16,z)), by=('hole',0), orient=ID, color=GOLD)

    # A centred SNOT mount makes the boiler a real horizontal cylinder.
    foot = m.attach('3004', to=floor.stud.near((-50,-8,-10)), by=('hole',0), orient=spin(UP,90), color='black')
    jumper = m.attach('3794b', to=foot.stud[0], by=('hole',0), orient=spin(UP,90), color='black')
    mount = m.attach('87087', to=jumper.open[0], by=('hole',0), orient=spin(UP,90), color=DARK)
    barrel = m.attach('6222', to=mount.open[0], by=('tube',4), orient=ZTURN, color=BLUE)
    first = barrel
    last_is_ring = False
    blue_sections = [first]
    for stem, col in [('60474',GOLD), ('6222',BLUE), ('6222',BLUE), ('60474',GOLD), ('6222',BLUE)]:
        barrel = m.attach(stem, to=(barrel.stud[0] if last_is_ring else barrel.open[0]), by=('hole',0), orient=ZTURN, color=col)
        last_is_ring = stem == '60474'
        if not last_is_ring:
            blue_sections.append(barrel)
    front_axle = m.attach('32062', to=barrel.cross[0], by=('axle',0), orient=ID, slide=10, color='black')
    smokebox = m.attach('3960', to=front_axle.axle[0], by=('cross',0), orient=ZTURN, slide=-16, color=DARK)
    # The heraldic shield gives the engine its oversized golden lion crest.
    crestclip = m.attach('2555', to=smokebox.stud[0], by=('hole',0), orient=ZTURN, color=GOLD)
    m.attach('2586ph1', to=crestclip.clip[0], by=('bar',0), orient=spin(UP,90), color=GOLD)

    # Boiler-top chimney, mounted through the radial Technic hole.
    spindle = m.attach('32062', to=barrel.socket[0], by=('axle',0), orient=ZTURN, slide=10, color='black')
    stack = m.attach('3062b', to=spindle.axle[0], by=('socket',0), orient=ID, slide=10, color='black')
    stack_is_round = True
    for stem,col in [('3062b','black'),('6141',GOLD),('3062b','black'),('4032a',GOLD)]:
        stack = m.attach(stem, to=(stack.open[0] if stack_is_round else stack.stud[0]), by=('tube',0), orient=ID, color=col)
        stack_is_round = stem == '3062b'
    m.attach('15535', to=stack.stud[0], by=('hole',0), orient=ID, color='black')

    # Smaller polished steam dome on the rear section of the barrel.
    dome_axle = m.attach('32062', to=blue_sections[1].socket[0], by=('axle',0), orient=ZTURN, slide=10, color='black')
    dome = m.attach('3941', to=dome_axle.axle[0], by=('cross',0), orient=ID, slide=14, color=GOLD)
    dome_jumper = m.attach('18674', to=dome.stud[0], by=('hole',0), orient=ID, color=GOLD)
    m.attach('4740', to=dome_jumper.open[0], by=('tube',0), orient=ID, color=GOLD)

    # Brass grab rails, held by clips on pins in the radial boiler holes.
    rail_frame = spin((0,0,1),90) @ spin((1,0,0),90)
    for side, socket_index in [(-1,1),(1,2)]:
        clips = []
        for section in [first,barrel]:
            pin_frame = spin(UP,-90) if side < 0 else spin(UP,90)
            pin = m.attach('4274', to=section.socket[socket_index], by=('pin',0), orient=pin_frame, seat='center', color='black')
            frame = rail_frame if side < 0 else spin(UP,180) @ rail_frame
            clips.append(m.attach('2555', to=pin.open[0], by=('hole',0), orient=frame, color=GOLD))
        m.attach('63965', to=clips[0].clip[0], by=('bar',0), orient=spin((0,0,1),-90), slide=44*side, color=GOLD)

    # Cab side sills and the four slim pillars of its open canopy.
    for z in [-50,50]:
        sill = m.attach('3010', to=floor.stud.near((-110,-8,z)), by=('hole',0), orient=ID, color=BLUE)
        rail = m.attach('3710', to=sill.stud[0], by=('hole',0), orient=ID, color=GOLD)
        for x in [-110,-50]:
            if x == -50:
                collar = m.attach('85861', to=rail.stud.near((x,-40,z)), by=('tube',0), orient=ID, color=GOLD)
                pillar = m.attach('30374', to=collar.clip[0], by=('bar',0), orient=ID, slide=36, color=DARK)
                column = m.attach('3062b', to=pillar.bar[0], by=('clip',0), orient=ID, slide=35.5, color=GOLD)
                column = m.attach('3024', to=column.open[0], by=('hole',0), orient=ID, color=GOLD)
            else:
                column = rail
                for _ in range(3):
                    column = m.attach('3005', to=column.stud.near((x,-40,z)), by=('hole',0), orient=ID, color=DARK)
                for _ in range(2):
                    column = m.attach('3024', to=column.stud[0], by=('hole',0), orient=ID, color=DARK)
                if z == -50:
                    roof_anchor = column
    roof = m.attach('3032', to=roof_anchor.stud[0], by=('hole',3), orient=spin(UP,90), color=GOLD)
    roof_blue = m.attach('3032', to=roof.stud[0], by=('hole',0), orient=spin(UP,90), color=DARK)
    # Smooth canopy with gold edging under it.
    for x in [-110,-90,-70,-50]:
        for z in [-40,0,40]:
            m.attach('3069b', to=roof_blue.stud.near((x,0,z-10)), by=('hole',0), orient=spin(UP,90), color=DARK)

    fig, sole = engineer()
    m.attach(fig, to=floor.stud.near((-90,-8,-10)), by=sole, orient=spin(UP,90))
    # A brass regulator and pressure gauge in front of the engineer.
    control = m.attach('3005', to=floor.stud.near((-50,-8,30)), by=('hole',0), orient=ID, color=DARK)
    gauge = m.attach('87087', to=control.stud[0], by=('hole',0), orient=FRONT, color=DARK)
    m.attach('98138pc1', to=gauge.open[0], by=('tube',0), color='white')
    leverbase = m.attach('4592', to=floor.stud.near((-70,-8,-10)), by=('tube',0), orient=ID, color='black')
    m.attach('4593', to=leverbase.hinge[0], by=('hinge',0), yaw=25, color=GOLD)

    # Low pointed cowcatcher in front of the wheels.
    nose = m.attach('3021', to=deck.hole.near((110,8,-10)), by=('stud',0), orient=ID, color='black')
    brace = m.attach('3660b', to=nose.hole.near((130,16,-10)), by=('stud',0), orient=spin(UP,90), color='black')
    pilot = m.attach('22391', to=brace.hole[0], by=('stud',0), orient=spin(UP,90), color='black')
    return m


def build():
    scene = Assembly('The Azure Lion — display railway')
    # Four foundation panels are locked together by transverse sleepers.
    bases = []
    for x in [-100,100]:
        for z in [-40,40]:
            bases.append(scene.add('3030', pose=move(x,0,z), color='dark bluish gray'))
    ties=[]
    for x in [-150,-110,-70,-30,10,50,90,130]:
        support = min(bases, key=lambda b: abs(b.pose.t[0]-x)+abs(b.pose.t[2]+40))
        ties.append(scene.attach('3460', to=support.stud.near((x,0,-70)), by=('hole',0), orient=spin(UP,90), color='reddish brown'))
    for z in [-70,70]:
        scene.attach('3228c', to=ties[0].stud.near((-150,-8,z)), by=('hole',0), orient=ID, color='light bluish gray')
    for x in [-180,180]:
        support=min(bases,key=lambda b: abs(b.pose.t[0]-x)+abs(b.pose.t[2]+40))
        end=scene.attach('3034',to=support.stud.near((x+10,0,-70)),by=('hole',0),orient=spin(UP,90),color='dark bluish gray')
        for z in [-60,-20,20,60]:
            scene.attach('3068b',to=end.stud.near((x-10,-8,z-10)),by=('hole',0),orient=ID,color='dark bluish gray')
    for x in [-130,-90,-50,-10,30,70,110,150]:
        support=min(bases,key=lambda b: abs(b.pose.t[0]-x)+abs(b.pose.t[2]+40))
        scene.attach('2431', to=support.stud.near((x,0,-30)), by=('hole',0), orient=spin(UP,90), color='dark bluish gray')
        for z in [-50,50]:
            side = min(bases,key=lambda b: abs(b.pose.t[0]-x)+abs(b.pose.t[2]-z))
            scene.attach('98138', to=side.stud.near((x,0,z)), by=('tube',0), orient=ID, color='light bluish gray')
    scene.add(locomotive(), pose=move(0,-82,0))
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=55, el=24, width=1600, height=1000)
    view(model, output / 'back.png', az=215, el=22)

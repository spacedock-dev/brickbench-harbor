"""Colorblock Express: a wooden nursery train translated into LEGO bricks."""
from pathlib import Path
from brickagent import Assembly, ID, UP, spin, connectors, check, view


def on(model, stem, supports, x, z, color, orient=ID):
    """Seat a part at an exact horizontal origin on one or more supports."""
    if not isinstance(supports, (tuple, list)):
        supports = [supports]
    sources = connectors(stem, 'hole')
    candidates = [c for p in supports for c in (*p.stud, *p.open)
                  if abs(c.axis[1]) == 1]
    for source in sources:
        offset = orient(source.at)
        tx, tz = x + offset[0], z + offset[2]
        matches = [c for c in candidates if abs(c.at[0]-tx)<.001 and abs(c.at[2]-tz)<.001]
        if matches:
            return model.attach(stem, to=matches[0], by=source, orient=orient, color=color)
    raise ValueError(('No exact stud beneath part', stem, x, z))


def build():
    m = Assembly('Colorblock Express')
    base = m.add('3026', color='red')  # A single, shared 24 x 6 nursery-toy plinth.
    # A second layer gives the long red chassis a substantial, clean edge.
    deck = [on(m, '3028', base, x, 0, 'red') for x in (-120, 120)]

    # Ten decorative, fixed disc wheels: these are deliberately nursery-toy shapes.
    for x in (-210, -110, -10, 110, 210):
        for side in (-1, 1):
            z = side * 50
            pad = m.attach('3024', to=base.hole.near((x, 8, z)),
                           by=('stud', 0), orient=ID, color='black')
            pad = m.attach('3024', to=pad.hole[0], by=('stud', 0), orient=ID, color='black')
            holder = m.attach('87087', to=pad.hole[0], by=('stud', 0),
                              orient=ID if side == -1 else spin(UP, 180), color='black')
            wheel = m.attach('3960', to=holder.open[0], by=('tube', 0),
                             orient=spin((1, 0, 0), -side * 90), color='black')
            m.attach('98138', to=wheel.stud[0], by=('tube', 0),
                     orient=spin((1, 0, 0), -side * 90), color='yellow')

    # Solid square cab sill, two bricks wide on either side.
    sill = [on(m, '3001', deck, 0, z, 'red') for z in (-20, 20)]
    wall_rotate = spin(UP, 90)
    front = on(m, '3010', sill, -30, 0, 'red', wall_rotate)
    back = on(m, '3010', sill, 30, 0, 'red', wall_rotate)
    windows = [on(m, '60592', sill, 0, z, 'yellow', ID if z < 0 else spin(UP,180))
               for z in (-30, 30)]
    back_top = on(m, '3010', back, 30, 0, 'red', wall_rotate)
    front_top = []
    for z in (-30, -10, 10, 30):
        front_top.append(on(m, '87087' if z == -10 else '3005', front, -30, z,
                            'red', spin(UP,-90) if z == -10 else ID))
    # Roof ties the front, rear and window frames into one rigid cab.
    lintels = [on(m, '3001', [*front_top, back_top, *windows], 0, z, 'red')
               for z in (-20, 20)]
    roof = on(m, '3032', lintels, 0, 0, 'green', wall_rotate)
    # A smooth 4 x 6 block roof, with generous side eaves.
    for x in (-20, 20):
        for z in (-40, 0, 40):
            on(m, '3068b', roof, x, z, 'green')

    # Six round bricks make the long horizontal blue boiler.
    boiler_rot = spin((0, 0, 1), -90)
    round_part = m.attach('87081', to=front_top[1].open[0], by=('hole',3),
                          orient=boiler_rot, color='blue')
    rounds = [round_part]
    for i in range(1, 6):
        target = round_part.stud[3] if round_part.stud else round_part.open[3]
        round_part = m.attach('6222' if i == 4 else '87081', to=target, by=('hole',3),
                              orient=boiler_rot, color='blue')
        rounds.append(round_part)
    # Broad yellow smokebox face and a small red button in the center.
    nose = m.attach('60474', to=round_part.stud[3], by=('hole',3),
                    orient=boiler_rot, color='yellow')
    center = m.attach('18674', to=nose.stud[3], by=('hole',0),
                      orient=boiler_rot, color='yellow')
    cap = m.attach('3960', to=center.open[0], by=('tube',0),
                   orient=boiler_rot, color='yellow')
    m.attach('98138', to=cap.stud[0], by=('tube',0),
             orient=boiler_rot, color='red')

    # Hidden vertical axle locks the chimney to a radial boiler bore.
    chimney_socket = rounds[4].socket[3]
    axle = m.attach('4519', to=chimney_socket, by=('axle',0),
                    orient=spin((0,0,1),90), slide=-20, color='black')
    chimney = m.attach('6143', to=axle.axle[0], by=('cross',0),
                       orient=ID, slide=5, color='yellow')
    chimney = m.attach('6143', to=chimney.stud[0], by=('hole',0), orient=ID, color='yellow')
    top = m.attach('4032a', to=chimney.stud[0], by=('hole',0), orient=ID, color='red')
    m.attach('4150', to=top.stud[0], by=('hole',0), orient=ID, color='red')

    # Yellow front bumper block with a smooth top.
    bumper = on(m, '3001', deck, -220, 0, 'yellow')
    on(m, '87079', bumper, -220, 0, 'yellow')
    # The exposed red deck is tiled to keep the broad geometric silhouette.
    for x in (-200, -120, -40, 40, 120, 200):
        for z in (-50, 50):
            on(m, '2431', deck, x, z, 'red')
    for z in (-20, 20):
        on(m, '87079', deck, -140, z, 'red')
        on(m, '26603', deck, -70, z, 'red')
        on(m, '26603', deck, 70, z, 'red')
    on(m, '2431', deck, 230, 0, 'red', wall_rotate)

    # A little open green wagon on the same red base.
    floor = on(m, '3032', deck, 160, 0, 'green')
    sides = [on(m, '3010', floor, 160, z, 'green') for z in (-30,30)]
    ends = [on(m, '3004', floor, x, 0, 'green', wall_rotate) for x in (110,210)]
    for x in (110, 210):
        for z in (-30, 30):
            corner = on(m, '3005', floor, x, z, 'green')
            on(m, '3070b', corner, x, z, 'yellow')
    for side in sides:
        on(m, '2431', side, 160, side.pose.t[2], 'yellow')
    for end in ends:
        on(m, '3069b', end, end.pose.t[0], 0, 'yellow', wall_rotate)
    # Two tall, easily readable cargo blocks: blue cube and red/yellow cylinder.
    cube = on(m, '3003', floor, 140, 0, 'blue')
    cube = on(m, '3003', cube, 140, 0, 'blue')
    on(m, '3068b', cube, 140, 0, 'blue')
    cargo = on(m, '6143', floor, 180, 0, 'red')
    cargo = on(m, '6143', cargo, 180, 0, 'red')
    on(m, '4150', cargo, 180, 0, 'yellow')
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=330, el=22)

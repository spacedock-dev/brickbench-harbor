"""A classic blue quad skate: curved toe, high cuff, raised heel, red brake."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view


def build():
    model = Assembly('Bluebird roller skate')

    def put(stem, color, x, y, z, orient=ID, root=False):
        """Seat a piece at the intended grid position using an actual connector."""
        pose = move(x, y, z) @ orient
        if root:
            return model.add(stem, color=color, pose=pose)
        # Bottom holes first; studs also allow hanging a truck under the chassis.
        source = sorted(connectors(stem), key=lambda c: {'hole':0, 'tube':1, 'open':2, 'stud':3}.get(c.type,9))
        for c in source:
            if c.type not in ('hole', 'tube', 'stud', 'open'):
                continue
            pt = pose(c.at)
            for old in reversed(model.children):
                for target in old.connectors():
                    if not compatible(c, target):
                        continue
                    if max(abs(a-b) for a,b in zip(pt,target.at)) > 1e-5:
                        continue
                    if max(abs(a-b) for a,b in zip(pose.dir(c.axis),target.axis)) > 1e-5:
                        continue
                    placed = model.attach(stem, color=color, to=target, by=c, orient=orient)
                    assert max(abs(a-b) for a,b in zip(placed.pose.t,pose.t)) < 1e-5
                    return placed
        raise ValueError(f'No seated connection for {stem} at {(x,y,z)}')

    # Two four-stud-wide trucks, four freely rotating yellow hubs and black tyres.
    front = put('2926', 'black', 0, 0, -30, root=True)
    put('3034', 'light bluish gray', -20, -8, 0, spin(UP,90))
    put('3034', 'light bluish gray', 20, -8, 0, spin(UP,90))
    rear = put('2926', 'black', 0, 0, 50)
    for truck in (front, rear):
        for end in range(2):
            rim = model.attach('6014b', to=truck.hinge[end], by=('hinge',0), color='yellow')
            model.attach('87697', to=rim.fixed[0], by=('fixed',0), color='black')

    # Forefoot sits close to the chassis; the rear foot is lifted by a black heel.
    put('3031', 'blue', 0, -16, -40)
    for x in (-20,20):
        put('3002', 'black', x, -32, 50, spin(UP,90))
    put('3031', 'blue', 0, -40, 40)
    for z in (-60,-20):
        put('3001', 'blue', 0, -40, z)
    for z in (20,60):
        put('3001', 'blue', 0, -64, z)

    # Four curved panels make a rounded azure toe. The blue instep rises to the shaft.
    for x in (-30,-10,10,30):
        put('50950', 'medium azure', x, -64, -50)
    for x in (-20,20):
        put('3004', 'dark azure', x, -64, -10)
    for x in (-20,20):
        put('3039', 'blue', x, -88, 10)
    put('3010', 'medium azure', 0, -88, 70)
    for x in (-30,30):
        put('3004', 'dark blue', x, -88, 40, spin(UP,90))

    # A hollow boot shaft with a blue tongue, navy sidewalls, and azure back seam.
    tongues=[]
    for y in (-112,-136):
        tongues.append(put('30414', 'blue', 0, y, 10))
        put('3010', 'medium azure', 0, y, 70)
        for x in (-30,30):
            put('3004', 'dark blue', x, y, 40, spin(UP,90))
    for x in (-20,20):
        put('3004', 'dark azure', x, -160, 10)
    put('3010', 'medium azure', 0, -160, 70)
    for x in (-30,30):
        put('3004', 'dark blue', x, -160, 40, spin(UP,90))

    # White lace bars span the two central studs on the tongue.
    for tongue in tongues:
        model.attach('3069b', to=tongue.open[1], by=('hole',0),
                     orient=spin((1,0,0),90), color='white')
    # A dark rolled cuff, with slender silver front and back edges.
    for z in (10,70):
        put('3710', 'blue', 0, -168, z)
        put('2431', 'light bluish gray', 0, -176, z)
    for x in (-30,30):
        put('3023b', 'dark azure', x, -168, 40, spin(UP,90))
        put('85984', 'black', x, -168, 40, spin(UP,90))

    # Red brake, connected ahead of the wheels by two concealed side-stud bricks.
    mounts = [put('47905', 'red', x, 0, -70) for x in (-10,10)]
    stop = model.attach('30165', to=mounts[0].open[0], by=('hole',0),
                 orient=spin((1,0,0),90), color='red')
    model.attach('85984', to=stop.open[0], by=('hole',0),
                 orient=spin((1,0,0),90), color='red')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png', az=30, el=25)

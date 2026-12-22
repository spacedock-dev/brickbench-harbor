"""Harbour Hauler: a tire-fendered tug pushing a three-crate lighter."""
from pathlib import Path
from brickagent import Assembly, UP, move, spin, connectors, compatible, check, view


def seated(a, stem, color, x, y, z, turn=0):
    """Seat a grid-designed part on an existing stud, recording the exact join."""
    orient = spin(UP, turn)
    desired = move(x, y, z) @ orient
    for kind in ('hole', 'tube', 'post'):
        for hole in connectors(stem, kind):
            p = desired(hole.at)
            axis = desired.dir(hole.axis)
            for child in reversed(a.children):
                for studkind in ('stud', 'open'):
                    for stud in getattr(child, studkind):
                        if sum((u-v)**2 for u,v in zip(p, stud.at)) < 1e-10 and sum((u-v)**2 for u,v in zip(axis, stud.axis)) < 1e-10:
                            if compatible(hole, stud):
                                return a.attach(stem, to=stud, by=(kind, hole.index), orient=orient, color=color)
    raise ValueError(f'No seat for {stem} at {(x,y,z)} / {turn}')


def tugboat():
    tug = Assembly('Atlas_tugboat')
    # Thin keel, black waterline, and a red stripe. The prow has a round rubber bumper.
    for x in (-60, 60):
        tug.add('3031', pose=move(x, 0, 0), color='blue')
    for x in (-90, -30, 30):
        for z in (-20, 20):
            seated(tug, '3002', 'black', x, -24, z)
    seated(tug, '87081', 'black', 100, -24, 0)
    for x in (-80, 0):
        for z in (-20, 20):
            seated(tug, '3001', 'red', x, -48, z)
    for x in (50, 70):
        for z in (-20, 20):
            seated(tug, '3004', 'red', x, -48, z, 90)
    for z in (-10, 10):
        seated(tug, '6091', 'red', 90, -56, z, 90)

    # Two transverse wheel-pin plates suspend four real rubber tire fenders.
    for x in (-90, 10):
        axleplate = seated(tug, '2926', 'black', x, -56, 0, 90)
        for i in (0, 1):
            rim = tug.attach('6014b', to=axleplate.hinge[i], by=('hinge', 0), color='yellow')
            tug.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='black')
    for z in (-20, 20):
        seated(tug, '3034', 'light bluish gray', -40, -64, z)
    for x in (-100, -60):
        for z in (-30, 30):
            seated(tug, '3004', 'dark blue', x, -88, z)

    for z in (-30, 30):
        seated(tug, '2431', 'light bluish gray', -80, -96, z)

    # Broad glazed wheelhouse with a wraparound white front and rear window.
    seated(tug, '60598', 'white', 20, -136, 0, 90)
    for z in (-30, 30):
        seated(tug, '87544', 'trans clear', -20, -136, z)
    seated(tug, '3004', 'white', -30, -88, 0, 90)
    seated(tug, '60592', 'white', -30, -136, 0, 90)
    seated(tug, '3032', 'yellow', 0, -144, 0)
    for z in (-20, 20):
        seated(tug, '87079', 'light bluish gray', 0, -152, z)
    for z in (-10, 10):
        seated(tug, '6141', 'trans orange', 50, -152, z)

    # Tall working funnel, dark purple with a red identification band and black cap.
    for y in (-88, -112):
        seated(tug, '3941', 'dark purple', -80, y, 0)
    seated(tug, '3003', 'dark red', -80, -136, 0)
    for y in (-160, -184):
        seated(tug, '3941', 'dark purple', -80, y, 0)
    for z in (-10, 10):
        seated(tug, '30136', 'black', -80, -208, z)

    # Stern mooring cleat and forward push-deck bollards.
    seated(tug, '30136', 'black', -110, -88, 0, 90)
    for z in (-10, 10):
        seated(tug, '6141', 'dark bluish gray', -110, -96, z)
    seated(tug, '3957b', 'light bluish gray', -110, -104, 10)
    for z in (-30, 30):
        seated(tug, '3062b', 'reddish brown', 70, -72, z)
    return tug


def cargo_barge():
    barge = Assembly('Three_crate_lighter')
    barge.add('3028', color='bright green')
    # Low navy coaming surrounds a wood-colored, recessed cargo deck.
    for x in (-100, -60, -20, 20, 60, 100):
        for z in (-50, 50):
            seated(barge, '3004', 'dark blue', x, -24, z)
    for x in (-110, 110):
        seated(barge, '3010', 'light bluish gray', x, -24, 0, 90)
    for z in (-20, 20):
        seated(barge, '3795', 'reddish brown', 0, -8, z)
    for x in (-80, 80):
        seated(barge, '3020', 'tan', x, -8, 0, 90)

    # Two long crates flank a compact pink crate. White slatted bands and
    # tan lids make them read as freight packages rather than loose bricks.
    for x, color in ((-70, 'blue'), (70, 'orange')):
        # Each crate has a three-stud pallet, a colored body, and a white band.
        seated(barge, '3022', 'tan', x - 10, -16, 0)
        seated(barge, '3023b', 'tan', x + 20, -16, 0, 90)
        if color == 'blue':
            seated(barge, '3002', 'blue', x, -40, 0)
        else:
            seated(barge, '3003', 'orange', x - 10, -40, 0)
            seated(barge, '3004', 'orange', x + 20, -40, 0, 90)
        seated(barge, '3003', color, x - 10, -64, 0)
        seated(barge, '2877', 'white', x + 20, -64, 0, 90)
        seated(barge, '3068b', 'dark tan', x - 10, -72, 0)
        seated(barge, '3069b', 'white', x + 20, -72, 0, 90)

    for z in (-10, 10):
        seated(barge, '3023b', 'tan', 0, -16, z)
    seated(barge, '3003', 'bright pink', 0, -40, 0)
    seated(barge, '3004', 'bright pink', 0, -64, -10)
    seated(barge, '2877', 'white', 0, -64, 10)
    seated(barge, '3068b', 'dark tan', 0, -72, 0)
    return barge


def build():
    scene = Assembly('Harbour_Hauler')
    scene.add(tugboat())
    # The tug's rubber bow at x=140 presses directly against the barge's stern at x=140.
    scene.add(cargo_barge(), pose=move(260, 0, 0))
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    out = Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model, out / 'preview.png', az=35, el=24, width=1800, height=1000)

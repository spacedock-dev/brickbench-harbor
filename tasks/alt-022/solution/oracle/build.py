"""A tipped timber coal wagon and its spilled load, built from the supplied stock."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, measure, connectors, check, view

GRAY = 'light bluish gray'
DARK = 'dark bluish gray'
BROWN = 'reddish brown'
BLACK = 'black'


def seat(unit, stem, support, x, y, z, color, orient=ID, hole=0):
    """Attach at an explicitly planned stud-grid position."""
    pose = move(x, y, z) @ orient
    c = connectors(stem, 'hole')[hole]
    target = support.stud.near(pose(c.at))
    part = unit.attach(stem, to=target, by=('hole', hole), orient=orient, color=color)
    assert max(abs(a-b) for a,b in zip(part.pose.t, pose.t)) < 1e-7, (stem, part.pose.t, pose.t)
    return part


def wagon():
    unit = Assembly('Timber coal wagon')
    # A projecting steel deck locks together the three strips of the tub floor.
    deck = unit.add('3029', pose=move(0, 8, 0), color=DARK)
    left = seat(unit, '3034', deck, 0, 0, -40, GRAY, hole=1)
    right = seat(unit, '3034', deck, 0, 0, 40, GRAY)
    middle = seat(unit, '3795', deck, -20, 0, 0, BROWN)
    end = seat(unit, '3022', deck, 60, 0, 0, 'tan')

    # One attached remnant of the load remains against the inside of the tub.
    seat(unit, '3002', middle, -10, -24, 0, BLACK)

    # Tall iron corners, solid end boards, and recessed brown side boards.
    ends = []
    for x in (-70, 70):
        support = middle if x < 0 else end
        low = seat(unit, '3010', support, x, -24, 0, BROWN, spin(UP, 90), hole=1)
        high = seat(unit, '3010', low, x, -48, 0, BROWN, spin(UP, 90))
        ends.append(high)
    for z, strip in ((-50, left), (50, right)):
        for x in (-60, 60):
            seat(unit, '3245c', strip, x, -48, z, GRAY)
        timber = []
        for x in (-20,20):
            low = seat(unit, '30136', strip, x, -24, z, 'dark orange')
            timber.append(seat(unit, '30136', low, x, -48, z, 'dark orange'))
        seat(unit, '2431', timber[0], 0, -56, z, GRAY)
    # Wider iron caps reinforce the two short ends.
    for x, post in ((-70, ends[0]), (70, ends[1])):
        seat(unit, '87079', post, x + (10 if x < 0 else -10), -56, 0, GRAY, spin(UP, 90), hole=1 if x<0 else 0)

    # Two longitudinal girders, with complete transverse wheel sets below.
    girders = []
    for x in (-60, 60):
        # Reverse attachment: the girder's top studs enter the deck's underside.
        target = deck.hole.near((x-50, 16, -10))
        girder = unit.attach('2456', to=target, by=('stud', 0), orient=ID, color=BLACK)
        girders.append(girder)
    for x, girder in ((-50, girders[0]), (50, girders[1])):
        # The mounting plate is beneath the girders, its pins aimed across the track.
        orient = spin(UP, 90)
        source = connectors('2926', 'open')[1]
        p = (move(x, 40, 0) @ orient)(source.at)
        mount = unit.attach('2926', to=girder.hole.near(p), by=('open', 1), orient=orient, color=BLACK)
        for index in (0, 1):
            rim = unit.attach('6014b', to=mount.hinge[index], by=('hinge', 0), color='yellow')
            unit.attach('87697', to=rim.fixed[0], by=('fixed', 0), color=BLACK)

    # Round steel buffers on paired SNOT blocks make the railway chassis readable.
    for x in (-110, 110):
        holders = [seat(unit, '47905', deck, x, -16, z, BLACK, spin(UP,90)) for z in (-10,10)]
        face = holders[0].open[1 if x < 0 else 0]
        unit.attach('14769', to=face, by=('hole',2 if x < 0 else 0),
                    orient=spin((0,0,1), -90 if x < 0 else 90), color=DARK)
    return unit


def coal_heap():
    heap = Assembly('Spilled coal heap')
    # Interlocked courses give the large heap a broken, slumping outline.
    bases = []
    for x,z in ((-50,-20),(10,-20),(-50,20),(10,20),(70,0)):
        bases.append(heap.add('3002', pose=move(x,-24,z), color=BLACK))
    left = seat(heap, '3002', bases[0], -70,-48,0,BLACK,hole=2)
    right = seat(heap, '3002', bases[4], 70,-48,0,BLACK)
    # A round block buried among angular chunks breaks up the square courses.
    core = seat(heap, '87081', bases[0], 0,-48,0,BLACK)
    for x,z,angle in ((-10,-30,0),(10,-30,0),(-10,30,180),(10,30,180)):
        seat(heap,'3040b',core,x,-72,z,BLACK,spin(UP,angle),hole=1)
    for z in (-10,10):
        seat(heap,'3004',core,0,-72,z,BLACK)
    for x,z,base in ((-60,-10,left),(60,10,right)):
        seat(heap,'3004',base,x,-72,z,BLACK)
    return heap


def ground_piece(scene, stem, x, z, angle=0):
    small = Assembly('Coal fragment')
    small.add(stem, color=BLACK)
    rotation = spin(UP, angle)
    posed = Assembly('Grounded fragment')
    posed.add(small, pose=rotation)
    bottom = measure(posed)[1][1]
    scene.add(small, pose=move(x,-bottom,z) @ rotation)


def build():
    scene = Assembly('Derailed coal wagon')
    car = wagon()
    # The tub is rolled over, exposing its wheels and the entire steel frame.
    rotation = spin((1,0,0), -97.1250163489018)
    posed = Assembly('Tipped wagon bounds')
    posed.add(car, pose=rotation)
    floor = measure(posed)[1][1]
    scene.add(car, pose=move(0,-floor,0) @ rotation)
    scene.add(coal_heap(), pose=move(-12,0,132) @ spin(UP, -12))
    # A trail from the mouth spreads into a few isolated fragments.
    for stem,x,z,angle in (
        ('30136',-72,76,12),('30136',104,58,-22),
        ('30136',-128,151,29),('30136',80,179,-38),
        ('85984',-30,209,17),('85984',114,91,53),
    ):
        ground_piece(scene,stem,x,z,angle)
    presentation = Assembly('Coal wagon spill')
    presentation.add(scene, pose=spin(UP, -90))
    return presentation


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', el=35)
    view(model, output / 'undercarriage.png', az=300, el=30)

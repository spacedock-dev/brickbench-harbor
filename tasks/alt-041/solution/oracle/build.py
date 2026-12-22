"""Carnival Surprise — a brick-built jack-in-the-box."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view
import numpy as np
from pathlib import Path


def seat(model, stem, color, xyz, orient=ID):
    """Seat a planned grid placement by an exact stud/underside connection."""
    pose = move(*xyz) @ orient
    for source in connectors(stem, 'hole'):
        if source.sub != 'hole':
            continue
        point = np.array(pose(source.at))
        for old in reversed(model.children):
            if not isinstance(old.what, str):
                continue
            for target in (*old.stud, *old.open):
                if np.linalg.norm(point - target.at) < 1e-7:
                    return model.attach(stem, to=target, by=('hole', source.index), orient=orient, color=color)
    raise ValueError(f'No stud seat for {stem} at {xyz}')


def build():
    m = Assembly('Carnival Surprise')
    # The three floor plates are tied together by walls spanning their seams.
    m.add('3032', pose=move(-40, 0, 0) @ spin(UP, 90), color='yellow')
    m.add('3031', pose=move(40, 0, -20), color='blue')
    m.add('3020', pose=move(40, 0, 40), color='tan')
    front_badge = None
    crank_mount = None
    for level in range(4):
        y = -24 * (level + 1)
        for z in (-50, 50):
            for x in (-60, 60):
                seat(m, '3004', 'dark blue', (x, y, z))
            if level == 1 and z == -50:
                front_badge = seat(m, '30414', 'tan', (0, y, z))
            else:
                seat(m, '3010', 'bright light yellow', (0, y, z))
        for x in (-70, 70):
            orientation = spin(UP, 90 if x > 0 else -90)
            if level == 2 and x > 0:
                crank_mount = seat(m, '30414', 'blue', (x, y, 0), orientation)
            elif level < 2:
                seat(m, '3010', 'orange', (x, y, 0), orientation)
            else:
                for z in (-20, 20):
                    seat(m, '3004', 'orange', (x, y, z), orientation)
    for z in (-50, 50):
        seat(m, '3460', 'medium azure', (0, -104, z))
    for x in (-70, 70):
        seat(m, '3710', 'blue', (x, -104, 0), spin(UP, 90))

    # Two flower medallions make the box read as a vintage carnival toy.
    for i in (0, 3):
        rosette = m.attach('98262', to=front_badge.open[i], by=('tube', 0), color='yellow')
        m.attach('6141', to=rosette.stud[0], by=('tube', 0), color='red')

    # Sideways turntable gives a real rotating crank with an offset wooden grip.
    hub = m.attach('3680', to=crank_mount.open[1], by=('hole', 0),
                   orient=spin((0, 0, 1), 90), color='blue')
    rotor = m.attach('3679', to=hub.hinge[0], by=('hinge', 0), color='light bluish gray')
    lever = m.attach('3710', to=rotor.stud[0], by=('hole', 3),
                     orient=spin((1, 0, 0), -35) @ spin((0, 0, 1), 90), color='blue')
    grip = m.attach('3062b', to=lever.stud[0], by=('tube', 0), color='dark orange')
    m.attach('33291', to=grip.open[0], by=('tube', 0), color='bright light orange')

    # Round support column sits inside the cavity below the clown.
    for y in (-24, -48, -72, -96):
        seat(m, '3941', 'dark purple', (0, y, 0))
    seat(m, '3003', 'dark purple', (0, -120, 0))
    for x in (-20, 20):
        seat(m, '3003', 'bright pink', (x, -144, 0))
    tie_mounts = [seat(m, '4070', 'green', (x, -168, -10)) for x in (-10, 10)]
    seat(m, '3004', 'medium azure', (0, -168, 10))
    # Red bow tie: two diagonal halves on the narrow chest.
    for mount, turn in zip(tie_mounts, (90, 270)):
        m.attach('54200', to=mount.open[0], by=('hole', 0), yaw=turn, color='red')

    # Sleeves widen outward as they rise; round white pieces form mitten gloves.
    for side in (-1, 1):
        rotation = spin(UP, 90 if side > 0 else -90)
        seat(m, '3660b', 'medium azure', (30 * side, -168, 0), rotation)
        seat(m, '3003', 'medium azure', (60 * side, -192, 0))
        seat(m, '3660b', 'medium azure', (70 * side, -216, 0), rotation)
        seat(m, '30367c', 'white', (80 * side, -240, 0))

    # Three-stud face: broad cheeks, toothy grin, eyes and a projecting round nose.
    mouth = None
    for y in (-192, -216):
        for x in (-20, 20):
            seat(m, '3005', 'white', (x + 10, y, -10))
        center = seat(m, '47905', 'red', (10, y, -10))
        if y == -192:
            mouth = center
        else:
            m.attach('6141', to=center.open[0], by=('tube', 0), color='red')
    m.attach('3069b', to=mouth.open[0], by=('hole', 1), color='white')
    for x in (-20, 20):
        eye = seat(m, '47905', 'black', (x + 10, -240, -10))
        m.attach('98138p07', to=eye.open[0], by=('tube', 0), color='white')
        m.attach('2877', to=eye.open[1], by=('hole', 0),
                 orient=spin((0, 0, 1), 90) @ spin((1, 0, 0), -90), color='white')
    seat(m, '3004', 'white', (10, -240, 0), spin(UP, 90))
    seat(m, '6215', 'white', (0, -264, 0))
    brim = seat(m, '3680', 'blue', (0, -272, 0))
    band = m.attach('3679', to=brim.hinge[0], by=('hinge', 0), color='light bluish gray')
    hat = m.attach('3942c', to=band.stud[0], by=('hole', 0), orient=ID, color='blue')
    m.attach('33291', to=hat.open[0], by=('tube', 0), color='bright light orange')

    # Lid subassembly. Its two plates on the underside share the same hinge axis.
    lid = Assembly('Tipped-back lid')
    for x in (-20, 20):
        lid.add('92582', pose=move(x, 0, 0) @ spin(UP, -90), color='black')
    for x in (-40, 40):
        seat(lid, '3031', 'blue', (x, -8, 40))
        lid.add('3020', pose=move(x, -8, 100), color='medium azure')
    for x in (-30, 30):
        seat(lid, '3023b', 'tan', (x, -16, 80), spin(UP, 90))
    # Cap the seams and give the lid a contrasting inset.
    seat(lid, '3020', 'medium azure', (0, -16, 40))
    seat(lid, '3710', 'orange', (0, -16, 110))
    for x in (-70, 70):
        seat(lid, '3004', 'bright light yellow', (x, -32, 40), spin(UP, 90))
    hinges = []
    for x in (-20, 20):
        hinges.append(seat(m, '60471', 'black', (x, -112, 50), spin(UP, 180)))
    # Hold the lid 22.5 degrees back from vertical on the locking hinges.
    orientation = spin((1, 0, 0), 67.5)
    m.attach(lid, to=hinges[0].hinge[0], by=lid.children[0].hinge[0], orient=orientation)
    return m


if __name__ == '__main__':
    model = build()
    placed_lid = model.children[-1]
    second_lid_hinge = placed_lid.connector(placed_lid.what.children[1].hinge[0])
    check(model, contacts=[(model.children[-2].hinge[0], second_lid_hinge)])
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, str(output / 'preview.png'), az=30, el=20)

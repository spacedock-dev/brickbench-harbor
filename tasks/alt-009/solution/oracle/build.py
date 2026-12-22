"""The King's Tilt: two brick-built mounted knights on a grassy jousting field."""
from pathlib import Path
from math import asin, atan2, degrees
from brickagent import Assembly, ID, UP, move, spin, check, view


def horse(label, white=False):
    m = Assembly(label)
    # Four slim legs, connected in pairs by the black hooves.
    legs = []
    for x in (-40, 40):
        hoof = m.add('30136', pose=move(x, -24, 0) @ spin(UP, 90), color='black')
        for stud in hoof.stud:
            legs.append(m.attach('3005', to=stud, by=('hole', 0), color='white' if white else 'medium nougat'))
    belly = m.attach('3795', to=legs[0].stud[0], by=('hole', 0), orient=ID, color='reddish brown')
    # Origins follow the actual odd/even stud layout of the six-stud belly.
    if white:
        m.add('6215', pose=move(-30, -80, 0), color='white')
        m.add('6215', pose=move(50, -80, 0) @ spin(UP, 180), color='white')
    else:
        m.add('3002', pose=move(-20, -80, 0), color='reddish brown')
        m.add('3002', pose=move(40, -80, 0), color='reddish brown')
    saddle = m.add('3022', pose=move(-10, -88, 0), color='tan')
    # A narrow raised neck, a black bridle, two printed eyes and a long muzzle.
    neck = m.add('3004', pose=move(50, -104, -10), color='white' if white else 'medium nougat')
    skull = m.attach('47905', to=neck.stud[0], by=('hole', 0), color='black')
    for side in (0, 1):
        m.attach('98138p07', to=skull.open[side], by=('tube', 0), color='white')
    muzzle = m.attach('3005', to=neck.stud[1], by=('hole', 0), color='light bluish gray' if white else 'medium nougat')
    m.attach('3040b', to=skull.stud[0], by=('hole', 1), orient=spin(UP, 180), color='white' if white else 'reddish brown')
    m.attach('3069b', to=muzzle.stud[0], by=('hole', 0), orient=ID, color='white')
    # Mane and tail distinguish the mounts from generic four-legged creatures.
    m.add('85984', pose=move(-50, -80, 10), color='black')
    return m, saddle


def knight(label, heraldry, angle):
    m = Assembly(label)
    seat = m.add('3680', color='blue')
    swivel = m.attach('3679', to=seat.hinge[0], by=('hinge', 0), yaw=angle, color='light bluish gray')
    orient = spin(UP, angle)
    # Steel hips extend to either side of the saddle; the rider sits astride.
    hips = m.attach('3010', to=swivel.stud[0], by=('hole', 1), orient=orient @ spin(UP, 90), color='light bluish gray')
    torso = m.attach('3003', to=hips.stud[1], by=('hole', 0), orient=orient, color=heraldry)
    visor = m.attach('47905', to=torso.stud[2], by=('hole', 0), orient=orient @ spin(UP, 90), color='red' if heraldry == 'red' else 'black')
    m.attach('98138p0c', to=visor.open[0], by=('tube', 0), color='white')
    helmet = m.attach('30367c', to=visor.stud[0], by=('tube', 0), orient=orient, color='white')
    if heraldry == 'red':
        plume = m.attach('6141', to=helmet.open[0], by=('tube', 0), color='red')
        m.attach('54200', to=plume.stud[0], by=('hole', 0), orient=orient @ spin(UP, 90), color='red')
    else:
        plume = m.attach('6141', to=helmet.open[0], by=('tube', 0), color='dark bluish gray')
        m.attach('54200', to=plume.stud[0], by=('hole', 0), orient=orient @ spin(UP, 90), color='medium azure')
    # The gauntlet grips the actual narrow shaft, near its butt end.
    gauntlet = m.attach('3005', to=hips.stud[3], by=('hole', 0), orient=orient, color='yellow')
    grip = m.attach('61252' if heraldry == 'red' else '4081b', to=gauntlet.stud[0], by=('hole', 0), orient=orient @ spin(UP, 180), color='light bluish gray' if heraldry == 'red' else 'blue')
    m.attach('3957b', to=grip.clip[0], by=('bar', 0), orient=orient @ spin((0, 0, 1), 90), slide=30, color='light bluish gray' if heraldry == 'red' else 'blue')
    # The shield is held outboard, with room for the rider's torso and horse.
    elbow = m.attach('3023b', to=hips.stud[0], by=('hole', 1), orient=orient @ spin(UP, 90), color='tan')
    arm = m.attach('47905', to=elbow.stud[0], by=('hole', 0), orient=orient, color='red' if heraldry == 'red' else 'black')
    shield_orient = orient @ spin((1, 0, 0), 90)
    m.attach('30165' if heraldry == 'red' else '3039', to=arm.open[0], by=('tube', 0), orient=shield_orient, color=heraldry)
    return m, seat.hole[0]


def build():
    scene = Assembly("The King's Tilt")
    lawn = scene.add('91405', color='bright green')
    # Opposing lanes lie on either side of the wooden tilt barrier.
    for label, white, x, z, facing, heraldry in (
        ('Chestnut and Crimson Knight', False, -70, -60, 0, 'red'),
        ('White Charger and Azure Knight', True, 70, 60, 180, 'blue'),
    ):
        mount, saddle = horse(label, white)
        # Account for the lance hand's 50-LDU sideways offset so each
        # shaft aims directly at the opposing rider, across the barrier.
        aim = degrees(atan2(120, 160) - asin(50 / 200))
        rider, underside = knight(heraldry.title() + ' Knight', heraldry, aim)
        mount.attach(rider, to=saddle.stud[0], by=underside, orient=ID)
        scene.add(mount, pose=move(x, 0, z) @ spin(UP, facing))
    for center in (-40, 40):
        supports = []
        for dx in (-30, 30):
            supports.append(scene.attach('3062b', to=lawn.stud.near((center+dx, 0, 10)), by=('tube', 0), color='dark orange'))
        scene.attach('15207', to=supports[0].open[0], by=('hole', 0), color='reddish brown')
    # Small patches of worn ground and corner flowers frame the arena.
    for x, z in ((-100, -100), (-60, -100), (60, 100), (100, 100)):
        scene.attach('3068b', to=lawn.stud.near((x-10, 0, z-10)), by=('hole', 0), color='dark tan')
    for x, z in ((-130, 130), (130, -130)):
        leaves = scene.attach('4727', to=lawn.stud.near((x, 0, z)), by=('tube', 0), color='bright green')
        scene.attach('98262', to=leaves.open[0], by=('tube', 0), color='yellow')
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=30, el=25)

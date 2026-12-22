"""The Slime Cavalier: a tiny knight and his cheerful, oversized mount."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

GREEN = 'green'
SILVER = 'flat silver'


def knight():
    fig = Assembly('silver_knight')
    hips = fig.add('3815b', color=SILVER)
    legs = []
    for stem, h in [('3816c', 0), ('3817c', 1)]:
        legs.append(fig.attach(stem, to=hips.hinge[h], by=('hinge', 0),
                               orient=spin((1, 0, 0), -45), color=SILVER))
    torso = fig.attach('973p40', to=hips.fixed[1], by=('fixed', 0), color=SILVER)
    hands = []
    for stem, shoulder, swing in [('3818', 0, 270), ('3819', 1, 150)]:
        arm = fig.attach(stem, to=torso.hinge[shoulder], by=('hinge', 0), yaw=swing, color=SILVER)
        hands.append(fig.attach('3820', to=arm.hinge[1], by=('hinge', 0), yaw=45 if shoulder == 0 else 0, color='dark bluish gray'))
    head = fig.attach('3626bp01', to=torso.pin[0], by=('socket', 0), color='yellow')
    fig.attach('89520', to=head.open[0], by=('tube', 0), color=SILVER)
    fig.attach('3847', to=hands[0].clip[0], by=('bar', 1), yaw=90, flip=False, color=SILVER)
    fig.attach('3846', to=hands[1].clip[0], by=('bar', 1), flip=False, color='yellow')
    return fig, legs[0].hole[0]


def build():
    model = Assembly('The Slime Cavalier')
    # Four quarter-round walls; central plates tie them and the core together.
    model.add('3035', pose=move(0, 24, 0), color=GREEN)
    for layer, y in enumerate([0, -24]):
        for x, angle in [(40, 0), (40, 90), (-40, 180), (-40, 270)]:
            model.add('2577', pose=move(x, y, 0) @ spin(UP, angle), color=GREEN)
        for z in [-60, -20, 20, 60]:
            if layer == 1 and z == -60:
                holder_left = model.add('11211', pose=move(-20, y, -70), color=GREEN)
                model.add('11211', pose=move(20, y, -70), color=GREEN)
                model.add('3010', pose=move(0, y, -50), color=GREEN)
            else:
                model.add('3001', pose=move(0, y, z), color=GREEN)
    # Central roof is raised two plates to match the 64-LDU corner domes.
    for y in [-32, -40]:
        model.add('3035', pose=move(0, y, 0) @ spin(UP, 90), color=GREEN)
    for x, angle in [(40, 0), (40, 90), (-40, 180), (-40, 270)]:
        model.add('49612', pose=move(x, -88, 0) @ spin(UP, angle) @ move(10, 0, -10), color=GREEN)
    roof_front = model.add('61487', pose=move(0, -88, -10), color=GREEN)
    model.add('61487', pose=move(0, -88, 10) @ spin(UP, 180), color=GREEN)

    # Side studs in the front wall carry the expressive face.
    holder = holder_left
    face = Assembly('friendly_face')
    backing = face.add('3020', color=GREEN)
    for x in [-40, 40]:
        eye_base = face.attach(
            '4032a', to=backing.stud.near((x + (10 if x < 0 else -10), 0, 10)),
            by=('hole', 2 if x < 0 else 0), orient=ID, color=GREEN)
        white = face.attach('18674', to=eye_base.stud[0], by=('hole', 0), orient=ID, color='white')
        face.attach('98138pz0', to=white.open[0], by=('tube', 0), orient=ID, color='black')
    face.attach('3069b', to=backing.stud.near((-10, 0, 10)),
                by=('hole', 0), orient=ID, color=GREEN)
    for angle in [0, 270]:
        cheek = face.attach(
            '79491', to=backing.stud.near((30 if angle == 0 else -30, 0, -10)),
            by=('hole', 0 if angle == 0 else 1), orient=spin(UP, angle + 270), color=GREEN)
        face.attach('27925', to=cheek.stud[0], by=('hole', 1),
                    orient=spin(UP, angle), color='red')
    model.attach(face, to=holder.open[1], by=backing.hole[2], orient=spin((1, 0, 0), 90), color=GREEN)

    # Low, rounded ooze lobes make the mount spread outward at the floor.
    for x in [-120, 120]:
        model.add('3020', pose=move(x, 24, 0), color=GREEN)
    for x, z, angle in [(-130, 10, 0), (130, -10, 180)]:
        for y in [16, 8]:
            model.add('3024', pose=move(x, y, z), color=GREEN)
        lobe = model.add('67810', pose=move(x, -8, z) @ spin(UP, angle), color=GREEN)
        model.attach('98138', to=lobe.stud[0], by=('tube', 0), color=GREEN)

    # Narrow raised saddle leaves the seated boots clear of the curved back.
    bridge = model.attach('3020', to=roof_front.stud[0], by=('hole', 2), orient=ID, color=GREEN)
    saddle = model.attach('3937', to=bridge.stud[2], by=('hole', 0), orient=ID, color='reddish brown')
    seat_plate = model.attach('3938', to=saddle.hinge[0], by=('hinge', 0), orient=spin((1, 0, 0), 45), color='reddish brown')
    rider, seat = knight()
    model.attach(rider, to=seat_plate.open[0], by=seat, orient=ID)
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=25, el=22)

"""Brick-built railway conductor with a green departure flag and a lantern."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

FRONT = spin((1, 0, 0), 90)


def head():
    h = Assembly('Friendly conductor head')
    # Warm cheek highlights and a sculpted black moustache.
    jaw = h.add('3001', color='yellow', pose=move(0, 0, 20))
    for x in (-30, 30):
        h.add('3004', color='bright light yellow', pose=move(x, 0, -20) @ spin(UP, 90))
    # The gap behind the moustache leaves clearance for its rear studs.
    mouth = []
    for x in (-10, 10):
        mouth.append(h.add('47905', color='black', pose=move(x, 0, -30)))
    h.attach('85984', to=mouth[0].open[0], by=('hole', 0), orient=FRONT, color='black')
    # The eye mounting plate sits on an eight-LDU bed to match a brick course.
    bed = []
    for x in (-10, 10):
        bed.append(h.attach('3023b', to=mouth[0 if x < 0 else 1].stud[0],
                            by=('hole', 0), orient=spin(UP, 90), color='tan'))
    eyes = h.attach('99206', to=bed[0].stud[0], by=('hole', 0), orient=ID, color='light bluish gray')
    for i in (0, 1):
        h.attach('98138p07', to=eyes.open[i], by=('tube', 0), orient=FRONT, color='white')
    for x in (-30, 30):
        for z in (-30, -10):
            h.add('3005', color='yellow', pose=move(x, -24, z))
    back = h.attach('3001', to=jaw.stud[0], by=('hole', 0), orient=ID, color='yellow')
    forehead = h.attach('3001', to=eyes.stud[0], by=('hole', 2), orient=ID, color='yellow')
    h.attach('3001', to=back.stud[0], by=('hole', 0), orient=ID, color='yellow')
    # A low blue crown with a projecting, sloping black visor.
    brim = h.attach('3031', to=forehead.stud[0], by=('hole', 0), orient=ID, color='blue')
    for x in (-30, -10, 10, 30):
        h.attach('3040b', to=brim.stud.near((x, -56, -30)), by=('hole', 1), orient=ID, color='black')
    crown = []
    for x in (-20, 20):
        crown.append(h.attach('3002', to=brim.stud.near((x+10, -56, -10)),
                              by=('hole', 0), orient=spin(UP, 90), color='blue'))
    h.attach('3031', to=crown[0].stud.near((-30, -80, -10)), by=('hole', 1), orient=ID, color='blue')
    return h


def build():
    m = Assembly('All aboard! Railway conductor')
    # A compact station paving plinth; the shoes lock its two halves together.
    floor_front = m.add('3034', color='light bluish gray', pose=move(0, 0, -20))
    m.add('3034', color='light bluish gray', pose=move(0, 0, 20))
    for x in (-40, 40):
        boot = m.attach('3002', to=floor_front.stud.near((x-10, 0, -30)),
                        by=('hole', 0), orient=spin(UP, 90), color='black')
        # Three courses, with a crisp central gap between the trousers.
        support = [boot, boot]
        for layer in range(3):
            row = []
            for j, z in enumerate((-10, 10)):
                row.append(m.attach('3004', to=support[j].stud.near((x-10, -24-24*layer, z)),
                                    by=('hole', 0), orient=ID, color='dark blue'))
            support = row
    # The rows are placed on the same stud grid, so their complete seated joins
    # (including those beyond the single authored attachment) are detected.
    m.add('2456', color='black', pose=move(0, -120, 0))
    for level in range(2):
        y = -144 - 24*level
        for z, sign in ((-20, 1), (20, -1)):
            m.add('3001', color='blue', pose=move(-20*sign, y, z))
            m.add('3003', color='blue', pose=move(40*sign, y, z))
    for z in (-20, 20):
        m.add('3001', color='blue', pose=move(0, -192, z))
    shoulders = {}
    for side in (-1, 1):
        shoulders[side] = m.add('30414', color='blue',
                               pose=move(50*side, -192, 0) @ spin(UP, 90*side))
    # White collar brackets carry a blue jacket front, lapels, badge and buttons.
    collar = []
    for x in (-20, 20):
        collar.append(m.add('44728', color='white', pose=move(x, -200, -30)))
    front_plates = []
    for i in (0, 1):
        front_plates.append(m.attach('3710', to=collar[0].open[2*i], by=('hole', 0), orient=FRONT, color='blue'))
    for i, turn in ((1, 90), (2, -90)):
        m.attach('3040b', to=front_plates[0].stud[i], by=('hole', 0),
                 orient=FRONT @ spin(UP, turn), color='white')
    m.attach('6141', to=front_plates[1].stud[0], by=('tube', 0), orient=FRONT, color='trans orange')
    for i in (1, 2):
        m.attach('6141', to=front_plates[1].stud[i], by=('tube', 0), orient=FRONT, color='dark bluish gray')
    m.add('3031', color='blue', pose=move(0, -208, 0))
    m.add(head(), pose=move(0, -232, 0))
    hands = {}
    for side in (-1, 1):
        orient = spin((0, 0, 1), 90*side)
        arm = m.attach('3003', to=shoulders[side].open[1 if side > 0 else 2],
                       by=('hole', 0), orient=orient, color='medium azure')
        forearm = m.attach('3003', to=arm.stud[0], by=('hole', 0), orient=orient, color='medium azure')
        hands[side] = m.attach('3003', to=forearm.stud[0], by=('hole', 0), orient=orient, color='yellow')
    # Flag: a vertical pole gripped by the raised left hand, with a thin green cloth.
    grip = m.attach('4081b', to=hands[-1].stud[2], by=('hole', 0),
                    orient=spin((0, 0, 1), -90), color='blue')
    pole = m.attach('3957b', to=grip.clip[0], by=('bar', 0), orient=ID, slide=-25, color='light bluish gray')
    flag_mount = m.attach('61252', to=pole.bar[0], by=('clip', 0),
                         orient=spin((0, 0, 1), -90) @ FRONT, slide=35, color='light bluish gray')
    flag = m.attach('3031', to=flag_mount.stud[0], by=('hole', 15), orient=FRONT, color='bright green')
    for i in (0, 3):
        m.attach('2431', to=flag.stud[i], by=('hole', 0), orient=FRONT, color='green')
    # Lantern: horizontal carrying bar, open handle and luminous amber glass.
    wrist = m.attach('3023b', to=hands[1].stud[0], by=('hole', 0),
                     orient=spin((0, 0, 1), 90) @ spin(UP, 90), color='tan')
    grip_r = m.attach('4081b', to=wrist.stud[0], by=('hole', 0),
                     orient=spin((0, 0, 1), 90) @ spin(UP, 90), color='blue')
    handlebar = m.attach('3957b', to=grip_r.clip[0], by=('bar', 0), orient=FRONT, color='blue')
    hanger = m.attach('4081b', to=handlebar.bar[0], by=('clip', 0), orient=spin(UP, -90), slide=24, color='blue')
    handle = m.attach('60592', to=hanger.hole[0], by=('open', 0), orient=ID, color='black')
    roof = m.attach('3679', to=handle.hole[0], by=('stud', 0), orient=ID, color='light bluish gray')
    roof_base = m.attach('3680', to=roof.hinge[0], by=('hinge', 0), orient=ID, color='blue')
    glass_top = m.attach('3941', to=roof_base.hole[0], by=('stud', 0), orient=ID, color='trans orange')
    glass_bottom = m.attach('3941', to=glass_top.hole[0], by=('stud', 0), orient=ID, color='trans orange')
    m.attach('3002', to=glass_bottom.hole[0], by=('stud', 0), orient=ID, color='black')
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=20, el=18, width=1400, height=1200)

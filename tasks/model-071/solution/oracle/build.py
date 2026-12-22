"""Percy the pedalling pelican: a brick-built character on a red bicycle."""
import math
from pathlib import Path
from brickagent import Assembly, Pose, ID, UP, move, spin, check, view


def beam_orientation(dx, dy):
    d = math.hypot(dx, dy)
    a, b = dx / d, dy / d
    return Pose((-b, 0, a, a, 0, b, 0, 1, 0))


def build():
    m = Assembly("Percy - seaside cyclist")
    # The stud-bearing hubs also carry the saddle and the handlebars.
    hubs = {}
    for key, x, y in [('seat', 0, -160), ('handle', 120, -160),
                      ('crank', 0, 0), ('rear', -120, 0), ('front', 120, 0)]:
        brick = m.add('73230', pose=move(x, y-10, 60 if key in ('rear', 'front') else 0), color='red')
        axle = m.attach('3708' if key in ('seat', 'crank') else '3707', to=brick.cross[0], by=('axle', 0),
                        orient=spin(UP, 90), slide=60 if key in ('rear', 'front') else 0, color='light bluish gray')
        hubs[key] = (brick, axle)

    def rail(a, b, stem, z):
        pa, pb = hubs[a][1].axle[0].at, hubs[b][1].axle[0].at
        dx, dy = pb[0]-pa[0], pb[1]-pa[1]
        return m.attach(stem, to=hubs[a][1].axle[0], by=('socket', 0),
                        orient=beam_orientation(dx, dy), slide=-z, color='red')

    rail('rear', 'seat', '32525', 30)
    rail('rear', 'crank', '32524', -50)
    rail('crank', 'seat', '40490', 50)
    rail('seat', 'handle', '32524', -70)
    rail('crank', 'handle', '32525', -30)
    rail('front', 'handle', '40490', 30)
    rail('front', 'handle', '40490', -50)
    # Thin, open spoke wheels, with tyres rather than solid brick discs.
    for key in ('rear', 'front'):
        # These axle hubs are outside the wheel. The wheel takes the middle.
        # Move stud hub to the outside, leaving the wheel's crosshole unobstructed.
        rim = m.attach('2903', to=hubs[key][1].axle[0], by=('cross', 0),
                       orient=ID, color='light bluish gray')
        m.attach('6596', to=rim.fixed[0], by=('fixed', 0), color='black')
    for key in hubs:
        for z in (-70, 70):
            if (z == 70 and key in ('rear', 'front')) or (z == -70 and key in ('seat', 'handle')):
                continue
            if key == 'crank' and z == -70:
                continue
            m.attach('3713', to=hubs[key][1].axle[0], by=('cross', 0),
                     orient=ID, slide=-z, color='light bluish gray')
    m.attach('3648', to=hubs['crank'][1].axle[0], by=('cross', 0), orient=ID,
             slide=70, color='light bluish gray')

    handle = m.attach('6541', to=hubs['handle'][0].open[0], by=('hole', 2), orient=ID, color='red')
    handle_axle = m.attach('3706', to=handle.socket[0], by=('axle', 0),
                          orient=spin(UP, 90), color='light bluish gray')
    for z in (-40, 40):
        m.attach('3713', to=handle_axle.axle[0], by=('cross', 0), orient=ID, slide=-z, color='black')

    # Opposing crank arms carry two large, flat webbed feet.
    pedal_axles = {}
    for side, sign in [('near', -1), ('far', 1)]:
        crank = m.attach('6632', to=hubs['crank'][1].axle[0], by=('cross', 0),
                         orient=beam_orientation(0, sign), slide=-90*sign, color='black')
        axle = m.attach('3705', to=crank.cross[1], by=('axle', 0),
                        orient=spin(UP, 90), color='light bluish gray')
        pedal_axles[side] = axle
        pedal = m.attach('73230', to=axle.axle[0], by=('cross', 0), orient=ID,
                         slide=-40*sign, color='black')
        platform = m.attach('3710', to=pedal.open[0], by=('hole', 0), orient=ID, color='black')
        heel = m.attach('6141', to=platform.stud[3], by=('tube', 0), orient=ID, color='black')
        foot = m.attach('51739', to=heel.stud[0], by=('hole', 4 if sign == -1 else 3),
                        orient=ID, color='orange')
        m.attach('3023', to=foot.stud[1], by=('hole', 0), orient=ID, color='orange')
        m.attach('15068', to=foot.stud[0], by=('hole', 2), orient=ID, color='orange')

    # A clear display support joins the crank to the road plinth.
    support = hubs['crank'][0]
    for _ in range(3):
        support = m.attach('3062b', to=support.hole[0] if support.what == '73230' else support.tube[0],
                           by=('open', 0), orient=ID, color='trans clear')
    for _ in range(3):
        support = m.attach('6141', to=support.tube[0], by=('stud', 0), orient=ID, color='trans clear')
    base = m.attach('41539', to=support.tube[0], by=('stud', 31), orient=ID, color='black')
    bases = {}
    for col, x in enumerate((-150, 10, 170)):
        for row, z in enumerate((-70, 90)):
            plate = base if (col, row) == (1, 0) else m.add(
                '41539', pose=move(x, 110, z), color='black')
            bases[col, row] = plate
            for i in range(4):
                for j in range(4):
                    address = 16*i + 2*j
                    if (col, row, i, j) == (1, 0, 1, 3):
                        for k in (22, 23, 30):
                            m.attach('3070b', to=plate.stud[k], by=('hole', 0), color='dark bluish gray')
                        continue
                    if row == 0 and j == 2:
                        for k in (0, 1):
                            m.attach('3069b', to=plate.stud[address+k], by=('hole', 0), orient=ID,
                                     color='white' if k == 1 and i % 2 == 0 else 'dark bluish gray')
                        continue
                    c = 'dark bluish gray'
                    if row == 0 and j == 0:
                        c = 'medium azure' if (i+col) % 3 else 'dark azure'
                    elif (row == 0 and j == 1) or (row == 1 and j >= 2):
                        c = 'tan' if j != 3 else 'dark tan'
                    m.attach('3068b', to=plate.stud[address], by=('hole', 0), orient=ID, color=c)
    # Underlying plates bind all six panels into one rigid display plinth.
    for row in (0, 1):
        for col in (1, 2):
            m.attach('3020', to=bases[col, row].hole[3], by=('stud', 6), orient=ID, color='black')
    for col in range(3):
        m.attach('3020', to=bases[col, 0].hole[31], by=('stud', 0),
                 orient=spin(UP, 90), color='black')

    # Saddle and rounded rump: a compact core with sculpted white outer surfaces.
    saddle = m.attach('3020', to=hubs['seat'][0].open[0], by=('tube', 1), orient=ID, color='black')
    belly = m.attach('3020', to=saddle.stud[0], by=('hole', 0), orient=ID, color='white')
    corner_bricks = {}
    for j in (0, 1, 6, 7):
        corner_bricks[j] = m.attach('3005', to=belly.stud[j], by=('hole', 0), orient=ID, color='white')
    hip = m.attach('3700', to=belly.stud[2], by=('hole', 2), orient=ID, color='white')
    m.attach('3700', to=belly.stud[3], by=('hole', 2), orient=ID, color='white')
    near = m.attach('30414', to=corner_bricks[0].stud[0], by=('hole', 0), orient=ID, color='white')
    far = m.attach('30414', to=corner_bricks[7].stud[0], by=('hole', 0), orient=spin(UP, 180), color='white')
    shoulder_near = m.attach('3010', to=near.stud[0], by=('hole', 0), orient=ID, color='white')
    shoulder_far = m.attach('3010', to=far.stud[0], by=('hole', 0), orient=spin(UP, 180), color='white')
    near_skin = Pose((0, 0, 1, 1, 0, 0, 0, 1, 0))
    far_skin = Pose((0, 0, 1, -1, 0, 0, 0, -1, 0))
    flank_near = m.attach('43712', to=near.open[0], by=('hole', 13), orient=near_skin, color='white')
    flank_far = m.attach('43712', to=far.open[3], by=('hole', 15), orient=far_skin, color='white')
    cap = m.attach('3020', to=shoulder_near.stud[0], by=('hole', 0), orient=ID, color='white')
    cap = m.attach('3020', to=cap.stud[0], by=('hole', 0), orient=ID, color='white')
    rump = m.attach('43712', to=cap.stud[4], by=('hole', 5), orient=spin(UP, -90), color='white')
    tail_support = []
    for j in (13, 15):
        tail_support.append(m.attach('3004', to=rump.hole[j], by=('stud', 0), orient=ID, color='white'))
    m.attach('3660b', to=tail_support[0].hole[0], by=('open', 0),
             orient=spin(UP, -90), color='white')
    # The neck comes from the front of the shoulders, with a swept rear surface.
    neck = m.attach('3941', to=rump.stud[3], by=('hole', 0), orient=ID, color='white')
    for _ in range(3):
        neck = m.attach('3941', to=neck.stud[0], by=('hole', 0), orient=ID, color='white')
    chin = m.attach('3021', to=neck.stud[0], by=('hole', 0), orient=ID, color='white')
    # A single stud-thin upper bill has a golden lip and a smooth yellow surface.
    bill = m.attach('3034', to=chin.stud[4], by=('hole', 0), orient=ID, color='orange')
    for j in (0, 4, 8, 12):
        m.attach('3068b', to=bill.stud[j], by=('hole', 0), orient=ID, color='yellow')
    # Paired inverted curves produce the sagging pelican throat pouch.
    for j in (2, 3):
        lip = m.attach('3666', to=bill.hole[j], by=('stud', 0), orient=ID, color='bright light orange')
        lip = m.attach('3710', to=lip.hole[0], by=('stud', 0), orient=ID, color='bright light orange')
        pouch = m.attach('13547', to=lip.hole[3], by=('open', 0),
                         orient=spin(UP, 90), color='bright light orange')
    # The eye bricks bridge the crown, leaving the bill projecting from the face.
    e_near = m.attach('11211', to=chin.stud[0], by=('hole', 0), orient=ID, color='white')
    e_far = m.attach('11211', to=chin.stud[3], by=('hole', 0), orient=spin(UP, 180), color='white')
    crown = m.attach('3022', to=e_near.stud[0], by=('hole', 0), orient=ID, color='white')
    m.attach('3023', to=crown.stud[2], by=('hole', 0), orient=spin(UP, 90), color='white')
    m.attach('15068', to=crown.stud[0], by=('hole', 3), orient=spin(UP, -90), color='white')
    for holder, index in ((e_near, 1), (e_far, 0)):
        ring = m.attach('6141', to=holder.open[index], by=('tube', 0), color='yellow')
        m.attach('98138p07', to=ring.stud[0], by=('tube', 0), color='white')
        m.attach('98138', to=holder.open[1-index], by=('tube', 0), color='white')

    # Broad feathered wings reach down and forward to the handlebar grips.
    a, b = math.cos(math.radians(20)), math.sin(math.radians(20))
    wing_near = Pose((a, 0, b, b, 0, -a, 0, 1, 0))
    wing_far = Pose((a, 0, -b, b, 0, a, 0, -1, 0))
    for holder, index, orient in ((flank_near, 0, wing_near), (flank_far, 2, wing_far)):
        mount = m.attach('6141', to=holder.stud[index], by=('tube', 0), color='white')
        wing = m.attach('3795', to=mount.stud[0], by=('hole', 2 if holder is flank_near else 3), orient=orient, color='white')
        for j in (0, 4):
            m.attach('3023', to=wing.stud[j+2], by=('hole', 0),
                     orient=orient @ spin(UP, 90), color='white')
            m.attach('15068', to=wing.stud[j], by=('hole', 3),
                     orient=orient @ spin(UP, -90), color='white')
        tips = m.attach('3022', to=wing.stud[8], by=('hole', 0), orient=orient, color='black')
        m.attach('3023', to=tips.stud[2], by=('hole', 0),
                 orient=orient @ spin(UP, 90), color='black')
        for j in (0, 1):
            m.attach('11477', to=tips.stud[j], by=('hole', 1),
                     orient=orient @ spin(UP, -90), color='black')
    # One knee is extended over the rising pedal; the other folds forward.
    m.attach('32524', to=hubs['seat'][1].axle[0], by=('socket', 0),
             orient=beam_orientation(0, 1), slide=110, color='bright light orange')
    thigh = m.attach('32524', to=hubs['seat'][1].axle[0], by=('socket', 0),
                     orient=beam_orientation(math.sqrt(4400), 100), slide=-90, color='bright light orange')
    knee_axle = m.attach('3705', to=thigh.socket[-1], by=('axle', 0),
                         orient=spin(UP, 90), slide=-10, color='light bluish gray')
    m.attach('32065', to=knee_axle.axle[0], by=('socket', 0),
             orient=beam_orientation(-math.sqrt(4400), 100), slide=-10, color='bright light orange')
    return m


if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=20, el=15)
    view(model, output / 'back.png', az=210, el=25)

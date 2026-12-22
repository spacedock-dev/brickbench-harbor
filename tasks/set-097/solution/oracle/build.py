"""The Sea Opens — a LEGO display diorama.

All dimensions are LDraw units. The model uses a bonded plinth, stud-seated
water courses, side-mounted curved water panels and individually posed figures.
"""
from brickagent import Assembly, ID, UP, move, spin, connectors, parts, check, view
import math
import random


def leader():
    fig = Assembly('01 Moses with raised wooden staff')
    robe = fig.add('36036', color='red')
    torso = fig.attach('973psx', to=robe.fixed[1], by=('fixed', 0), color='red')
    # The neck accessory sits in its native frame, supported by the torso.
    fig.add('10052', pose=move(0, -32, 0), color='dark brown')
    head = fig.attach('3626bps4', to=torso.pin[0], by=('socket', 0), slide=4, color='yellow')
    fig.attach('3901', to=head.open[0], by=('tube', 0), color='dark brown')
    for arm, shoulder, swing in [('3818', 0, 10), ('3819', 1, 225)]:
        limb = fig.attach(arm, to=torso.hinge[shoulder], by=('hinge', 0), yaw=swing, color='red')
        hand = fig.attach('3820', to=limb.hinge[1], by=('hinge', 0), yaw=180 if shoulder == 0 else 0, color='yellow')
        if shoulder == 0:
            fig.attach('49492', to=hand.clip[0], by=('bar', 3), flip=False, slide=10, color='reddish brown')
    return fig, robe.hole[0]


def bundle(cloth_color="tan"):
    unit = Assembly('Cloth-wrapped travel bundle')
    handle = unit.add('48336', color='reddish brown')
    base = unit.attach('3022', to=handle.stud[0], by=('hole',0), orient=ID, color=cloth_color)
    belt = unit.attach('3023b', to=base.stud[1], by=('hole',0), orient=ID, color='reddish brown')
    unit.attach('15068', to=belt.stud[0], by=('hole',0), orient=ID, color=cloth_color)
    return unit, handle.bar[0]


def traveler(index, robe_color, hair, hair_color, basket=False):
    fig = Assembly(f'{index:02d} Traveler carrying a bundle')
    hips = fig.add('3815b', color=robe_color)
    legs = [fig.attach(part, to=hips.hinge[i], by=('hinge', 0), color=robe_color)
            for i, part in enumerate(['3816c', '3817c'])]
    torso = fig.attach('973pr2', to=hips.fixed[1], by=('fixed', 0), color=robe_color)
    # Shoulder sacks and wicker panniers are the travelers' carried belongings.
    fig.add('4523' if basket else '92590', pose=move(0, -31 if basket else -32, 0),
            color='dark tan' if basket else 'tan')
    for part, shoulder, swing in [('3818', 0, 235), ('3819', 1, 230)]:
        arm = fig.attach(part, to=torso.hinge[shoulder], by=('hinge', 0), yaw=swing, color=robe_color)
        hand = fig.attach('3820', to=arm.hinge[1], by=('hinge', 0), color='yellow')
        if shoulder == 1:
            parcel, grip = bundle('dark tan' if index%2 == 0 else 'tan')
            fig.attach(parcel, to=hand.clip[0], by=grip, yaw=90)
    head = fig.attach('3626bp03' if index%2 == 0 else '3626bp01', to=torso.pin[0], by=('socket', 0), slide=4, color='yellow')
    fig.attach(hair, to=head.open[0], by=('tube', 0), color=hair_color)
    return fig, legs[0].hole[2]


class StudBuilder:
    """Place every grid part using an actual receiving stud."""
    def __init__(self, model):
        self.model = model
        self.tops = {}

    def register(self, occ):
        for kind in ('stud', 'open'):
            for c in getattr(occ, kind):
                x, y, z = c.at
                if abs(c.axis[1] - 1) < 1e-7:
                    key = (round(x, 5), round(z, 5))
                    if key not in self.tops or y < self.tops[key].at[1] - 1e-7:
                        self.tops[key] = c
        return occ

    def rect(self, part, x, z, color, rotation=0):
        orient = spin(UP, rotation) if rotation else ID
        candidates = []
        for i, source in enumerate(connectors(part, 'hole')):
            v = orient.matrix[:3, :3] @ source.at
            key = (round(x + v[0], 5), round(z + v[2], 5))
            if key in self.tops:
                candidates.append((self.tops[key].at[1], i, self.tops[key]))
        _, i, target = min(candidates, key=lambda c:c[0])
        occ = self.model.attach(part, to=target, by=('hole', i), orient=orient, color=color)
        return self.register(occ)

    def on(self, part, x, z, color, by=('hole', 0), orient=ID):
        target = self.tops[(round(x, 5), round(z, 5))]
        occ = self.model.attach(part, to=target, by=by, orient=orient, color=color)
        return self.register(occ)


def build():
    model = Assembly('THE SEA OPENS — passage through the waves')
    grid = StudBuilder(model)
    rng = random.Random(104)

    # Four sixteen-stud foundation panels, bonded by the offset masonry above.
    for x in (-160, 160):
        for z in (-160, 160):
            grid.register(model.add('91405', pose=move(x, 0, z), color='black'))
    # A one-brick-high display plinth; offset seams connect the four panels.
    for row, z in enumerate(range(-300, 301, 40)):
        lengths = [4]*8 if row % 2 == 0 else [2]+[4]*7+[2]
        start = -320
        for length in lengths:
            x = start + length*10
            edge = row in (0, 15) or start == -320 or start+length*20 == 320
            grid.rect('3001' if length == 4 else '3003', x, z,
                      'dark blue' if edge else 'dark tan')
            start += length*20
    # Bond the center seam with a pair of transverse plates at the seabed level.
    for z in (-20, 20):
        grid.rect('3020', 0, z, 'tan')
    # Plate mosaic. Exclude the two seam plates' footprint.
    for zi in range(-16,16,2):
        for xi in range(-16,16,2):
            if zi in (-2,0) and xi in (-2,0):
                continue
            col = ('tan' if -7 <= xi <= 5 else 'dark blue')
            if col == 'tan' and rng.random() < .16: col = 'dark tan'
            grid.rect('3022', (xi+1)*20, (zi+1)*20, col)

    for x in (-80,80):
        grid.rect('3020', x, 0, 'dark tan', rotation=90)

    # Sculpted water walls. The middle retreats, the upper courses lean inward.
    heights = [8,9,10,10,9,8,9,10,11,10,9,10,9,8]
    for side in (-1, 1):
        for segment, zi in enumerate(range(-12,16,2)):
            height = heights[(segment + (3 if side == -1 else 0)) % len(heights)]
            for level in range(height):
                # Width four, with a concave outline varying over the height.
                rel = level / (height-1)
                inner = 8 if rel < .12 else 9 if rel < .25 else 10 if rel < .38 else 11 if rel < .66 else 10 if rel < .78 else 9 if rel < .9 else 8
                water_color = ('dark blue' if rel < .22 else 'blue' if rel < .56
                               else 'dark azure' if rel < .85 else 'medium azure')
                z = (zi+1)*20
                grid.rect('3020', side*(inner+2)*20, z, water_color)
                if level in (1,3,5,7) and level < height-1:
                    # Two side studs carry a glossy, curved vertical water panel.
                    rot = -90 if side == 1 else 90
                    face = grid.rect('11211', side*(inner+.5)*20, z, water_color, rot)
                    if segment in (0,13):
                        # Finished end faces make the wave's thickness readable.
                        exposed_end = -1 if segment == 0 else 1
                        grid.rect('3622', side*(inner+2.5)*20, z-exposed_end*10, water_color)
                        for end in (exposed_end,):
                            end_z = z + end*10
                            rotation = 0 if end == -1 else 180
                            panel = grid.rect('11211', side*(inner+2)*20, end_z, water_color, rotation)
                            single = grid.rect('87087', side*(inner+3.5)*20, end_z, water_color, rotation)
                            model.attach('15068', to=panel.open[0 if level < 4 else 1],
                                         by=('hole',2), yaw=0 if level < 4 else 180, color=water_color)
                            model.attach('11477', to=single.open[0], by=('hole',1),
                                         yaw=0 if level < 4 else 180, color=water_color)
                    else:
                        grid.rect('3002', side*(inner+2.5)*20, z, water_color)
                    model.attach('15068', to=face.open[0 if level < 4 else 1], by=('hole',2),
                                 yaw=0 if level < 4 else 180, color=('trans light blue' if (segment+level)%5 == 0 else water_color))
                else:
                    grid.rect('3001', side*(inner+2)*20, z, water_color)
            # Curled underside, with two separate one-stud wave fingers.
            for lane in (zi, zi+1):
                root_x = side*(inner+2.5)*20
                orient = spin(UP, -side*90)
                grid.on('3024', root_x, (lane+.5)*20, 'medium azure')
                curl = grid.on('13547', root_x, (lane+.5)*20, 'medium azure', orient=orient)
                # A soft rounded white lip at the overhanging edge.
                model.attach('11477', to=curl.open[0], by=('hole',1),
                             orient=orient, color='white')
                # White spray and a second white arc following the crest.
                grid.on('6141', side*(inner+1.5)*20, (lane+.5)*20, 'white', by=('tube',0))
                model.attach('11477', to=curl.stud[1], by=('hole',1),
                             orient=spin(UP, side*90), color='white')
                outer = grid.on('6141', side*(inner+3.5)*20, (lane+.5)*20, 'white', by=('tube',0))
                model.attach('11477', to=outer.stud[0], by=('hole',0),
                             orient=spin(UP,side*90), color='white')

    # Low rivulets at the foot of the vertical sea; the center stays dry.
    for side in (-1,1):
        for zi in range(-12,16,2):
            for dx in (6,):
                grid.on('11477', side*(dx+.5)*20, (zi+.5)*20,
                        'trans light blue' if zi%4 == 0 else 'medium azure',
                        by=('hole',1), orient=spin(UP, -side*90))

    # Dry seabed: an irregular surface, walking route, and scattered stones.
    reserved = set()
    figures = [(0,-13.5), (2,-7.5), (-2,-2.5), (2,2.5), (-2,7.5), (2,12.5)]
    for fx,fz in figures:
        for xi in range(math.floor(fx)-2, math.floor(fx)+3):
            for zi in range(math.floor(fz)-2, math.floor(fz)+3):
                reserved.add((xi,zi))
    for zi in range(-16,16):
        for xi in range(-6,6):
            if (xi,zi) in reserved or (xi,zi) in [(-5,-15),(4,-12),(-5,-6),(4,-1),(-5,4),(4,9),(-5,13)]: continue
            r=rng.random()
            if r<.11:
                grid.on('54200', (xi+.5)*20, (zi+.5)*20,
                        rng.choice(['light bluish gray','dark bluish gray','dark tan']),
                        orient=spin(UP,rng.choice([0,90,180,270])))
            elif r<.27:
                grid.on('98138', (xi+.5)*20, (zi+.5)*20,
                        rng.choice(['dark tan','tan','light bluish gray']), by=('tube',0))
            elif r<.54:
                grid.on('3070b', (xi+.5)*20, (zi+.5)*20,
                        'tan' if rng.random()<.8 else 'dark tan')
    # Bigger rounded stones framing the foreground, kept away from the figures.
    for x,z in [(-4.5,-14.5),(4.5,-11.5),(-4.5,-5.5),(4.5,-.5),(-4.5,4.5),(4.5,9.5),(-4.5,13.5)]:
        # place only on an unadorned top stud; separate rocks may vary in height.
        grid.on('6141', x*20,z*20,'dark bluish gray',by=('tube',0))

    hero, foot = leader()
    model.attach(hero, to=grid.tops[(-10.,-270.)], by=foot, orient=ID)
    palettes = [('dark tan','40235','white',False),
                ('sand green','3901','black',True),
                ('medium nougat','3901','dark brown',False),
                ('tan','3901','dark bluish gray',False),
                ('dark orange','40235','tan',True)]
    for index, ((x,z), palette) in enumerate(zip(figures[1:],palettes),2):
        fig, foot = traveler(index,*palette)
        model.attach(fig, to=grid.tops[((x-.5)*20,z*20)], by=foot, orient=ID)
    return model


if __name__ == '__main__':
    scene = build()
    check(scene)
    scene.write('/work/model.mpd')
    view(scene, '/work/preview.png', az=20, el=25, width=1600, height=1200)

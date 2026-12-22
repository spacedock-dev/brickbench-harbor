"""The Little Lord's Great Throne — a LEGO throne-room vignette."""
from brickagent import Assembly, ID, UP, at, spin, connectors, check, parts, view


class StudGrid:
    """Place upright masonry by an exact, indexed stud connection."""
    def __init__(self, assembly):
        self.a = assembly
        self.studs = {}

    @staticmethod
    def key(p):
        return tuple(round(float(v), 6) for v in p)

    def register(self, occurrence):
        for kind in ('stud', 'open'):
            for c in occurrence.connectors(kind):
                self.studs[self.key(c.at)] = c
        return occurrence

    def put(self, stem, x, z, bottom, color, turn=0):
        orientation = spin(UP, turn) if turn else ID
        h = connectors(stem, 'hole')[0]
        hp = orientation(h.at)
        # bottom is an elevation in plates, above the first foundation's top.
        origin = (20*x, -8*bottom-hp[1], 20*z)
        target = self.key(tuple(origin[i]+hp[i] for i in range(3)))
        if target not in self.studs:
            raise ValueError(f'No supporting stud for {stem} at {target}')
        child = self.a.attach(stem, to=self.studs[target], by=('hole', 0),
                              orient=orientation, color=color)
        return self.register(child)


def little_lord():
    lord = Assembly('The little lord')
    legs = lord.add('73200b-f2', color='black')
    torso = lord.attach('973p4e', to=legs.fixed[1], by=('fixed', 0), color='red')
    for stem, shoulder, angle in [('3818', 0, 230), ('3819', 1, 230)]:
        arm = lord.attach(stem, to=torso.hinge[shoulder], by=('hinge', 0),
                          yaw=angle, color='red')
        lord.attach('3820', to=arm.hinge[1], by=('hinge', 0), color='yellow')
    head = lord.attach('3626bp0d', to=torso.pin[0], by=('socket', 0),
                       orient=ID, color='yellow')
    lord.attach('90386', to=head.open[0], by=('tube', 0), orient=ID, color='red')
    return lord, legs.hole[2]


def build():
    scene = Assembly("The Little Lord's Great Throne")
    grid = StudGrid(scene)
    put = grid.put
    gold = 'pearl gold'
    stone = 'light bluish gray'
    dark = 'dark bluish gray'
    wood = 'reddish brown'
    crimson = 'dark red'

    # Four large plates, tied together by a staggered second layer.
    for x in (-4, 4):
        for z in (-8, 8):
            grid.register(scene.add('92438', pose=at(x=x, z=z) @ spin(UP, 90), color='black'))
    for x in (-6, 6):
        for z in (-12, -4, 4, 12):
            put('3035', x, z, 0, dark, 90)
    for z in range(-12, 13, 4):
        put('3035', 0, z, 0, dark)
    for z in (-15, 15):
        for x in (-2, 2):
            put('3020', x, z, 0, dark)

    # Stone floor, gold carpet edging, and a black perimeter.
    for side in (-1, 1):
        for z in (-12, -4):
            put('4162', side*7.5, z, 1, 'black', 90)
            put('4162', side*2.5, z, 1, gold, 90)
        for x in (4, 6):
            for z in range(-15, 0, 2):
                if x == 6 and z == -5:
                    continue  # The brazier has a studded foundation here.
                put('3068b', side*x, z, 1,
                    stone if ((z+15)//2 + x//2) % 2 == 0 else dark)
        for z in (4, 12):
            put('87079', side*7, z-2, 1, dark, 90)
            put('87079', side*7, z+2, 1, dark, 90)

    # The runner is sixteen studs long before it begins climbing.
    for z in range(-13, 0, 2):
        put('87079', 0, z, 1, 'red')
    put('3020', 0, -15, 1, crimson)
    for x in (-1.5, -.5, .5, 1.5):
        put('2412b', x, -15, 2, gold, 90)

    # Exactly three broad steps. The red runner covers their vertical faces.
    for step in range(3):
        front = 2*step
        bottom = 1 + 3*step
        for z in range(front+3, 16, 2):
            for x in (-3, 3):
                put('2456', x, z, bottom, stone)
        for x in (-5, -3, 3, 5):
            put('3003', x, front+1, bottom, stone)
        for x in (-1, 1):
            put('3022', x, front+1, bottom, crimson)
            face = put('99206', x, front+.5, bottom+1, crimson)
            put('3023b', x, front+1.5, bottom+2, crimson)
            scene.attach('3069b', to=face.open[0], by=('hole', 0),
                         orient=spin((1, 0, 0), 90), color='red')
        for x in (-5, -3, -1, 1, 3, 5):
            put('3068b', x, front+1, bottom+3,
                'red' if abs(x) == 1 else (gold if abs(x) == 5 else stone))

    # The upper landing, with exposed studs reserved for the throne's feet.
    for x in (-5, -3, -1, 1, 3, 5):
        for z in (7, 9, 11, 13, 15):
            if abs(x) in (3, 5) and z in (9, 13):
                continue
            put('3068b', x, z, 10, 'red' if abs(x)==1 and z==7 else dark)

    # Finish the narrow strips alongside the feet.
    for x in (-5.5, -2.5, 2.5, 5.5):
        for z in (9, 13):
            put('3069b', x, z, 10, dark, 90)

    # Four monumental feet and legs; a broad two-layer seat bridges them.
    for x in (-4, 4):
        for z in (9, 13):
            put('3003', x, z, 10, gold)
            put('3941', x, z, 13, wood)
            put('3941', x, z, 16, wood)
    seat = put('3033', 0, 11, 19, wood)
    cushion = put('3033', 0, 11, 20, crimson)

    # Smooth crimson seating, with two attachment studs at the front centre.
    for x in (-2, 2):
        for z in (9, 11):
            put('3068b', x, z, 21, crimson)
    put('3068b', 0, 11, 21, crimson)

    lord, seat_hole = little_lord()
    scene.attach(lord, to=cushion.stud.near((-10, -168, 170)),
                 by=seat_hole, orient=ID)

    # Oversized arms with gold medallions on their front ends.
    for x in (-4, 4):
        put('3020', x, 10, 21, gold, 90)
        put('3020', x, 10, 22, wood, 90)
        put('3020', x, 10, 23, wood, 90)
        arm_face = put('86876', x, 8.5, 24, wood)
        put('3021', x, 10.5, 24, wood, 90)
        put('3021', x, 10.5, 25, wood, 90)
        put('3021', x, 10.5, 26, wood, 90)
        put('3020', x, 10, 27, 'black', 90)
        put('87079', x, 10, 28, gold, 90)
        spacer = scene.attach('6141', to=arm_face.open[0], by=('tube', 0),
                              orient=spin((1, 0, 0), 90), color=gold)
        disc = scene.attach('4740', to=spacer.stud[0], by=('tube', 0),
                            orient=spin((1, 0, 0), 90), color=gold)
        scene.attach('98138', to=disc.open[0], by=('tube', 0),
                     orient=spin((1, 0, 0), 90), color=crimson)

    # A towering padded back, framed by segmented gold columns.
    crest_mount = None
    for row in range(10):
        bottom = 21 + row*3
        if row == 6:
            for x in (-2, 0, 2):
                f = put('86876', x, 12.5, bottom, crimson)
                put('3004', x, 13.5, bottom, crimson)
                if x == 0:
                    crest_mount = f
                else:
                    scene.attach('98138', to=f.open[0], by=('tube', 0),
                                 orient=spin((1, 0, 0), 90), color=gold)
        else:
            put('2456', 0, 13, bottom, crimson)
        for x in (-4, 4):
            if row in (0, 4, 8):
                for offset, ring in ((0, gold), (1, 'black'), (2, gold)):
                    put('4032a', x, 13, bottom+offset, ring)
            else:
                put('3941', x, 13, bottom, gold)

    # A gold rosette and ruby jewel high above the lord's head.
    crest_spacer = scene.attach('6141', to=crest_mount.open[0], by=('tube', 0),
                                orient=spin((1, 0, 0), 90), color=gold)
    crest = scene.attach('43898', to=crest_spacer.stud[0], by=('tube', 0),
                         orient=spin((1, 0, 0), 90), color=gold)
    scene.attach('98138', to=crest.open[0], by=('tube', 0),
                 orient=spin((1, 0, 0), 90), color='trans red')

    # A stepped crown silhouette and two pointed column finials.
    put('3832', 0, 13, 51, gold)  # plate 2x10
    put('2456', 0, 13, 52, crimson)
    for x, turn in ((-1.5, 270), (1.5, 90)):
        put('3039', x, 13, 55, gold, turn)
        put('3069b', x, 13, 58, gold, 90)
    put('3003', 0, 13, 55, gold)
    put('3043', 0, 13, 58, gold, 90)
    for x in (-4, 4):
        cone = put('3942b', x, 13, 52, gold)
        scene.attach('4589', to=cone.open[0], by=('tube', 0),
                            orient=ID, color=gold)

    # Two small warm braziers frame the approach, all anchored to the floor.
    for x in (-6, 6):
        put('4032a', x, -5, 1, gold)
        put('3941', x, -5, 2, wood)
        put('4032a', x, -5, 5, gold)
        bowl = put('3942b', x, -5, 6, 'black')
        scene.attach('6126a', to=bowl.open[0], by=('post', 0),
                     orient=spin((1, 0, 0), 90), color='trans orange')

    assert len(parts(scene)) <= 400
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png', az=25, el=23, width=1600, height=1200)

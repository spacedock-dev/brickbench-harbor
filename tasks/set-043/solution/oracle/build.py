"""A tabletop chain-reaction game: The Great Cheese Chase.

All dimensions below are in LDraw units.  The small construction helper
finds an exact stud connection at each authored position, then uses attach()
to do the actual seating.  The lifted cage and diver are MPD submodels.
"""
from brickagent import (
    Assembly, ID, UP, move, spin, connectors, measure, parts, check, view,
)


def key(p):
    return tuple(round(v, 6) for v in p)


class Builder:
    def __init__(self, model):
        self.model = model
        self.studs = {}
        self.deck_used = set()

    def register(self, item):
        for t in ("stud", "open"):
            for c in item.connectors(t):
                self.studs[key(c.at)] = c
        lo, hi = measure(item)
        # Reserve the footprints of objects actually seated on the board.
        if abs(hi[1]) < .01 and lo[1] < -1:
            for x in range(-470, 471, 20):
                for z in range(-310, 311, 20):
                    if lo[0]-9.99 < x < hi[0]+9.99 and lo[2]-9.99 < z < hi[2]+9.99:
                        self.deck_used.add((x, z))
        return item

    def put(self, stem, x, y, z, color, rot=ID, root=False):
        pose = move(x, y, z) @ rot
        if root:
            return self.register(self.model.add(stem, pose=pose, color=color))
        for subtype in ("hole", "tube"):
            for source in connectors(stem, subtype):
                target = self.studs.get(key(pose(source.at)))
                if target is None:
                    continue
                if key(pose.dir(source.axis)) != key(target.axis):
                    continue
                item = self.model.attach(stem, to=target, by=source, orient=rot, color=color)
                assert max(abs(a-b) for a, b in zip(item.pose.t, pose.t)) < 1e-6, (stem, item.pose, pose)
                return self.register(item)
        raise ValueError(f"No exact support for {stem} at {(x,y,z)}")

    def block(self, stem, x, z, bottom, color, rot=ID, root=False):
        return self.put(stem, x, bottom-measure(stem)[1][1], z, color, rot, root)

    def column(self, x, z, height, color="medium azure", small=False):
        brick, plate = ("3062b", "6141") if small else ("3941", "4032a")
        top = 0
        # Contrasting foot and collar give the support posts a toy-like finish.
        self.block(plate, x, z, top, "blue")
        top -= 8
        remaining = height-8
        for i in range(remaining//24):
            self.block(brick, x, z, top, color)
            top -= 24
        for _ in range((remaining % 24)//8):
            self.block(plate, x, z, top, color)
            top -= 8
        assert top == -height


def diver():
    fig = Assembly("Diver_ready_to_jump")
    hips = fig.add("3815b", color="blue")
    right = fig.attach("3816c", to=hips.hinge[0], by=("hinge", 0), color="blue")
    fig.attach("3817c", to=hips.hinge[1], by=("hinge", 0), color="blue")
    torso = fig.attach("973p5f", to=hips.fixed[1], by=("fixed", 0), color="blue")
    for stem, shoulder, angle in (("3818", 0, 245), ("3819", 1, 235)):
        arm = fig.attach(stem, to=torso.hinge[shoulder], by=("hinge", 0), yaw=angle, color="blue")
        fig.attach("3820", to=arm.hinge[1], by=("hinge", 0), color="yellow")
    head = fig.attach("3626bp01", to=torso.pin[0], by=("socket", 0), color="yellow")
    helmet = fig.attach("30124b", to=head.open[0], by=("tube", 0), color="white")
    fig.attach("30090b", to=helmet.hinge[0], by=("hinge", 0), color="trans light blue")
    return fig, right.hole[2]


def lifted_cage():
    cage = Assembly("Raised_cheese_trap")
    b = Builder(cage)
    # Open vertical bars and a genuinely open underside distinguish the
    # trap from a building. Staggered roof rails unite all four walls.
    for z in (-90, 90):
        b.put("4477", 0, 0, z, "yellow", root=True)
    for x in (-90, 90):
        b.put("3460", x, 0, 0, "yellow", spin(UP, 90), root=True)
    for x in (-90, 90):
        for z in (-90, 90):
            for level in range(3):
                b.block("3005", x, z, -24*level, "yellow")
    for z in (-90, 90):
        b.block("2583", 0, z, 0, "yellow")
    for x in (-90, 90):
        b.block("2583", x, 0, 0, "yellow", spin(UP, 90))
    for z in (-90, 90):
        b.block("4477", 0, z, -72, "yellow")
    for x in (-90, 90):
        b.block("3460", x, 0, -72, "yellow", spin(UP, 90))
        b.block("4477", x, 0, -80, "yellow", spin(UP, 90))
    for z in (-90, 90):
        b.block("3460", 0, z, -80, "yellow")
    b.block("3832", 0, 0, -88, "yellow")
    b.block("3832", 0, 0, -96, "yellow", spin(UP, 90))
    b.block("3003", 0, 0, -104, "yellow")
    b.put("50990b", 0, -136, 0, "yellow")
    b.block("3003", 0, 0, -136, "light bluish gray")
    stem = b.block("3003", 0, 0, -160, "light bluish gray")
    return cage, stem.stud[0]


def game_die():
    die = Assembly("Six_sided_game_die")
    b = Builder(die)
    b.put("64776", 0, 0, 0, "black", root=True)
    for number, pos, rot in (
        (5, (0, -30, 0), ID),
        (2, (0, 30, 0), spin((1,0,0), 180)),
        (1, (-30, 0, 0), spin((0,0,1), -90)),
        (6, (30, 0, 0), spin((0,0,1), 90)),
        (3, (0, 0, -30), spin((1,0,0), 90)),
        (4, (0, 0, 30), spin((1,0,0), -90)),
    ):
        b.put("3068bp9"+str(number), *pos, "white", rot)
    return die


def build():
    scene = Assembly("The_Great_Cheese_Chase")
    b = Builder(scene)

    # Six large deck modules, joined underneath by overlapping straps.
    for x in (-320, 0, 320):
        for z in (-160, 160):
            b.put("91405", x, 0, z, "bright light yellow", root=True)
    for x in (-160, 160):
        for z in (-200, 200):
            b.put("3034", x, 8, z, "dark azure", root=True)
    for x in (-360, 0, 360):
        b.put("3034", x, 8, 0, "dark azure", spin(UP, 90), root=True)

    # Broad yellow stairway. Each tread is two studs deep and four wide.
    for i in range(8):
        z = 120-40*i
        for level in range(i+1):
            b.block("3001", -400, z, -24*level, "yellow")
        b.block("3020", -400, z, -24*(i+1), "yellow")
        b.block("87079", -400, z, -24*(i+1)-8, "bright light orange")

    # Three serpentine runs: smooth orange lane, red raised guard rails,
    # blue cylindrical trestles, and curved drops at alternate ends.
    for z, height in ((-160, 192), (0, 176)):
        for x in (-320, -200, -80):
            b.column(x, z, height)
    b.column(-320, 160, 160)
    b.column(-260, 160, 160)

    for row, (z, floor) in enumerate(((-160, -200), (0, -184), (160, -168))):
        if row < 2:
            for x in (-280, -120):
                b.put("3035", x, floor, z, "red")
            # Seam-covering rails also join the two deck panels.
            for side in (-30, 30):
                for x in (-280, -120):
                    b.block("3460", x, z+side, floor, "red")
                b.block("3460", -200, z+side, floor-8, "red")
                for x in (-320, -80):
                    b.block("3710", x, z+side, floor-8, "red")
                for x in (-320, -240, -160, -80):
                    b.block("2431", x, z+side, floor-16, "red")
        else:
            b.put("3029", -240, floor, z, "red")
            for side in (-30, 30):
                for x in (-300, -180):
                    b.block("3666", x, z+side, floor, "red")
                    b.block("3666", x, z+side, floor-8, "red")
                    b.block("6636", x, z+side, floor-16, "red")
        # Two-stud-wide running surface, with the ball fastened at the end.
        for x in (range(-320, -79, 40) if row < 2 else range(-320, -159, 40)):
            if row == 2 and x == -160:
                b.block("3022", x, z, floor, "orange")
                b.block("18674", x, z, floor-8, "orange")
                ball = scene.attach("20401", to=b.studs[key((x, floor-16, z))], by=("tube", 0), color="light bluish gray")
                b.register(ball)
            else:
                b.block("3068b", x, z, floor, "orange")
        # End caps close the rear of each U turn, with an open exit at the tub.
        ends = (-50,) if row == 0 else ((-350, -50) if row == 1 else (-350,))
        for end_x in ends:
            for zz in (z-10, z+10):
                b.block("3024", end_x, zz, floor, "red")
                b.block("3024", end_x, zz, floor-8, "red")
                b.block("3070b", end_x, zz, floor-16, "red")
        if row == 0:
            b.block("3069b", -350, z, floor, "orange", spin(UP, 90))
        if row == 2:
            b.block("3069b", -130, z, floor, "orange", spin(UP, 90))

    for x, z, high in ((-80, -80, -208), (-320, 80, -192)):
        # The curved slopes have different underside levels at their ends.
        b.column(x, z-20, -high-24)
        for dx in (-30, 30):
            b.column(x+dx, z-30, -high-8, small=True)
        for dx in (-10, 10):
            b.put("61678", x+dx, high, z, "orange")
        for dx in (-30, 30):
            b.put("61678", x+dx, high-16, z, "red")

    # The unmistakable white bathtub, partly below the last ramp run.
    b.put("30018", -100, -56, 160, "white")
    b.block("2456", -100, 160, -8, "medium azure")
    b.put("3034", -100, -40, 160, "medium azure")
    for x in (-160, -120, -80, -40):
        b.block("3068b", x, 160, -40, "trans light blue")
    b.put("6936", -210, -64, 160, "light bluish gray", spin(UP, 90))

    # Springboard immediately beside the bath; exposed studs at the tip
    # secure the diver's feet while the remainder has a ribbed surface.
    b.block("3031", 40, 160, 0, "dark purple")
    b.block("3003", 40, 160, -8, "dark purple")
    b.block("3003", 40, 160, -32, "dark purple")
    b.block("3034", 100, 160, -56, "lime")
    b.block("3034", 100, 160, -64, "lime")
    for x in (30, 50, 70, 90, 110):
        b.block("2412b", x, 160, -72, "lime", spin(UP, 90))
    figure, foot = diver()
    scene.attach(figure, to=b.studs[key((150, -72, 150))],
                 by=foot, orient=spin(UP, 90))

    # An oversized open bucket, with a stepped rim and an arching handle.
    b.put("60474", 220, -8, 160, "green")
    for y in (-32, -56):
        for angle in (0, 90, 180, 270):
            rot = spin(UP, angle)
            dx, _, dz = rot((10, 0, -10))
            b.put("3063b", 220+dx, y, 160+dz, "lime", rot)
    b.put("11833", 220, -64, 160, "green")
    for z in (130, 190):
        for level in range(2):
            b.block("3005", 210, z, -64-24*level, "green")
    b.block("3710", 210, 160, -112, "green", spin(UP, 90))

    # The crane at the far end raises the open-bottom cage over its prey.
    b.block("3031", 300, -180, 0, "dark azure")
    top = -8
    for i in range(12):
        b.block("3941", 300, -180, top, "green")
        top -= 24
    arm = b.block("2445", 300, -60, -296, "yellow", spin(UP, 90))
    for z in (-120, 0):
        b.block("2456", 300, z, -304, "yellow", spin(UP, 90))
    b.block("2445", 300, -60, -328, "yellow", spin(UP, 90))
    cage, hanger = lifted_cage()
    scene.attach(cage, to=arm.hole.near((290, -296, 10)), by=hanger, orient=ID)

    # Tiny mouse under the raised bars and a spotted wedge of cheese.
    b.put("35757", 330, 0, 90, "light bluish gray", spin(UP, 90))
    b.block("3022", 380, 80, 0, "bright light orange")
    cheese = b.put("3039", 370, -32, 80, "yellow", spin(UP, 90))
    for stud in cheese.stud:
        scene.attach("98138", to=stud, by=("tube", 0), color="bright light orange")

    # Two little color-coded playing pawns on the perimeter route.
    for x, pawn_color in ((-380, "red"), (-300, "dark purple")):
        b.block("87580", x, 260, 0, pawn_color)
        b.block("3062b", x, 260, -8, pawn_color)
        b.block("20401", x, 260, -32, pawn_color)

    # Tiled game board. The route runs all the way around the perimeter,
    # with large colored squares and occasional printed direction arrows.
    route_colors = ["red", "dark azure", "lime", "orange", "medium lavender"]
    for x in range(-460, 461, 40):
        for z in range(-300, 301, 40):
            cells = [(x+dx, z+dz) for dx in (-10,10) for dz in (-10,10)]
            border = abs(x) == 460 or abs(z) == 300
            path = (z in (-260,260) and abs(x) <= 420) or (x in (-420,420) and abs(z) <= 260)
            color = "dark azure" if border else "bright light yellow"
            stem = "3068b"
            rot = ID
            if path:
                index = ((x+420)//40 if z == 260 else
                         21+(260-z)//40 if x == 420 else
                         34+(420-x)//40 if z == -260 else 55+(z+260)//40)
                color = route_colors[index % len(route_colors)]
                if index % 7 == 0:
                    stem = "3068bp18"
                    angle = -90 if z == 260 else (180 if x == 420 else (90 if z == -260 else 0))
                    rot = spin(UP, angle)
            free = [c for c in cells if c not in b.deck_used]
            if len(free) == 4:
                b.block(stem, x, z, 0, color, rot)
            else:
                for xx, zz in free:
                    b.block("3070b", xx, zz, 0, color)
    # The rubber-edged LEGO game die rests flat on the tiled playing field.
    die = game_die()
    scene.add(die, pose=move(100, -8-measure(die)[1][1], -120))
    assert 400 <= len(parts(scene)) <= 4000
    return scene


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
    view(model, "preview.png", az=185, el=32, width=1600, height=1000)
    view(model, "back.png", az=30, el=35, width=1600, height=1000)

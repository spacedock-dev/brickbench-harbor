"""Ochre diesel with a roof-mounted, articulated scrap claw.

Coordinates are LDraw units. The engine runs along X, with its face at -X.
All decorative panels and the boom are held by ordinary LEGO connections.
"""
from brickagent import (
    Assembly, ID, UP, Pose, move, spin, connectors, parts, check, view,
)

OCHRE = "dark tan"
GRAY = "light bluish gray"
DARK = "dark bluish gray"
FRONT = Pose((0, 1, 0, 0, 0, 1, 1, 0, 0))
BEAM = Pose((0, 0, -1, 1, 0, 0, 0, -1, 0))


class Builder:
    """Seat a part at a specified bottom plane, using an existing stud."""
    def __init__(self, assembly):
        self.a = assembly
        self.items = []

    def remember(self, item):
        self.items.append(item)
        return item

    def stud(self, pt):
        for item in reversed(self.items):
            for kind in ("stud", "open"):
                for c in getattr(item, kind):
                    if max(abs(a-b) for a,b in zip(c.at, pt)) < 1e-6:
                        return c
        raise ValueError(f"No stud at {pt}")

    def top(self, stem, x, z, bottom, color, orient=ID):
        kind = "hole" if len(connectors(stem, "hole")) else "tube"
        index, source = max(((i,c) for i,c in enumerate(connectors(stem,kind))
                             if c.axis == (0.0,1.0,0.0)), key=lambda p:p[1].at[1])
        offset = orient.dir(source.at)
        # The horizontal part's underside is at 'bottom'.
        origin = (x, bottom-offset[1], z)
        pt = tuple(a+b for a,b in zip(origin, offset))
        c = self.stud(pt)
        return self.remember(self.a.attach(stem, to=c,
            by=(kind, index), orient=orient, color=color))


def angry_face():
    face = Assembly("Angry gray face")
    b = Builder(face)
    plate = b.remember(face.add("3032", color=GRAY))
    # Round white eyes, with forward-facing black pupils.
    for x in (-40, 40):
        eye = b.top("18674", x, 0, 0, "white")
        face.attach("98138", to=eye.open[0], by=("tube", 0), color="black")
    # Raised, slanted eyebrows: the inner tips descend toward the nose.
    for x, angle in ((-30, 18), (30, -18)):
        anchor = b.top("6141", x, -30, 0, GRAY)
        face.attach("3069b", to=anchor.stud[0], by=("hole", 1),
                    orient=spin(UP, angle), color="black")
    b.top("3023", 0, 30, 0, "black")
    # A tight, barred snarl and substantial central nose.
    mouth = b.top("3023", 0, 30, -8, "black")
    face.attach("2412b", to=mouth.stud[0], by=("hole", 0), color="white")
    b.top("54200", -10, 10, 0, GRAY, spin(UP, 180))
    b.top("54200", 10, 10, 0, GRAY, spin(UP, 180))
    for x in (-50, -30, 30, 50):
        b.top("3070b", x, 30, 0, GRAY)
    for x in (-10, 10):
        b.top("3070b", x, -30, 0, GRAY)
    for x in (-50,50):
        b.top("3070b", x, -30, 0, GRAY)
    return face, plate.hole[9]


def engine_vent():
    vent = Assembly("Triple louver engine panel")
    b = Builder(vent)
    plate = b.remember(vent.add("3021", color=DARK))
    for x in (-20,0,20):
        b.top("2412b", x, 0, 0, "black", spin(UP,90))
    return vent, plate.hole[0], plate.hole[1]


def service_door(reverse=False):
    door = Assembly("Cab access door right" if reverse else "Cab access door left")
    b = Builder(door)
    plate = b.remember(door.add("3020", color="black"))
    sign = -1 if reverse else 1
    b.top("3068b", -20*sign, 0, 0, OCHRE)
    handle = b.top("87580", 20*sign, 0, 0, OCHRE)
    door.attach("98138", to=handle.open[0], by=("tube",0), color="black")
    return door, plate.hole[4 if reverse else 2]


def build():
    model = Assembly("Ochre diesel and roof claw")
    b = Builder(model)
    # Two staggered plate courses tie the 28 x 8-stud chassis together.
    bases = []
    for z in (-40, 40):
        for x, stem in ((-160, "3029"), (80, "3029"), (240, "3031")):
            p = b.remember(model.add(stem, pose=move(x, 0, z), color="black"))
            bases.append(p)
    for z in (-60, -20, 20, 60):
        b.top("4282", -120, z, 0, "black")
        b.top("2445", 160, z, 0, "black")

    # Four conventional buffers hang from the chassis' underside.
    for x, orientation in ((-270,spin(UP,-90)),(270,spin(UP,90))):
        for z in (-50,50):
            base = next(p for p in bases if any(c.at == (x,8.0,z) for c in p.hole))
            model.attach("3488", to=base.hole.near((x,8,z)), by=("stud",0),
                         orient=orientation, color="black")

    # Six axle stations, with paired supports and genuine flanged train wheels.
    for x in (-200, -120, -40, 40, 120, 200):
        holders = []
        for z in (-50, 50):
            base = next(p for p in bases if any(
                abs(c.at[0]-(x-10)) < 1e-6 and abs(c.at[2]-z) < 1e-6
                for c in p.hole))
            c = base.hole.near((x-10, 8, z))
            support = model.attach("3004", to=c, by=("stud", 0), orient=ID,
                                   color="black")
            holder = model.attach("32064b", to=support.hole[0],
                                  by=("open", 0), orient=ID, color="black")
            holders.append(holder)
        axle = model.attach("3707", to=holders[0].cross[0], by=("axle", 0),
                            orient=spin(UP, 90), slide=-50, color="black")
        for s, orientation in ((68.25, ID), (-68.25, spin(UP, 180))):
            model.attach("55423", to=axle.axle[0], by=("cross", 0),
                         orient=orientation, slide=s, color="black")

    front_holders = {}
    side_holders = {}
    # Hollow body, staggered ochre wall courses; the end walls brace the shell.
    for course in range(6):
        bottom = -8-24*course
        for z in (-70, 70):
            # Front cab and middle engine-room panels receive side studs.
            for start, length in ((-260, 8), (-100, 8), (60, 8), (220, 2)):
                selected = []
                if course == 5 and start == -260:
                    selected = [-230, -210]
                if course == 1 and start == -260:
                    selected = [-230]
                if course == 3:
                    selected = [v for v in (-90, 70, 170) if start < v < start+length*20]
                if not selected:
                    stem = {8:"3008", 2:"3004"}[length]
                    b.top(stem, start+10*length, z, bottom, OCHRE)
                else:
                    for x in range(start+10, start+length*20, 20):
                        if x in selected:
                            orientation = ID if z < 0 else spin(UP, 180)
                            p = b.top("87087", x, z, bottom, OCHRE, orientation)
                            side_holders[(course,x,z)] = p
                        else:
                            b.top("3005", x, z, bottom, OCHRE)
        for x in (-270, 270):
            if x == -270 and course in (2,5):
                for z in range(-70,80,20):
                    p = b.top("87087", x, z, bottom, OCHRE, spin(UP,-90))
                    front_holders[(course,z)] = p
            elif x == 270 and course in (1,3):
                for z in range(-70,80,20):
                    if z in ((-50,50) if course == 1 else (30,)):
                        p = b.top("87087", x, z, bottom, OCHRE, spin(UP,90))
                        front_holders[(course,z,"rear")] = p
                    else:
                        b.top("3005", x, z, bottom, OCHRE)
            else:
                b.top("3008", x, 0, bottom, OCHRE, spin(UP,90))

    # The gray face sits below two separate blue cab windows.
    face, mounting = angry_face()
    model.attach(face, to=front_holders[(2,-10)].open[0], by=mounting,
                 orient=FRONT)
    for z in (-50,30):
        window = model.attach("3022", to=front_holders[(5,z)].open[0],
                              by=("hole",0), orient=FRONT, color="black")
        model.attach("3068b", to=window.stud[0], by=("hole",0),
                     orient=FRONT, color="trans light blue")
    for z in (-70,70):
        model.attach("6141", to=front_holders[(2,z)].open[0], by=("tube",0),
                     orient=FRONT, color="trans yellow")
        model.attach("3070b", to=front_holders[(5,z)].open[0], by=("hole",0),
                     orient=FRONT, color=OCHRE)

    # Side cab glass and three inset engine-room grilles on either flank.
    vent, vent_mount, vent_mount_reverse = engine_vent()
    for z in (-70,70):
        outward = spin((1,0,0),90 if z < 0 else -90)
        window = model.attach("3022", to=side_holders[(5,-230,z)].open[0],
                              by=("hole",1 if z < 0 else 0), orient=outward, color="black")
        model.attach("3068b", to=window.stud[0], by=("hole",0),
                     orient=outward, color="trans light blue")
        door, door_mount = service_door(reverse=z > 0)
        model.attach(door, to=side_holders[(1,-230,z)].open[0], by=door_mount,
                     orient=outward @ spin(UP,90))
        for x in (-90,70,170):
            h = side_holders[(3,x,z)]
            model.attach(vent, to=h.open[0],
                         by=vent_mount_reverse if z < 0 else vent_mount, orient=outward)

    rear = spin(UP,180) @ FRONT
    rear_panel = Assembly("Rear cooling louver")
    rb = Builder(rear_panel)
    rear_plate = rb.remember(rear_panel.add("3020", color=DARK))
    for x in (-30,-10,10,30):
        rb.top("2412b", x, 0, 0, "black", spin(UP,90))
    model.attach(rear_panel, to=front_holders[(3,30,"rear")].open[0],
                 by=rear_plate.hole[0], orient=rear)
    for z in (-50,50):
        model.attach("6141", to=front_holders[(1,z,"rear")].open[0],
                     by=("tube",0), orient=rear, color="trans red")

    # Dark roof with ochre edging, cooling grilles, and rear exhaust.
    for x, stem in ((-200,"41539"),(-40,"41539"),(120,"41539"),(240,"3035")):
        orientation = spin(UP,90) if stem == "3035" else ID
        b.top(stem, x, 0, -152, DARK, orientation)
    for z in (-70,70):
        for x in (-200,-40,120,240):
            b.top("2431" if x == 240 else "4162", x, z, -160, OCHRE)
    for x in (80,120,160,200):
        for z in (-30,-10,10,30):
            b.top("2412b", x, z, -160, "black")
    for x in (-200,-120):
        for z in (-30,-10,10,30):
            b.top("2431", x, z, -160, DARK)
    for z in (-40,0,40):
        b.top("15068", -260, z, -160, DARK, spin(UP,-90))

    # Strong roof plinth and transverse friction-pin bearing.
    b.top("3031", -20, 0, -160, "black")
    b.top("3001", -20, 0, -168, DARK)
    b.top("3001", -20, 0, -192, DARK)
    bearings = []
    for z in (-10,10):
        bearings.append(b.top("3700", -20, z, -216, DARK))

    # A paired, pinned boom. Each link is a solid liftarm; black friction pins
    # hold the chosen elbow angles. It carries the claw without a hanging line.
    first_links = []
    second_links = []
    for side, bearing in zip((-1,1), bearings):
        pin_orientation = spin(UP,-90 if side < 0 else 90)
        pin = model.attach("2780", to=bearing.socket[0], by=("pin",0),
                           orient=pin_orientation, color="black")
        first = model.attach("40490", to=pin.pin[1], by=("socket",0),
                             orient=spin((0,0,1),60) @ BEAM, color=GRAY)
        first_links.append(first)
        elbow = model.attach("2780", to=first.socket[-1], by=("pin",0),
                             orient=pin_orientation, color="black")
        second = model.attach("32525", to=elbow.pin[1], by=("socket",0),
                              orient=spin((0,0,1),-15) @ BEAM, color=GRAY)
        second_links.append(second)
    tip = second_links[0].socket[-1]
    axle = model.attach("3707", to=tip, by=("axle",0),
                        orient=spin(UP,90), slide=-tip.at[2], color="black")
    for slide in (-70,70):
        model.attach("32123a", to=axle.axle[0], by=("cross",0),
                     orient=ID, slide=slide, color=DARK)
    wrist = model.attach("32039", to=axle.axle[0], by=("cross",0),
                         orient=spin(UP,90), color=DARK)
    wrist_axle = model.attach("4519", to=wrist.cross[1], by=("axle",0),
                              orient=ID, slide=-32, color="black")
    for slide, angle in ((-5,-50),(9,50)):
        roll = spin((1,0,0),angle)
        claw_frame = Pose((0,1,0, 0,0,-1, -1,0,0))
        carrier = model.attach("32449", to=wrist_axle.axle[0], by=("socket",1),
                               orient=roll @ claw_frame, slide=slide, color=DARK)
        model.attach("15362", to=carrier.cross[0], by=("axle",0),
                     orient=roll @ claw_frame, slide=12, color=GRAY)

    # Present the face to BrickAgent's default three-quarter camera.
    display = Assembly("Ochre claw diesel")
    display.add(model, pose=spin(UP,165))
    return display


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("/work/model.mpd")
    view(model, "/work/preview.png", az=30, el=22)

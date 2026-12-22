"""OVERQUALIFIED — a sculptural, brick-built office vignette.

Stud-grid coordinates use X across the cubicle and Z toward its back.
Heights are in plates above the carpet. All seated grid pieces are attached
through a matching connector, including the floor that bridges the base plates.
"""
from pathlib import Path
from brickagent import Assembly, ID, UP, check, connectors, move, spin, view


class Builder:
    def __init__(self):
        self.model = Assembly("Overqualified - a very small cubicle")
        self.studs = {}

    @staticmethod
    def key(point):
        return tuple(round(v, 4) for v in point)

    def remember(self, occurrence):
        for kind in ("stud", "open"):
            for connector in occurrence.connectors(kind):
                self.studs[self.key(connector.at)] = connector
        return occurrence

    def put(self, stem, x, z, h, color, turn=0, root=False):
        rotation = spin(UP, turn) if turn else ID
        pose = move(x * 20, -h * 8, z * 20) @ rotation
        if not root:
            for i, hole in enumerate(connectors(stem, "hole")):
                point = pose(hole.at)
                target = self.studs.get(self.key(point))
                if target is not None and abs(target.axis[1]) > .99:
                    item = self.model.attach(stem, to=target, by=("hole", i),
                                             orient=rotation, color=color)
                    assert max(abs(a-b) for a,b in zip(item.pose.t, pose.t)) < .001
                    return self.remember(item)
            raise ValueError(f"No support for {stem} at {(x,z,h)}")
        return self.remember(self.model.add(stem, pose=pose, color=color))

    def front(self, stem, holder, color, index=0, by=("hole", 0), orientation=None):
        options = {} if orientation is None else {"orient": orientation}
        return self.remember(self.model.attach(stem, to=holder.open[index], by=by,
                                              color=color, **options))


def build():
    b = Builder()
    p = b.put
    # A dark plinth, with a second layer tying the three base plates together.
    p("91405", 7.5, 7.5, -1, "dark bluish gray", root=True)
    for z in (3.5, 11.5):
        p("3035", 17.5, z, -1, "dark bluish gray", 90, root=True)
    for z in (1.5, 5.5, 9.5, 13.5):
        for x in (1.5, 5.5, 9.5):
            p("3031", x, z, 0, "dark tan")
        p("3035", 15.5, z, 0, "dark tan")
    # The exposed carpet and the thin plinth edge have deliberately quiet colors.
    for x in (1.5, 5.5, 9.5, 13.5, 17.5):
        p("2431", x, 0, 1, "dark bluish gray")
        p("2431", x, 15, 1, "dark bluish gray")
    for x in (0, 19):
        for z in (2.5, 6.5, 10.5):
            p("2431", x, z, 1, "dark bluish gray", 90)
        p("3069b", x, 13.5, 1, "dark bluish gray", 90)
    for x in (5.5, 9.5, 13.5):
        p("87079", x, 1.5, 1, "dark tan")

    # U-shaped low cubicle partitions, leaving the front open for the knees.
    for h in range(3, 22, 3):
        shade = "dark bluish gray" if h == 3 else "light bluish gray"
        p("3008", 4.5, 14, h, shade)
        p("3008", 12.5, 14, h, shade)
        if h <= 15:
            p("3009", 1, 6.5, h, shade, 90)  # low front wing exposes the bent knee
        p("3010", 1, 11.5, h, shade, 90)  # Z 10..13
        p("3008", 18, 6.5, h, shade, 90)  # right: Z 3..10
        p("3622", 18, 12, h, shade, 90)
        p("3005", 17, 14, h, shade)
        p("3005", 18, 14, h, shade)
    for x in (2.5, 6.5, 10.5, 14.5):
        p("2431", x, 14, 22, "dark bluish gray")
    p("3069b", 17.5, 14, 22, "dark bluish gray")
    p("2431", 1, 5.5, 16, "dark bluish gray", 90)
    p("3069b", 1, 8.5, 16, "dark bluish gray", 90)
    p("2431", 1, 11.5, 22, "dark bluish gray", 90)
    for z in (4.5, 8.5):
        p("2431", 18, z, 22, "dark bluish gray", 90)

    p("3069b",18,11.5,22,"dark bluish gray",90)
    p("3070b",18,13,22,"dark bluish gray")

    # Oversized structural pier, almost touching both desk and partition.
    p("3031", 15.5, 9.5, 1, "dark bluish gray")
    for h in range(4, 59, 3):
        if ((h-4)//3) % 2:
            for x in (14.5, 16.5):
                p("3001", x, 9.5, h, "light bluish gray", 90)
        else:
            for z in (8.5, 10.5):
                p("3001", 15.5, z, h, "light bluish gray")
    p("3031", 15.5, 9.5, 59, "dark bluish gray")
    for x in (14.5, 16.5):
        for z in (8.5, 10.5):
            p("3068b", x, z, 60, "light bluish gray")

    # Compact wooden desk: narrow drawer pedestal and one thin right support.
    for h in (3,6,9,12,15,18):
        for z in (3.5,5.5):
            if z == 3.5 and h in (6,12):
                drawer = p("11211",2.5,3,h,"dark tan")
                p("3004",2.5,4,h,"dark tan")
                b.front("2412b",drawer,"dark bluish gray")
            else:
                p("3003", 2.5, z, h, "dark tan")
        p("3010", 12, 4.5, h, "dark bluish gray",90)
    p("3020", 2.5,4.5,19,"dark tan",90)
    p("3710",12,4.5,19,"dark bluish gray",90)
    # Front apron sits ahead of the legs, so both bent knees remain visible.
    p("3008",7.5,3,19,"dark tan",root=True)
    p("3035",5.5,4.5,20,"tan")
    p("3020",10.5,4.5,20,"tan",90)
    p("3710",12,4.5,20,"tan",90)
    for x in (3.5,7.5):
        p("2431",x,3,21,"tan")
    p("3069b",10.5,3,21,"tan")

    # The office chair is largely swallowed by its occupant.
    for h in (3, 6, 9, 12, 15):
        p("3003", 7.5, 11.5, h, "black")
    p("3032", 7.5, 10.5, 16, "black")
    # Two great black shoes and bent, separated trouser legs.
    for x in (5, 9):
        p("3021", x, 3.5, 1, "black")
        p("3021", x, 5.5, 1, "black")  # three studs wide, four deep
        p("3002", x, 5.5, 4, "black")
        # Low sloping toes; the studded heels carry the trouser shins.
        p("3039", x-.5, 4, 4, "black")
        p("3040b", x+1, 4, 4, "black")
        for h in (7, 10, 13, 16):
            p("3002", x, 6.5, h, "dark blue")
        # Knee and thigh extend back horizontally into the seated pelvis.
        for z in (6.5, 8.5, 10.5):
            p("3002", x, z, 19, "dark blue")
    for z in (9.5, 11.5):
        p("3001", 5.5, z, 22, "dark blue")
        p("3002", 9, z, 22, "dark blue")

    # White shirt. The broader upper chest and separately built arms are tied
    # together by a full shoulder yoke, rather than merely touching at the sides.
    tie_holder = None
    collar_holders = []
    for h in (25, 28, 31, 34, 37):
        for z in (9.5, 11.5):
            p("3001", 5.5, z, h, "white")
            p("3002", 9, z, h, "white")
    # Replace the otherwise plain front row with the tie and collar connectors.
    # These front bricks are one stud in front of the main torso.
    for h in (25, 28, 31, 34, 37):
        for x in range(4, 11):
            stem = "87087" if (x == 7 and h in (34, 37)) or (x in (6,8) and h == 37) else "3005"
            item = p(stem, x, 8, h, "white", root=True)
            if x == 7 and h == 34:
                tie_holder = item
            if h == 37 and x in (6,7,8):
                collar_holders.append((x,item))
    # Arms and forward-reaching forearms, crowded against the partitions.
    for x in (2.5, 11.5):
        p("3795", x, 6.5, 21, "white", 90)  # reaches over the desktop
        p("3001", x, 7.5, 24, "white", 90)
        p("3003", x, 4.5, 24, "light nougat")
        for z in (9.5,11.5):
            p("3022", x, z, 25, "white", root=(z == 11.5))
        for h in (28, 31, 34, 37):
            for z in (9.5, 11.5):
                p("3003", x, z, h, "white")
        p("15068", x, 4.5, 24, "light nougat")
    # A continuous yoke bridges the chest skin, torso, and both sleeves.
    for z in (8.5, 10.5):
        p("3034", 5.5, z, 38, "white")
        p("3021", 11, z, 38, "white")
    for x in (2.5, 11.5):
        for z in (9.5, 11.5):
            p("15068", x, z, 38, "white", 90 if x < 7 else 270)
    for z in (8.5,10.5):
        for x in (4.5,9.5):
            p("3068b",x,z,39,"white")
    p("26603",7,8.5,39,"white")
    vertical = spin((0,0,1),90) @ spin((1,0,0),90)
    b.front("2431", tie_holder, "black", by=("hole",0), orientation=vertical)
    for x,item in collar_holders:
        b.front("3070b" if x == 7 else "54200", item, "black" if x == 7 else "white")

    # Neck, squared jaw, light-nougat face, and swept blond hair.
    p("3002", 7, 10.5, 41, "light nougat")
    for z in (9.5, 11.5):
        p("3021", 7, z, 42, "light nougat")
    face = {}
    for h in (45, 48, 51):
        for x in range(5,10):
            face_stem = "3005" if h == 45 and x in (6,8) else "87087"
            face[x,h] = p(face_stem, x, 9, h, "light nougat", root=(h == 45 and x in (5,9)))
        for z in (10.5, 12.5):
            if h == 48 and z == 10.5:
                p("3002",7,z,h,"light nougat")
                ear_left = p("87087",5,11,h,"light nougat",270)
                ear_right = p("87087",9,11,h,"light nougat",90)
                p("3005",5,10,h,"light nougat")
                p("3005",9,10,h,"light nougat")
                for ear in (ear_left,ear_right):
                    b.front("98138",ear,"light nougat",by=("tube",0))
            elif z == 12.5:
                p("3010",6.5,12,h,"light nougat")
                p("3005",9,12,h,"light nougat",root=(h == 45))
            else:
                p("3001", 6.5, z, h, "light nougat")
                p("3004", 9, z, h, "light nougat", 90, root=(h == 45))
    # Half-closed printed eyes make his expression patient and mildly defeated.
    for x in (6,8):
        b.front("98138p0b", face[x,48], "white", by=("tube",0))
    b.front("3024", face[7,48], "light nougat")
    b.front("3069bp69", face[7,45], "light nougat", by=("hole",1))
    for x in (5,9):
        b.front("3070b", face[x,45], "light nougat")
    for x in (5,9):
        b.front("3070b", face[x,48], "light nougat")
    for x in range(5,10):
        b.front("3070b", face[x,51], "light nougat" if x in (7,8) else "bright light yellow")
    for z in (9.5,11.5):
        p("3022", 5.5, z, 52, "bright light yellow")
        p("3021", 8, z, 52, "bright light yellow")
    for z in (9.5,11.5):
        for x in (5.5,7.5):
            p("15068", x, z, 52, "bright light yellow")
        p("11477", 9, z, 52, "bright light yellow")

    # Monitor: little black pedestal, two side studs, printed screen facing out.
    p("3022",6.5,5.5,21,"black")
    p("3004",6.5,6,24,"black")
    monitor = p("11211",6.5,6,27,"black")
    b.front("3068bp7d",monitor,"black",by=("hole",2))
    p("3069bpcc",6.5,4,21,"light bluish gray")
    # Paper towers with subtle pale-gray edges and smooth white top sheets.
    for x,z,count in ((9.5,4.5,4),(9.5,6,6),(4.5,6,3)):
        stem = "3022" if z == 4.5 else "3023"
        for k in range(count):
            p(stem,x,z,21+k,"white" if k%2 == 0 else "light bluish gray")
        p("3068b" if z == 4.5 else "3069bp01",x,z,21+count,"white")
    p("3070b",8,4,21,"light bluish gray")  # mouse
    return b.model


if __name__ == "__main__":
    model = build()
    check(model)
    model.write(Path(__file__).with_name("model.mpd"))
    view(model, Path(__file__).with_name("preview.png"), az=325, el=22)

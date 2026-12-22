"""Cascade Cottage — a cliffside cottage and its waterside stair.
Coordinates are LDraw units, with elevations measured upward from the base.
All studded placements use real BrickNet mating connectors.
"""
from collections import Counter
from pathlib import Path
import numpy as np
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, catalog, check, view


class Builder:
    def __init__(self):
        self.model = Assembly('Cascade Cottage')
        self.studs = {}
        self.used = Counter()

    def register(self, obj):
        for typ in ('stud', 'open'):
            for c in obj.connectors(typ):
                key = tuple(round(a, 6) for a in c.at)
                self.studs.setdefault(key, []).append(c)
        return obj

    def put(self, stem, color, x, z, y, turn=0):
        """Place the lowest-X/Z underside stud at grid (x,z), origin at y.
        Rotations are quarter turns around the native upward axis.
        """
        self.used[stem, color] += 1
        available = catalog.stock()[stem][color]
        assert available is None or self.used[stem,color] <= available, (stem,color,self.used[stem,color],available)
        rot = spin(UP, turn) if turn else ID
        holes = [c for c in connectors(stem) if c.type in ('hole','tube','post') and np.allclose(c.axis, (0,1,0))]
        rotated = [(c, np.array(rot.matrix)[:3,:3] @ c.at) for c in holes]
        xmin = min(p[0] for c,p in rotated)
        zmin = min(p[2] for c,p in rotated)
        pos = ((x-7.5)*20-xmin, y, (z-7.5)*20-zmin)
        desired = move(*pos) @ rot
        for c, p in rotated:
            key = tuple(round(a+b,6) for a,b in zip(pos,p))
            for target in self.studs.get(key, []):
                if compatible(target,c):
                    obj = self.model.attach(stem, color=color, to=target, by=c, orient=rot)
                    assert np.allclose(obj.pose.matrix, desired.matrix), (stem, obj.pose,desired)
                    return self.register(obj)
        obj = self.model.add(stem,color=color,pose=desired)
        return self.register(obj)


def build():
    b = Builder()
    p = b.put
    base = b.model.add('91405', color='bright green')
    b.used['91405','bright green'] += 1
    b.register(base)

    # Pool: an L-shaped expanse of blue, tucked beneath the balcony.
    p('3031','blue', 8,12,-8)
    p('3031','blue', 4,8,-8)
    for z in (12,13,14,15):
        p('3710','blue',12,z,-8)
    p('3031','blue', 12,8,-8)
    p('3020','medium azure', 8,10,-8)
    p('3020','medium azure', 4,14,-8)
    p('3020','medium azure', 8,8,-8)

    # Four keyed buttresses carry the rock shelf. Black is recessed bedrock.
    for x,z in ((0,1),(6,1),(3,3),(9,3)):
        p('3002','black',x,z,-24)
        p('3002','black',x,z,-48)
        p('3245c','light bluish gray',x,z+1,-96)
        p('3245c','light bluish gray',x,z+1,-144)

    # Broad SNOT stone faces close the rear of the cliff's structural core.
    rear_face = spin((1,0,0),90) @ spin(UP,-90)
    for x in (0,2,6,8):
        anchor = p('4070','green',x,1,-72)
        b.model.attach('87079',color='light bluish gray',to=anchor.open[0],by=('hole',6),orient=rear_face)

    # Rounded rear outcrop interrupts the tall stone faces.
    for y in (-24,-48,-72):
        p('85080','light bluish gray',4,0,y)
    p('3003','dark tan',4,0,-96)
    p('6091','tan',5,0,-128)
    p('6091','tan',4,0,-128)

    # Jagged, interlocking strata across the exposed cliff, rather than a flat wall.
    p('3001','dark bluish gray',3,6,-24)
    p('3001','dark tan',7,6,-24)
    p('3001','light bluish gray',3,6,-48)
    p('3003','dark tan',7,6,-48)
    p('3003','dark tan',9,6,-48)
    p('3003','medium nougat',6,6,-72)
    for x in (4,5):
        mount = p('47905','black',x,7,-72)
        b.model.attach('3040b',color='medium nougat',to=mount.open[1],by=('hole',0),orient=spin((1,0,0),-90))
    for x in (8,9):
        mount = p('47905','black',x,7,-72)
        b.model.attach('3040b',color='tan',to=mount.open[1],by=('hole',0),orient=spin((1,0,0),-90))
    p('3004','dark bluish gray',10,6,-72)
    p('3001','light bluish gray',4,6,-96)
    p('3001','dark bluish gray',8,6,-96)
    for x in (4,6,8,10):
        p('3660b','reddish brown',x,6,-120,180)
    # The top edge projects outward on inverted rock slopes.
    for x in (4,6,8,10):
        p('3676','dark bluish gray',x,6,-144,180)
    p('85984','green',3,7,-144)
    p('85984','green',9,7,-144)

    # A broad rocky shelf, mossy turf, and the house's continuous foundation.
    p('3029','dark bluish gray',0,2,-152)
    p('3028','bright green',0,0,-160)

    # Narrow stair, hewn down the left flank in six distinct rises.
    p('3001','light bluish gray',0,6,-24,90)
    p('3003','dark tan',0,10,-24)
    p('3001','dark tan',0,6,-48,90)
    p('3004','light bluish gray',0,10,-48)
    p('3001','dark bluish gray',0,6,-72,90)
    p('3002','reddish brown',0,6,-96,90)
    p('3003','medium nougat',0,6,-120)
    p('3004','light bluish gray',0,6,-144)
    for z,y in ((6,-152),(7,-128),(8,-104),(9,-80)):
        p('3023b','tan',0,z,y)
    for z,y in ((10,-56),(11,-32)):
        p('3069b','white',0,z,y)
    # Small landing beside the water, and a worn path to its edge.
    p('3020','tan',0,12,-8)
    p('3068b','dark tan',0,12,-16)
    p('3068b','dark tan',2,12,-16)
    p('3022','tan',2,14,-8)
    p('3068b','dark tan',2,14,-16)

    # Structural balcony joists cross the ledge; the wood deck projects six studs.
    p('3034','light bluish gray',5,2,-168,90)
    p('3034','light bluish gray',7,2,-168,90)
    p('3795','reddish brown',5,6,-176,90)
    p('3795','reddish brown',7,6,-176,90)
    p('15332','white',5,11,-224)
    p('15332','white',8,7,-224,90)
    # The open left edge gives access to the cliff stair via the turf terrace.

    p('3032','yellow',1,0,-168,90)

    # Cottage: eight studs wide and four deep, with a balcony door and real windows.
    def hp(stem, color, x, z, y, turn=0):
        return p(stem, color, x, z, y-8, turn)
    door = hp('60596','black',5,5,-304)
    b.model.attach('60623',color='yellow',to=door.hinge[0],by=('hinge',0),orient=ID)
    hp('3010','bright light yellow',1,5,-184)
    hp('3010','bright light yellow',1,5,-208)
    hp('3023b','orange',2,5,-216)
    front_window = hp('30044','reddish brown',2,5,-280)
    b.model.attach('30046',color='black',to=front_window.hinge[0],by=('hinge',0),orient=ID)
    for x in (1,4):
        for y in (-232,-256,-280):
            hp('3005','medium nougat',x,5,y)
    hp('3010','bright light yellow',1,5,-304)

    for x in (1,8):
        hp('3004','bright light yellow',x,3,-184,90)
        hp('3004','bright light yellow',x,3,-208,90)
        hp('60592','white',x,3,-256,90)
        hp('3004','bright light yellow',x,3,-280,90)
        hp('3004','bright light yellow',x,3,-304,90)

    # Rear wall has another lattice window and cream masonry around it.
    for y in (-184,-208):
        hp('3010','bright light yellow',1,2,y)
        hp('3010','bright light yellow',5,2,y)
    hp('3023b','orange',3,2,-216)
    rear_window = hp('30044','reddish brown',3,2,-280,180)
    b.model.attach('30046',color='black',to=rear_window.hinge[0],by=('hinge',0),orient=spin(UP,180))
    for y in (-232,-256,-280):
        hp('3004','medium nougat',1,2,y)
        hp('3010','reddish brown',5,2,y)
    hp('3010','bright light yellow',1,2,-304)
    hp('3010','reddish brown',5,2,-304)

    # Paired stepped roof slopes form a symmetric plum gable with generous eaves.
    hp('3003','yellow',1,3,-328)
    hp('3003','yellow',7,3,-328)
    for x in (1,5):
        hp('3037','magenta',x,1,-328)
        hp('3037','magenta',x,5,-328,180)
    for x in (1,3,5,7):
        hp('3039','magenta',x,2,-352)
        hp('3039','magenta',x,4,-352,180)
    hp('2456','dark red',2,3,-376)
    hp('3004','dark red',1,3,-376,90)
    hp('3004','dark red',8,3,-376,90)

    # Stone chimney, with a projecting coping tile.
    hp('3004','light bluish gray',6,3,-400)
    hp('3004','light bluish gray',6,3,-424)
    hp('2431','light bluish gray',5,3,-432)

    # Waterfall, six bricks high. Clear stacked panels show the falling sheet.
    p('3023b','dark azure',12,7,-8)
    for y in (-32,-56,-80,-104,-128,-152):
        p('3004','dark azure',12,7,y)
    p('87544','trans clear',12,8,-80)
    p('87544','trans clear',12,8,-152)
    lip = p('99206','light bluish gray',12,7,-168,180)
    sheet_orientation = spin((1,0,0),-90) @ spin(UP,90)
    for connector in lip.open:
        sheet = b.model.attach('3666', color='medium azure',to=connector,by=('hole',0),orient=sheet_orientation)
        b.model.attach('93273', color='medium azure',to=sheet.stud[0],by=('hole',2),orient=spin((1,0,0),-90))
    p('50950','medium azure',12,7,-192)
    p('50950','medium azure',13,7,-192)
    p('3020','medium azure',12,5,-152)
    # Foam and spreading current at the foot of the waterfall.
    p('3039','trans clear',12,9,-32,180)
    p('3039','trans clear',14,10,-32,180)
    p('3040b','white',12,11,-32,180)
    p('3040b','white',13,11,-32,180)
    p('93273','medium azure',8,13,-8,90)
    p('93273','medium azure',12,14,-8,90)
    p('3460','medium azure',8,15,-16)

    p('14769','dark bluish gray',4,14,-16)

    # Rocky stream bank and moss pockets soften the rectangular base.
    p('3003','medium nougat',14,6,-24)
    p('3004','light bluish gray',14,6,-48)
    p('3004','dark bluish gray',14,7,-48)
    p('3004','light bluish gray',14,6,-72)
    p('3660b','tan',14,6,-96,180)
    p('3004','dark green',14,6,-120)
    p('3040b','green',14,6,-144,180)
    p('3040b','green',15,6,-144,180)
    p('85080','light bluish gray',5,12,-24)
    p('3040b','tan',5,12,-48,180)
    p('3040b','tan',6,12,-48,180)

    # Flowers on the landing and the turf terrace.
    for x,z,y in ((3,10,-24),(10,2,-184),(10,4,-184)):
        leaf = p('4727','bright green',x,z,y)
        b.model.attach('33291',color='bright light orange',to=leaf.open[0],by=('tube',0),orient=ID)
    # Inventory and geometry are checked by the caller (and at export below).
    scene = Assembly('Cascade Cottage — waterfall house')
    scene.add(b.model, pose=spin(UP,180))
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=30, el=27)

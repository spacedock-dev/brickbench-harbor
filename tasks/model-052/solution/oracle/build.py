"""A microscale pink skyscraper with a wrench-shaped research laboratory."""
from pathlib import Path

from brickagent import Assembly, ID, UP, at, spin, connectors, compatible, check, parts, view

PINK = 'bright pink'
TEAL = 'dark turquoise'
TRIM = 'dark pink'


class Builder:
    """Seat grid-designed parts by actual BrickNet connectors."""
    def __init__(self):
        self.model = Assembly('The Crown Laboratory')
        self.studs = {}

    @staticmethod
    def key(p):
        return tuple(round(v, 5) for v in p)

    def put(self, stem, x, h, z, color, turn=0, loose=False):
        orient = spin(UP, turn) if turn else ID
        pose = at(x=x, y=-h, z=z) @ orient
        occ = None
        for typ in ('hole', 'tube', 'post'):
            for i, c in enumerate(connectors(stem, typ)):
                target = self.studs.get(self.key(pose(c.at)))
                if target is not None and compatible(target, c):
                    occ = self.model.attach(stem, to=target, by=(typ, i), orient=orient, color=color)
                    break
            if occ is not None:
                break
        if occ is None:
            if not loose:
                raise ValueError(f'No supporting stud for {stem} at {(x,h,z)}')
            occ = self.model.add(stem, pose=pose, color=color)
        for typ in ('stud', 'open'):
            for c in occ.connectors(typ):
                self.studs[self.key(c.at)] = c
        return occ


def build():
    b = Builder()
    p = b.put
    # A two-layer, staggered foundation with a tiled plaza.
    for z in (-3, 3):
        p('3027', 0, 0, z, 'dark bluish gray', loose=True)
    for x in (-4, 4):
        p('3028', x, 1, 0, 'light bluish gray', turn=90)
    p('2445', 0, 1, 0, 'light bluish gray', turn=90)
    for x in (-6, 6):
        p('87079', x, 2, 0, 'light bluish gray', turn=90)
    for x in (-2, 2):
        p('87079', x, 2, -5, 'light bluish gray')
    for z in (-3.5, 3.5):
        p('4162', 0, 2, z, 'dark bluish gray')
    # Lobby: glazed doors framed by pink piers, under a shallow canopy.
    for z in (-2.5, 2.5):
        for x in (-3, 3):
            p('3004', x, 4, z, TRIM)
        p('3010', 0, 4, z, TEAL)
    for x in (-3.5, 3.5):
        p('3010', x, 4, 0, TRIM, turn=90)
    p('3036', 0, 5, 0, PINK)
    p('3020', 0, 5, -4, PINK, loose=True)
    # The lobby canopy is tied into the tower by the overlying facade piers.
    for x in (-1.5, 1.5):
        p('3023', x, 6, -3, PINK, turn=90)
    # Five uninterrupted five-brick-high facade modules.
    p('3036', 0, 7, 0, PINK)
    h = 7
    for _ in range(5):
        for z in (-2.5, 2.5):
            for x in (-3.5, -.5, .5, 3.5):
                p('2453b', x, h + 15, z, PINK)
            for x in (-2, 2):
                p('2454b', x, h + 15, z, TEAL)
        for x in (-3.5, 3.5):
            for z in (-1.5, 1.5):
                p('2453b', x, h + 15, z, PINK)
            p('2454b', x, h + 15, 0, TEAL, turn=90)
        h += 15
        p('3036', 0, h + 1, 0, PINK)
        h += 1
    # The laboratory floor: 24 studs wide, with two eight-stud jaws.
    floor = h + 1
    outline = [
        ('3028', -6, 3, 0), ('3028', 6, 3, 0),
        ('3035', -8, -2, 0), ('3035', 8, -2, 0),
        ('3031', -6, -6, 0), ('3031', 6, -6, 0),
        ('30503', -10, -6, 270), ('30503', 10, -6, 0),
    ]
    for stem,x,z,turn in outline:
        p(stem, x, floor, z, TRIM, turn=turn, loose=True)
    # Continuous perimeter courses bridge the seams between the floor plates.
    walls = []
    for x in (-8, 0, 8):
        walls.append(('3008',x,5.5,0))
    for x in (-11.5,11.5):
        walls.extend([('3008',x,0,90), ('3005',x,4.5,0)])
    for x in (-4.5,4.5):
        walls.append(('3008',x,-3,90))
    walls.append(('3008',0,.5,0))
    for x in (-6,6):
        walls.append(('3010',x,-7.5,0))
    for x in (-8.5,8.5):
        walls.append(('3005',x,-7.5,0))
    for x in (-11.5,11.5):
        walls.append(('3005',x,-4.5,0))
    wall_plates = {'3008':'3460','3005':'3024','3010':'3710'}
    for band in range(3):
        col = TEAL if band == 1 else PINK
        for stem,x,z,turn in walls:
            p(stem,x,floor+5*band+3,z,col,turn=turn)
            for ph in (4,5):
                p(wall_plates[stem],x,floor+5*band+ph,z,col,turn=turn)
    # Stud-mounted angled panels make the chamfers smooth.
    for x, angle, hole_index in ((-9.5,315,7),(9.5,45,5)):
        p('3024',x,floor+1,-5.5,PINK)
        p('3024',x,floor+2,-5.5,PINK)
        for row in range(3):
            top = floor+5+row*5
            holder = p('87087',x,top,-5.5,PINK,turn=angle)
            panel_orient = spin(UP,angle) @ spin((1,0,0),90)
            spacer = b.model.attach('6141',to=holder.open[0],by=('tube',0),
                                   orient=panel_orient,color=PINK)
            for _ in range(2):
                spacer = b.model.attach('6141',to=spacer.stud[0],by=('tube',0),
                                       orient=panel_orient,color=PINK)
            b.model.attach('69729',to=spacer.stud[0],by=('hole',hole_index),
                           orient=panel_orient,
                           color=TEAL if row==1 else PINK)
            if row < 2:
                p('3024',x,top+1,-5.5,PINK,turn=angle)
                p('3024',x,top+2,-5.5,PINK,turn=angle)
    # Thick pink roof with an identical open notch and diagonal jaw corners.
    roof = floor + 16
    for stem,x,z,turn in outline:
        if stem == '30503':
            p(stem,x + (1 if x > 0 else -1),roof,z-1,PINK,turn=turn)
        else:
            p(stem,x,roof,z,PINK,turn=turn)
    for x in (-11,11):
        p('3023',x,roof,-4.5,PINK)
    for x in (-8.5,8.5):
        p('3023',x,roof,-7,PINK,turn=90)
    # Polished roof field; reserve inset patches for the research machinery.
    for x in (-10,-6,-2,2,6,10):
        for z in (1,3,5):
            if (x,z) in ((-2,3),(2,3),(6,3),(6,5),(-10,3),(-6,3)):
                continue
            p('87079',x,roof+1,z,PINK)
    for x in (-6,6):
        for z in (-3,-1):
            p('87079',x,roof+1,z,PINK)
        p('3068b', x + (-1 if x > 0 else 1), roof+1, -5, PINK)
    for x in (-10,10):
        for z in (-3,-1):
            p('87079',x,roof+1,z,PINK)
    # These cross-seam plates lock both diagonal corners into the roof.
    for x in (-8,8):
        p('3020',x,roof+1,-5,PINK)
        p('87079',x,roof+2,-5,PINK)
    # A low bevel rises from each jaw tip toward the laboratory roof.
    for x in (-6,6):
        p('3037',x,roof+3,-6.5,PINK)
        p('2431',x,roof+4,-6.5,PINK)
    # The exposed tower cap lies inside the open notch.
    for x in (-2,2):
        p('87079',x,h+1,-2,PINK)
        p('2431',x,h+1,-.5,PINK)
    # Rooftop communications pedestal, dish and a beacon.
    p('3022',-1,roof+1,3,'dark bluish gray')
    p('6143',-1,roof+4,3,'light bluish gray')
    p('18674',-1,roof+5,3,'light bluish gray')
    dish = p('3960',-1,roof+7,3,'white')
    b.model.attach('4589',to=dish.stud[0],by=('tube',0),orient=ID,color='dark bluish gray')
    p('3022',3,roof+1,3,'dark bluish gray')
    p('3005',2.5,roof+4,2.5,'light bluish gray')
    p('3957a',2.5,roof+5,2.5,'black')
    # Two parallel coolant towers with green luminous reactor caps.
    for z in (3,5):
        p('3022',7,roof+1,z,'dark bluish gray')
        p('6143',7,roof+4,z,'light bluish gray')
        p('4032a',7,roof+5,z,'dark bluish gray')
        p('3941',7,roof+8,z,'trans bright green')
        p('18674',7,roof+9,z,'light bluish gray')
        p('4740',7,roof+10,z,'light bluish gray')
    # Four flush heat-exchanger grilles on the rear left wing.
    p('3020',-8,roof+1,3,'dark bluish gray')
    for x in (-9.5,-8.5,-7.5,-6.5):
        p('2412b',x,roof+2,3,'light bluish gray',turn=90)
    for x in (-11,-5):
        p('3068b',x,roof+1,3,PINK)
    # White planters anchor the front plaza.
    for x in (-6,6):
        p('3022',x,2,-4,'white')
        p('3003',x,5,-4,'white')
        p('3022',x,6,-4,'dark green')
        for dx in (-.5,.5):
            for dz in (-.5,.5):
                p('6141',x+dx,7,-4+dz,'green')
    assert len(parts(b.model)) <= 400
    return b.model


if __name__ == '__main__':
    model = build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=28, el=26, width=1100, height=1200)

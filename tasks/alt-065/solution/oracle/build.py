"""Four Seasons: a sculptural LEGO pond garden, built from the supplied stock."""
from pathlib import Path
from brickagent import Assembly, UP, at, spin, connectors, compatible, check, view


class Builder:
    """Seat each planned grid position through an actual matching underside connector."""
    def __init__(self):
        self.model = Assembly('Four Seasons — Pond Garden')
        self.model.add('91405', color='bright green')

    def put(self, stem, col, x, z, y, angle=0):
        orientation = spin(UP, angle)
        desired = at(x=x, y=y, z=z) @ orientation
        for typ in ('hole', 'tube', 'post'):
            for i, source in enumerate(connectors(stem, typ)):
                position = desired(source.at)
                for part in reversed(self.model.children):
                    for target in (*part.stud, *part.open):
                        if max(abs(a-b) for a,b in zip(position, target.at)) < 1e-6 and compatible(target, source):
                            p = self.model.attach(stem, color=col, to=target,
                                                  by=(typ,i), orient=orientation)
                            assert max(abs(a-b) for a,b in zip(p.pose.t,desired.t)) < 1e-6
                            return p
        raise ValueError(f'No support for {stem} {col} at {(x,y,z)}')


def build():
    b = Builder()
    p = b.put

    # The open water is lower than the banks. Pale water along the near edge,
    # with rounded ripples and a few clear highlights on the deeper blue.
    for x in (-2,2):
        p('3031','blue',x,-1,-1)
        p('3020','medium azure',x,2,-1)
    p('3023b','dark azure',-2,-1.5,-2)
    p('3023b','dark azure',1,0.5,-2)
    p('3666','medium azure',0,-2.5,-2)
    p('3666','medium azure',0,2.5,-2)
    p('93273','medium azure',-1,1.5,-1,90)
    p('93273','medium azure',1,-1.5,-1,270)
    p('3065','trans clear',-1,0.5,-4)
    p('3065','trans clear',2,-2.5,-5)
    p('3040b','tan',-3.5,-1.5,-4)
    p('3040b','tan',3.5,1.5,-4,180)

    # Stepped stone and sand banks outline the pond without hiding the water.
    for x in (-2,2):
        p('3020','tan',x,-4,-1)
        p('3001','dark tan',x,-4,-4)
    for x in (-4.5,4.5):
        p('3622','tan',x,-1.5,-3,90)
        p('3040b','tan',x,1.5,-3,180)
    p('3022','tan',-3,4,-1)
    p('3022','tan',0,4,-1)
    p('3068b','dark tan',-3,4,-2)
    p('3068b','dark tan',0,4,-2)

    # Low rocks and contrasting patches of grass at the edges.
    p('3001','dark green',-6,-1,-3,90)
    p('3021','green',-6.5,2,-1)
    p('3001','dark green',6,-1,-3,90)
    p('3001','green',2,-6,-3)
    p('3001','dark green',-2,-6,-3)
    p('3039','green',-6,0.5,-6,180)
    p('3039','green',6,0.5,-6,180)
    p('3068b','lime',-6,2,-2)
    p('3068b','lime',2,-6,-4)
    for x,z,angle in [(-7.5,-6.5,0),(6.5,-7.5,90),(-6.5,7.5,180)]:
        p('85080','light bluish gray',x,z,-3,angle)
    p('14769','dark bluish gray',0,-4,-5)

    # Spring: pink petal clusters spread along a visible branch, with lobes
    # stepping in different directions rather than a single rectangular roof.
    x,z=-5,5
    p('3003','medium nougat',x,z,-3)
    p('3004','medium nougat',x,z+.5,-6)
    p('3004','medium nougat',x,z+.5,-9)
    p('3660b','reddish brown',x,z+.5,-12)
    p('3795','reddish brown',x,z,-13)
    p('3039','magenta',x-1.5,z,-16,270)
    p('3003','bright pink',x,z,-16)
    p('3003','bright pink',x+2,z,-16)
    p('3003','bright pink',x-1,z-1,-19)
    p('3039','magenta',x+1,z-.5,-19)
    p('3039','magenta',x-1,z+.5,-19,180)
    p('3003','bright pink',x+1,z+1,-19)
    p('3039','magenta',x-.5,z-1,-22,270)
    p('3039','magenta',x+.5,z+1,-22,90)
    p('33291','dark pink',x-.5,z-1.5,-23)
    p('33291','dark pink',x+.5,z+1.5,-23)
    p('54200','dark pink',x+2.5,z-.5,-16,90)
    p('33291','dark pink',-2.5,6.5,-1)
    p('54200','dark pink',-6.5,3.5,0,270)

    # Summer: tapered lower foliage carries four offset green / lime clusters.
    x,z=-5,-5
    p('3003','medium nougat',x,z,-3)
    p('30136','dark orange',x,z+.5,-6)
    p('30136','dark orange',x,z+.5,-9)
    p('3660b','reddish brown',x,z+.5,-12)
    for dx in (-1,1): p('3660b','lime',x+dx,z+.5,-15)
    for dx in (-1,1): p('3003','green',x+dx,z,-18)
    p('3039','green',x-1,z-.5,-21)
    p('3003','lime',x+1,z-1,-21)
    p('3003','green',x-1,z+1,-21)
    p('3039','lime',x+1,z+.5,-21,180)
    p('3039','lime',x+.5,z-1,-24,90)
    p('3039','green',x-1,z+1.5,-24)
    p('4727','bright green',x-1.5,z+1.5,-27)
    p('33291','bright green',x+.5,z-1.5,-25)
    p('4727','bright green',-2.5,-6.5,-6)
    p('98262','yellow',-2.5,-6.5,-9)

    # Autumn: amber lobes and orange leaves, with one raised twig at the back.
    x,z=5,-5
    p('3003','medium nougat',x,z,-3)
    p('3062b','dark orange',x+.5,z+.5,-6)
    p('3062b','reddish brown',x+.5,z+.5,-9)
    p('3660b','reddish brown',x,z+.5,-12)
    p('3795','reddish brown',x,z,-13)
    for dx in (-2,0,2): p('3003','orange',x+dx,z,-16)
    p('3003','yellow',x-1,z-1,-19)
    p('3039','bright light orange',x+1,z-.5,-19)
    p('3039','bright light orange',x-1,z+.5,-19,180)
    p('3003','orange',x+1,z+1,-19)
    p('3039','bright light orange',x-1,z-1.5,-22,180)
    p('3039','bright light orange',x+1,z+1.5,-22)
    p('3710','orange',x+1,z+1.5,-23)
    p('33291','bright light orange',x-.5,z-1.5,-23)
    p('33291','bright light orange',x+1.5,z+1.5,-24)
    p('6141','trans orange',x+2.5,z+.5,-17)
    p('3023b','orange',6,-3.5,-1)
    p('3023b','orange',6,-2.5,-4)
    p('6141','trans orange',5.5,-.5,-4)

    # Winter: a contiguous snowfield with rounded drifts around a bare tree.
    # Four curved bricks create soft edges in this otherwise angular landscape.
    p('6215','white',3,4,-3)
    p('6215','white',6,4,-3)
    p('6215','white',3,7,-3,180)
    p('6215','white',6,7,-3,180)
    p('3004','white',5,6.5,-6)
    p('3005','white',3.5,5.5,-3)
    p('3005','white',6.5,5.5,-3)
    p('3005','white',7.5,5.5,-3)
    p('3040b','white',2.5,5.5,-3,270)
    p('3069b','white',5,6.5,-7)
    p('3069b','white',3,3.5,-4)
    p('3069b','white',6,3.5,-4)

    # Thin, open boughs reach left and back. Their small end twigs rise at
    # different heights; the one-stud upper trunk stays visibly separate.
    x,z=5,5.5
    for h in (-3,-6,-9): p('30136','dark orange',x,z,h)
    p('3710','tan',4,5.5,-10)
    for h in (-13,-16,-19): p('3005','medium nougat',5.5,5.5,h)
    p('3062b','dark orange',2.5,5.5,-13)
    p('3005','medium nougat',2.5,5.5,-16)
    p('3040b','reddish brown',2.5,5.5,-19,270)
    p('3710','tan',5.5,6,-20,90)
    p('3062b','reddish brown',5.5,4.5,-23)
    p('3005','medium nougat',5.5,7.5,-23)
    p('3062b','dark orange',5.5,7.5,-26)
    p('3040b','reddish brown',5.5,7.5,-29,180)

    return b.model


if __name__ == '__main__':
    model = build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=120, el=45, width=1600, height=1200)
    view(model, output_dir / 'back.png', az=300, el=35, width=1600, height=1200)

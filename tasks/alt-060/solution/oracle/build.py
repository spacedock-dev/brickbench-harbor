"""Poolside Villa — a compact LEGO holiday house with wraparound terrace."""
from brickagent import Assembly, ID, UP, at, move, spin, connectors, check, view


class Builder:
    def __init__(self, model):
        self.model = model
        self.studs = {}

    @staticmethod
    def key(p):
        return tuple(round(float(t), 4) for t in p)

    def register(self, piece):
        for kind in ('stud', 'open'):
            for c in piece.connectors(kind):
                self.studs[self.key(c.at)] = c
        return piece

    def put(self, stem, col, x, z, bottom=0, turn=0):
        """Seat a part on the existing grid; bottom is in plate heights."""
        holes = connectors(stem, 'hole') or connectors(stem, 'tube')
        h = max(c.at[1] for c in holes)
        orient = spin(UP, turn) if turn else ID
        pose = move(x*20, -bottom*8-h, z*20) @ orient
        probe = Assembly('placement_probe').add(stem, pose=pose)
        kind = 'hole' if connectors(stem, 'hole') else 'tube'
        for i, c in enumerate(probe.connectors(kind)):
            target = self.studs.get(self.key(c.at))
            if target:
                return self.register(self.model.attach(stem, to=target, by=(kind, i), orient=orient, color=col))
        raise ValueError(f'No supporting stud: {stem}, {x}, {z}, bottom={bottom}')


def build():
    m = Assembly('Poolside Villa')
    b = Builder(m)
    b.register(m.add('91405', color='bright green'))
    b.register(m.add('3028', color='bright green', pose=at(x=11,z=1) @ spin(UP,90)))

    # Pool: a continuous 4 x 12 blue water surface, edged in azure.
    for z in (-3,1,5):
        b.put('3031','blue',4,z)
    for x in (1.5,6.5):
        for z in (-3,5):
            b.put('3010','medium azure',x,z,turn=90)
        for z in (0,2):
            b.put('3004','dark azure',x,z,turn=90)
    for x in (3,5):
        b.put('3004','dark azure',x,-5.5)
    # Near-end coping remains low to give the board clearance over the water.
    for x in (3,5):
        b.put('3023b','dark azure',x,7.5)
    for x in (1.5,6.5):
        b.put('3460','medium azure',x,-1,3,90)
        b.put('3710','blue',x,5,3,90)

    # Ground-floor rear masonry and sunny upper band.
    for layer in range(3):
        for x in (-6,-4,-2,0):
            b.put('3004','dark blue',x,-6.5,layer*3)
    for layer in range(3,6):
        for x in (-5,-1):
            b.put('3010','bright light yellow',x,-6.5,layer*3)

    # Front entrance and paired pier/window bay.
    door = b.put('60596','black',-1,-1.5)
    m.attach('60623', to=door.hinge[0], by=('hinge',0), yaw=0, color='yellow')
    for bottom in (0,6,12):
        b.put('3245c','light bluish gray',-4,-1.5,bottom)
    for bottom in (0,3):
        b.put('3004','light bluish gray',-6,-1.5,bottom)
    b.put('60592','white',-6,-1.5,6)
    for bottom in (12,15):
        b.put('2877','white',-6,-1.5,bottom)

    # Side glazing, framed by masonry. All dimensions align with the front door.
    for x in (-6.5,.5):
        b.put('3010','light bluish gray',x,-4,0,90)
        b.put('87544','trans clear',x,-4,3,90)
        for z in (-5.5,-2.5):
            for bottom in (3,6,9):
                b.put('3005','light bluish gray' if bottom==3 else 'medium nougat',x,z,bottom)
        for z in (-5,-3):
            for bottom in (12,15):
                b.put('3004','bright light yellow',x,z,bottom,90)

    # The structural floor extends into a two-stud-deep front balcony.
    b.put('3034','light bluish gray',-3,-6,18)
    b.put('3034','light bluish gray',-3,-4,18)
    b.put('3032','yellow',-4,-1,18)
    b.put('3020','medium azure',0,-1,18,90)

    # Upper storey is set back at the east, leaving a pool-facing terrace.
    for z in (-6,-4,-2):
        for x in (-6,-2):
            b.put('3003','medium nougat',x,z,19)
    # Additional middle sill joins both sides and supports the front doorway.
    for z in (-6.5,-1.5):
        b.put('3004','medium nougat',-4,z,19)

    # Large white picture windows on both sides.
    for x in (-6,-2):
        b.put('60598','white',x,-4,22,90)
    # Rear wall and front French-window bays.
    for bottom in (22,25):
        for x in (-5.5,-2.5):
            b.put('3622','tan',x,-6.5,bottom)
    b.put('3010','reddish brown',-4,-6.5,28)
    for x in (-6.5,-1.5):
        b.put('3005','white',x,-6.5,28)
    for x in (-6,-2):
        b.put('60593','tan',x,-1.5,22)
    for bottom in (22,25,28):
        b.put('3004','medium nougat',-4,-1.5,bottom)

    # Wooden side parapet and traditional white balcony balustrade.
    for x in (-5,-1):
        b.put('15332','white',x,.5,19)
    b.put('15207','reddish brown',.5,-4,19,90)
    b.put('2431','green',-5,.5,25)
    b.put('2431','green',-1,.5,25)

    # Overhanging pitched roof, with overlapping courses and a tiled ridge.
    for x,turn in ((-6.5,270),(-1.5,90)):
        for z in (-6,-2):
            b.put('3037','magenta',x,z,31,turn)
    for z in (-6,-2):
        b.put('3001','bright pink',-4,z,31,90)
    for x in (-5.5,-2.5):
        for z in (-7,-1):
            b.put('3004','bright pink',x,z,31,90)
    for x,turn in ((-5.5,270),(-2.5,90)):
        for z in (-7,-5,-3,-1):
            b.put('3039','magenta',x,z,34,turn)
    for z in (-7,-5,-3,-1):
        b.put('3003','bright pink',-4,z,34)
        b.put('3068b','dark tan',-4,z,37)

    # Pool deck: two matching six-stud-long chaise lounges.
    b.put('3029','dark bluish gray',10,1,0,90)
    for z in (-2,4):
        # Narrow timber feet, navy mattress base, curved azure cushion.
        for foot_z in (z-2.5,z+2.5):
            b.put('3004','dark blue',10,foot_z,1)
        b.put('3795','reddish brown',10,z,4,90)
        for x in (9.5,10.5):
            b.put('93273','medium azure',x,z+1,5)
            b.put('3040b','medium azure',x,z-2.5,5,180)
        b.put('3069b','white',10,z-2.5,8)

    # Raised, silver diving board projects over the near end of the pool.
    b.put('3003','medium azure',4,7,1)
    b.put('3022','tan',4,7,4)
    b.put('87079','light bluish gray',4,6,5,90)

    # Potted flowers on the front terrace and in the garden.
    for x,z in ((-6.5,2.5),(-2.5,4.5),(12.5,.5)):
        pot=b.put('3062b','dark orange',x,z)
        leaf=m.attach('4727',to=pot.open[0],by=('tube',0),orient=ID,color='bright green')
        m.attach('33291',to=leaf.open[0],by=('tube',0),orient=ID,color='dark pink')
    # Stepping stones lead from the yellow entrance to the pool deck.
    for z in (2,4,6):
        b.put('3068b','lime',0,z)
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=145,el=30)

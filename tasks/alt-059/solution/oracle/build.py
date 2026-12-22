"""The Archway Cottage: a LEGO house bridging a flower-lined river."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


class Builder:
    """Seat ordinary pieces on an existing stud when their authored grids meet."""
    def __init__(self, assembly):
        self.model = assembly
        self.tops = []

    def put(self, stem, color, x=0, y=0, z=0, turn=0):
        orientation = spin(UP, turn) if turn else ID
        pose = move(x, y, z) @ orientation
        # Stud/hole labels meet at the actual seating plane, not at stud tips.
        for hole in connectors(stem, 'hole') + connectors(stem, 'tube'):
            point = pose(hole.at)
            for top in reversed(self.tops):
                if sum((a-b)**2 for a,b in zip(point, top.at)) < 0.001:
                    placed = self.model.attach(stem, to=top, by=hole,
                                               orient=orientation, color=color)
                    self.tops.extend(placed.stud + placed.open)
                    return placed
        placed = self.model.add(stem, pose=pose, color=color)
        self.tops.extend(placed.stud + placed.open)
        return placed


def build():
    model = Assembly('The Archway Cottage')
    b = Builder(model)
    b.put('91405', 'bright green')

    # A four-stud river crosses the whole sixteen-stud display base.
    for z in (-120, -40, 40):
        b.put('3031', 'blue', 0, -8, z)
    for x in (-30, -10, 10, 30):
        b.put('3710', 'blue', x, -8, 120, 90)

    # Grass terrace on the left, and small grassy patches along the right bank.
    b.put('3028', 'bright green', -100, -8, 0, 90)
    b.put('3031', 'bright green', 100, -8, 100)
    b.put('3021', 'green', 110, -8, -100)
    b.put('3021', 'green', 140, -8, -50, 90)

    # Stone footings on opposite banks; the river remains open between them.
    for x in (-80, 80):
        for z in (-20, 20):
            # Left grass adds a plate to the base: recess the footing by instead
            # starting both banks on their own plate-height bedding.
            b.put('3001', 'dark tan', x, -32 if x < 0 else -24, z)
    # The upper structure sits one plate higher on the right through bedding.
    for z in (-20,20):
        b.put('3020', 'tan', 80, -32, z)
    for x in (-90,90):
        for z in (-20,20):
            b.put('3002', 'reddish brown', x, -56, z)
    for x in (-100,100):
        for z in (-20,20):
            b.put('3003', 'medium nougat', x, -80, z)
            b.put('3003', 'medium nougat', x, -104, z)
    for x in (-50,50):
        b.put('3004', 'light bluish gray', x, -56, -20, 90)
    arch = b.put('15254', 'light bluish gray', 0, -104, -30)
    # Matching rear corbels keep the passage open and finish its stone sides.
    for x in (-50,50):
        for y in (-56,-80):
            b.put('3004','light bluish gray',x,y,20,90)
    b.put('3676','dark bluish gray',-50,-104,10,90)
    b.put('3676','dark bluish gray',50,-104,30,270)
    b.put('3029', 'dark bluish gray', 0, -112, 0)

    # Three broad stair treads lead straight to the front door on the left bank.
    b.put('3001', 'light bluish gray', -80, -32, -120)
    b.put('2431', 'light bluish gray', -80, -40, -130)
    b.put('3010', 'light bluish gray', -80, -56, -110)
    b.put('2431', 'light bluish gray', -80, -64, -110)
    for y, c in ((-32, 'light bluish gray'),(-56,'light bluish gray'),(-80,'light bluish gray')):
        b.put('3001', c, -80, y, -60)
    b.put('87079', 'light bluish gray', -80, -88, -80)
    # Threshold covers the last rise into the house.
    b.put('3010', 'light bluish gray', -80, -104, -50)
    b.put('3069b', 'white', -100, -112, -50)
    b.put('3069b', 'white', -60, -112, -50)

    door = b.put('60596', 'black', -80, -256, -30)
    model.attach('60623', to=door.hinge[0], by=('hinge',0), yaw=0, color='yellow')

    # Yellow plaster, nougat returns, and inset lattice windows.
    for level in (1,2,6):
        for x in (0,80):
            b.put('3010','bright light yellow',x,-112-24*level,-30)
    for level in (3,4,5):
        for x in (20,100):
            b.put('3004','bright light yellow',x,-112-24*level,-30)
    for x in (-20,60):
        window = b.put('30044','reddish brown',x,-224,-30)
        model.attach('30046',to=window.hinge[0],by=('hinge',0),color='black')
        b.put('3023b','tan',x,-232,-30)
    for level in range(1,7):
        for x in (-110,110):
            b.put('3004', 'medium nougat' if level <=4 else 'orange',
                  x,-112-24*level,0,90)

    # Rear windows and warm brickwork complete the cottage on all sides.
    for level in (1,2):
        for x in (-80,0,80):
            c = 'bright light yellow' if level==1 and x!=0 else 'orange'
            b.put('3010',c,x,-112-24*level,30)
    for x in (-60,60):
        b.put('60598','white',x,-232,20)
    for level in (3,4,5):
        b.put('3004','orange',0,-112-24*level,30)
        for x in (-110,110):
            b.put('3005','medium nougat',x,-112-24*level,30)
    for x in (-90,-30,30,90):
        b.put('3622','tan',x,-256,30)

    # Wine-colored gabled roof, with a one-stud overhang at both ends.
    for z,turn in ((-10,0),(10,180)):
        for x in (-100,-20):
            b.put('3037','magenta',x,-280,z,turn)
        for x in (40,80,120):
            b.put('3039','magenta',x,-280,z,turn)
    for y in (-304,-328):
        b.put('30136','black',80,y,10)
    b.put('3068b','dark tan',80,-336,0)

    # Small clinker-style skiff: raised bow/stern and thin brown side panels.
    boat = Assembly('River skiff')
    s = Builder(boat)
    hull = s.put('3795','reddish brown',0,0,0,90)
    s.put('15207','reddish brown',-10,-24,0,90)
    s.put('15207','reddish brown',10,-24,0,270)
    s.put('3660b','reddish brown',0,-24,-50)
    s.put('3660b','reddish brown',0,-24,50,180)
    s.put('3022','tan',0,-32,-60)
    s.put('3022','tan',0,-32,60)
    model.add(boat,pose=move(0,-16,-40))

    # Bankside flowers, shrubs, and a small white fence away from the stairs.
    for x,z in ((-130,70),(110,-90),(130,90)):
        plant=b.put('4727','bright green',x,-32 if x<0 else -32,z)
        model.attach('33291',to=plant.open[0],by=('tube',0),color='dark pink')
    b.put('15332','white',-100,-56,110)
    b.put('15332','white',100,-56,130)
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=335, el=28)

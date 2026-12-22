"""The Night Physician -- a brick-built plague doctor display sculpture.

Native LDraw coordinates: -Y up, face towards -Z.  All distances are LDU.
"""
from pathlib import Path

from brickagent import (Assembly, UP, move, spin, connectors, compatible,
                        placement, check, view)


class Builder:
    """Seat a part at a designed grid position through an existing connector."""
    def __init__(self, model):
        self.model = model
        self.seats = {}

    @staticmethod
    def key(p):
        return tuple(round(v, 6) for v in p)

    def put(self, stem, x=0, y=0, z=0, color='black', turn=0, orient=None):
        rotation = spin(UP, turn) if orient is None else orient
        desired = move(x, y, z) @ rotation
        occ = None
        candidates = sorted(connectors(stem), key=lambda c: c.kind != 'hole')
        for src in candidates:
            if src.type not in ('hole', 'tube', 'post', 'stud', 'open'):
                continue
            for target in self.seats.get(self.key(desired(src.at)), ()):
                if not compatible(target, src):
                    continue
                try:
                    fitted = placement(target, src, orient=rotation)
                except ValueError:
                    continue
                if max(abs(a-b) for a,b in zip(fitted.t, desired.t)) < 1e-6:
                    occ = self.model.attach(stem, to=target, by=src,
                                            orient=rotation, color=color)
                    break
            if occ is not None:
                break
        if occ is None:
            # A few hanging elements are closed by a subsequently placed bridge.
            occ = self.model.add(stem, pose=desired, color=color)
        for c in occ.connectors():
            if c.type in ('hole', 'tube', 'post', 'stud', 'open'):
                self.seats.setdefault(self.key(c.at), []).append(c)
        return occ


def build():
    model = Assembly('The Night Physician')
    b = Builder(model)
    p = b.put

    # Low, squared museum plinth, with a framed cobbled surface.
    p('91405', color='black')
    for x in (-80, 80):
        for z in (-80, 80):
            p('41539', x, -8, z, color='dark bluish gray')
    for x in (-120, -40, 40, 120):
        for z in (-150, 150):
            p('2431', x, -16, z)
    for z in (-100, -20, 60):
        for x in (-150, 150):
            p('2431', x, -16, z, turn=90)
    for x in (-150, 150):
        p('3069b', x, -16, 120, turn=90)

    # Hem: four rounded corners and steep outward-folding panels.
    for y in (-32, -56, -80):
        p('2456', 0, y, -20)
        p('2456', 0, y, 20)
    for x in (-40, 0, 40):
        p('3684c', x, -80, -50)
        p('3684c', x, -80, 50, turn=180)
    for z in (-20, 20):
        p('3684c', 70, -80, z, turn=90)
        p('3684c', -70, -80, z, turn=270)
    for x,z,r in ((70,-50,0),(-70,-50,270),(70,50,90),(-70,50,180)):
        p('3685', x, -80, z, turn=r)

    # The second course tapers the coat into the waist without a stair-step.
    for y in (-104, -128, -152):
        p('3001', 0, y, 0)
    for x in (-20, 20):
        p('3684c', x, -152, -30)
        p('3684c', x, -152, 30, turn=180)
    p('3684c', 50, -152, 0, turn=90)
    p('3684c', -50, -152, 0, turn=270)
    for x,z,r in ((50,-30,0),(-50,-30,270),(50,30,90),(-50,30,180)):
        p('3685', x, -152, z, turn=r)
    for x in (-40,40):
        p('3039', x, -32, -90)  # separated toes emerge under the coat
        p('3069b',x,-40,-90)

    # Leather belt and a densely connected torso.  Front studs carry details.
    p('3032', 0, -160, 0, color='dark brown')
    for y in (-184, -208, -232, -256):
        p('2456', 0, y, 20)
        p('3009',0,y,-10)
    front = {}
    for y in (-200,-240):
        for x in (-40,0,40):
            front[x,y] = p('22885',x,y,-30)
    for y in (-248,-256):
        p('3666',0,y,-30)
    face_rotation = spin((1,0,0),90)
    vertical_face = face_rotation @ spin(UP,270)
    # Flush vertical panels meet four connectors, creating a smooth tailored coat.
    for x in (-50,-30,30,50):
        holder = front[-40 if x<0 else 40,-240]
        mount = holder.open.near((x,-230,-40))
        model.attach('2431',to=mount,by=('hole',0),orient=vertical_face,
                     color='dark bluish gray' if abs(x)==30 else 'black')
    for y in (-230,-210,-190,-170):
        holder = front[0,-240 if y<=-210 else -200]
        mount = holder.open.near((-10,y,-40))
        tab = model.attach('15573',to=mount,by=('hole',0),orient=face_rotation,color='black')
        model.attach('98138',to=tab.open[0],by=('tube',0),color='pearl gold')

    # Shoulder yoke, sloping shoulder caps, and bent-forward sleeves.
    p('3030', 0, -264, 0)
    p('2456', 0, -288, -20)
    p('2456', 0, -288, 20)
    for x,turn in ((80,90),(-80,270)):
        p('3039', x-10 if x>0 else x+10, -288, -20, turn=turn)
        p('3039', x-10 if x>0 else x+10, -288, 20, turn=turn)
        p('3003', x, -256, 0)
        p('3022', x, -232, 0)
        p('3022', x, -224, 0)
        p('3001', x, -216, -20, turn=90)
        p('3003', x, -216, -80, color='dark bluish gray')
        # Wrist connection spans forearm and glove.
        p('3021', x, -224, -50, turn=90)
        for xx in (x-10,x+10):
            p('54200', xx, -224, -50, turn=180)

    # Tiled shoulders frame the narrow raised collar.
    for z in (-30,30):
        p('6636',0,-296,z)
    for x in (-40,40):
        p('3068b',x,-296,0)
    for x in (-70,70):
        p('2431',x,-296,0,turn=90)

    # Upright wooden staff: ferrule, shaft, hand bridge, and brass finial.
    p('3062b', 130, -32, -90, color='pearl dark gray')
    for y in range(-56,-201,-24):
        p('3062b', 130, y, -90, color='dark brown')
    for y in (-208,-216):
        p('6141', 130, y, -90, color='dark brown')
    p('3623', 110, -224, -90, color='dark bluish gray')
    for y in (-248,-272,-296,-320,-344,-368):
        p('3062b', 130, y, -90, color='dark brown')
    p('6141',130,-376,-90,color='pearl gold')
    p('4589',130,-400,-90,color='pearl gold')
    p('98138',130,-408,-90,color='pearl gold')
    # Knuckles and thumb make each hand read as a grip.
    for x in (-80,80):
        p('3069b',x,-232,-70,color='dark bluish gray')
    p('3005',110,-216,-90,color='dark bluish gray')
    p('54200',110,-224,-90,color='dark bluish gray',turn=90)

    # Suspended lantern: a real open arch handle, amber glass, and iron corners.
    p('3623',-110,-224,-90,color='dark bluish gray')
    p('4490',-130,-216,-90)
    for x in (-150,-110):
        p('3005',x,-192,-90)
    p('3021',-130,-168,-80)
    for x in (-150,-130,-110):
        p('54200',x,-168,-70,turn=180)
    for y in (-160,-136,-112):
        p('3004',-130,y,-80,color='trans yellow',turn=90)
        for x in (-150,-110):
            for z in (-90,-70):
                p('3062b',x,y,z)
    p('3021',-130,-88,-80,color='pearl gold')

    # Raised collar, pale mask, and pronounced swept beak.
    p('3022',0,-296,0)
    p('3022',0,-304,0)
    p('3031',0,-312,0)
    p('3001',0,-336,20)
    p('3010',0,-336,-10,color='white')
    p('22391',0,-336,-30,color='white')
    p('3020',0,-344,20)
    p('3710',0,-344,-10,color='white')
    p('3001',0,-368,20)
    cheeks = {}
    for x in (-20,20):
        o = p('11211',x,-368,-10,color='white')
        cheeks[x] = o
        # Dish rims surround round, glossy lenses.
        mount = model.attach('6141',to=o.open[0 if x<0 else 1],
                             by=('tube',0),color='white')
        eye = model.attach('4740',to=mount.stud[0],
                           by=('tube',0),color='dark bluish gray')
        model.attach('98138',to=eye.open[0],by=('tube',0),color='black')
    # Smooth bridge between the two goggle mounts.
    model.attach('3069b',to=cheeks[-20].open[1],by=('hole',0),
                 orient=face_rotation,color='white')
    p('3001',0,-392,20)
    p('3040b',10,-392,-10,color='white',turn=90)
    p('3040b',-10,-392,-10,color='white',turn=270)

    # A smooth broad brim, subtle leather hatband and rounded crown.
    p('6177',0,-400,0)
    p('60474',0,-408,0,color='dark brown')
    for y in (-416,-424,-432):
        p('60474',0,y,0)
    p('79850',0,-448,0)
    p('14769',0,-456,0)

    # Sparse paving at the exposed front and sides keeps focus on the silhouette.
    for x,z in ((-120,110),(-80,110),(-40,110),(0,110),(40,110),(80,110),(120,110),
                (-120,70),(120,70),(120,30),(-120,30),(-120,-10),(120,-10),
                (-80,-130),(-40,-130),(0,-130),(40,-130),(80,-130)):
        p('3069b',x,-16,z,color='light bluish gray')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=30,el=18)

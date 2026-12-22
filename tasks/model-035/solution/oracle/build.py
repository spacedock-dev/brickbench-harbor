"""The Scryer -- a seated, brick-built wizard and crystal sphere."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, parts, check, view
import numpy as np

PURPLE = 'dark purple'
GOLD = 'pearl gold'
SKIN = 'light nougat'
FRONT = spin((1, 0, 0), 90)

class Builder:
    """Seat each authored grid placement on an actual compatible connector."""
    def __init__(self, name):
        self.model = Assembly(name)
        self.studs = {}

    def register(self, occ):
        for typ in ('stud', 'open'):
            for c in getattr(occ, typ):
                key = tuple(round(v, 5) for v in c.at)
                self.studs.setdefault(key, []).append(c)
        return occ

    def put(self, stem, x, y, z, col=PURPLE, rot=ID, ground=False):
        pose = move(x, y, z) @ rot
        for typ in ('hole', 'tube'):
            for c in connectors(stem, typ):
                pt = (np.asarray(pose.matrix) @ np.array([*c.at, 1]))[:3]
                axis = np.asarray(rot.matrix)[:3,:3] @ np.array(c.axis)
                key = tuple(round(v, 5) for v in pt)
                for target in self.studs.get(key, []):
                    if np.linalg.norm(axis - np.array(target.axis)) < 1e-7:
                        occ = self.model.attach(stem, to=target, by=(typ, c.index), orient=rot, color=col)
                        if np.linalg.norm(np.array(occ.pose.matrix) - np.array(pose.matrix)) > 1e-6:
                            raise ValueError(f'Unexpected seating for {stem}: {occ.pose}')
                        return self.register(occ)
        occ = self.model.add(stem, pose=pose, color=col)
        return self.register(occ)

    def attach(self, stem, **kw):
        return self.register(self.model.attach(stem, **kw))


def make_hood():
    h = Builder('Hood and flowing beard')
    joint = h.put('14418', 10, 0, 40, PURPLE, spin(UP,90), ground=True)
    h.put('3034', 0, -8, 40)
    for y in (-32,-56,-80):
        h.put('3001', 0, y, 40)
        for side in (-1,1):
            for z in (10,30,50,70):
                h.put('3005', side*50, y, z)
                h.put('87087' if y == -80 else '3005', side*70, y, z, PURPLE, spin(UP,side*90))
    for side in (-1,1):
        for z in (20,60):
            h.put('93606', side*104, -40, z, PURPLE, spin(UP,side*90) @ FRONT @ spin(UP,180))
    chin = h.put('30414', 0, -32, 10, SKIN)
    eyes = h.put('30414', 0, -56, 10, SKIN)
    brow = h.put('30414', 0, -80, 10, SKIN)
    h.put('3035', 0, -88, 40)
    h.put('3001', 0, -112, 40)
    h.put('3037', 0, -112, 10)
    h.put('3037', 0, -112, 70, PURPLE, spin(UP,180))
    for side in (-1,1):
        for z in (20,60):
            h.put('3039', side*50, -112, z, PURPLE, spin(UP,side*90))
    h.put('3031', 0, -120, 40)
    for x in (-20,20):
        h.put('15068', x, -120, 20)
        h.put('15068', x, -120, 60, PURPLE, spin(UP,180))
    for i in (1,2):
        eye = h.attach('3024', to=eyes.open[i], by=('hole',0), orient=FRONT, color=SKIN)
        h.attach('98138p0b', to=eye.stud[0], by=('tube',0), orient=FRONT @ spin(UP,180), color='white')
    for i in (0,3):
        h.attach('3070b', to=eyes.open[i], by=('hole',0), orient=FRONT, color=SKIN)
    for i in (0,2):
        h.attach('3069b', to=brow.open[i], by=('hole',0), orient=FRONT, color='white')
    # A narrow hidden spine allows the beard to taper from four studs to two.
    h.put('3666', 10, 28, -8, 'white', FRONT @ spin(UP,90))
    upper = h.put('3031', 0, 8, -16, 'white', FRONT)
    for dz in (-16,-24,-32,-40):
        h.put('3022', 0, 68, dz, 'white', FRONT)
    lockrot = FRONT @ spin(UP,180)
    for x in (-20,20):
        h.put('24309', x, 18, -40, 'white', lockrot)
    h.put('15068', 0, 68, -40, 'white', lockrot)
    # A white moustache with a projecting nose leaves both eyes unobscured.
    nose = h.put('3794b', 0, -22, -24, SKIN, FRONT)
    h.attach('54200', to=nose.open[0], by=('hole',0), orient=FRONT, color=SKIN)
    hood = Assembly('Leaning hood')
    placed = hood.add(h.model, pose=move(0,0,-80))
    return hood, placed.connector(joint.ball[0])


def build():
    b = Builder('The Scryer')
    # Two layers overlap the plate seams to form a rigid 16 x 20 display plinth.
    for z in (-80, 80):
        b.put('92438', 0, 0, z, 'black', ground=True)
    b.put('3034', -80, 0, -200, 'black', ground=True)
    b.put('3034', 80, 0, -200, 'black', ground=True)
    for x in (-80,80):
        for z in (-160,0,120):
            b.put('3035' if z==120 else '41539', x, -8, z, 'dark bluish gray')
    # Thin gold perimeter, with dark tiled paving in the visible foreground.
    for z in (-230,150):
        for x in (-80,80):
            b.put('4162', x, -16, z, GOLD)
    for x in (-150,150):
        for z in (-140,20):
            b.put('4162', x, -16, z, GOLD, spin(UP,90))
        b.put('3069b', x, -16, 120, GOLD, spin(UP,90))
    for x in (-100,100):
        for z in (-180,-100):
            b.put('87079', x, -16, z, 'black', spin(UP,90))
    for x in (-40,40):
        b.put('2431', x, -16, -210, 'black')
    # Small bronze rosettes flank the globe.
    for x in (-130,130):
        b.put('6141', x, -16, -210, GOLD)

    # Weighted hem and feet. The broad forward knees and narrower upper torso
    # are deliberately distinct so that the figure reads as seated.
    for y in (-32,-56):
        for z in (-20,20,60,100):
            if z == -20:
                b.put('3008', 0, y, -10)
                for x in (-40,40): b.put('30414', x, y, -30)
            else:
                b.put('3007', 0, y, z)
    for x in (-60,-20,20,60):
        b.put('15068', x, -36, -40, PURPLE, FRONT @ spin(UP,180))
    for y in (-80,-104):
        for z in (20,60,100):
            b.put('3007', 0, y, z)
    for x in (-60,-20,20,60):
        b.put('3678b', x, -104, -10)
    for side in (-1,1):
        for z in (20,60,100):
            b.put('3684c', side*90, -80, z, PURPLE, spin(UP,side*90))
        b.put('3039', side*40, -32, -70, 'black')
    b.put('3035', 0, -112, 0)
    b.put('3035', 0, -112, 80, 'dark brown')
    for x in (-50,50):
        for y in (-32,-56,-80,-104):
            b.put('3062b', x, y, 130, 'reddish brown')
    b.put('3460', 0, -112, 130, 'dark brown')
    # The robe pools beside the stool, then gathers into a bent back.
    for y in (-136,-160,-184,-208):
        for z in (20,60,100):
            if y == -208 and z == 100:
                b.put('3009', 0, y, 90)
                b.put('30414', 0, y, 110, PURPLE, spin(UP,180))
                for x in (-50,50): b.put('3005', x, y, 110)
            elif y == -208 and z == 20:
                b.put('30414', 0, y, 10)
                for x in (-50,50): b.put('3005', x, y, 10)
                b.put('3009', 0, y, 30)
            else:
                b.put('2456', 0, y, z)
    for x in (-20,20):
        b.put('93606', x, -168, 144, PURPLE, spin((1,0,0),-90))
    # Forward shift of shoulder mass: a clear silhouette of concentration.
    for z in (20,60):
        b.put('3007', 0, -232, z)
    b.put('3035', 0, -240, 40)
    # Sloping folds across the lap, and long folds down the back.
    for x in (-60,-20,20,60):
        b.put('3039', x, -136, -10, PURPLE)
    for x in (-40,40):
        b.put('3039', x, -264, 10)
    for z in (50,70):
        b.put('4162', 0, -248, z)
    # The complete hood and beard tilt forward around a concealed ball joint.
    neck = b.put('22890', 10, -248, 20, PURPLE, spin(UP,-90))
    hood, joint = make_hood()
    b.model.attach(hood, to=neck.ball[0], by=joint,
                   orient=spin((1,0,0),18))

    # Sleeves grow from the weighted hem, with one arm bent up and forward.
    for side in (-1,1):
        b.put('3003', side*100, -104, 20)
        b.put('3022', side*100, -112, 20)
        for y in (-136,-160,-184):
            for z in (10,30):
                b.put('3005', side*90, y, z)
                b.put('87087' if y == -184 else '3005', side*110, y, z, PURPLE, spin(UP,side*90))
    for side in (-1,1):
        b.put('93606', side*144, -144, 20, PURPLE, spin(UP,side*90) @ FRONT @ spin(UP,180))
    for y in (-208,):
        b.put('3003', -100, y, 20)
    b.put('3832', -100, -216, -60, PURPLE, spin(UP,90))
    b.put('3020', -80, -224, -140, PURPLE)
    b.put('3022', -40, -232, -140, SKIN)
    b.put('3020', -20, -240, -160, SKIN)
    for x in (-50,-30,-10,10):
        b.put('11477', x, -240, -180, SKIN, spin(UP,180))
    b.put('11477', 20, -240, -150, SKIN, spin(UP,-90))
    for z in (-100,-60,-20,20):
        b.put('15068', -100, -216, z)
    b.put('15068', -100, -224, -140)
    for z in (-150,-130):
        b.put('3070b', -70, -232, z, GOLD)
    # Other hand rests on the near knee.
    b.put('3039', 100, -208, 30)
    b.put('3003', 60, -160, -20, SKIN)
    b.put('15068', 60, -160, -40, SKIN, spin(UP,180))

    # Pedestal: gilded spreading foot, fluted stem, collar and shallow cup.
    foot = b.put('3943b', 0, -56, -160, GOLD)
    col1 = b.attach('92947', to=foot.stud[0], by=('hole',0), orient=ID, color=GOLD)
    col2 = b.attach('92947', to=col1.stud[0], by=('hole',0), orient=ID, color='dark brown')
    collar = b.attach('4032a', to=col2.stud[0], by=('hole',0), orient=ID, color=GOLD)
    b.attach('44375b', to=collar.stud[0], by=('hole',0), orient=ID, color=GOLD)
    # The vertical axle is concealed within the translucent sphere and column.
    axle = b.attach('3706', to=collar.cross[0], by=('axle',0), orient=spin((0,0,1),90), slide=49, color='trans clear')
    b.attach('4412', to=axle.axle[0], by=('cross',0), orient=spin((1,0,0),180), slide=-25, color='trans light blue')
    b.attach('4412', to=axle.axle[0], by=('cross',0), orient=ID, slide=55, color='trans light blue')

    b.attach('53585', to=axle.axle[0], by=('cross',0), orient=ID, slide=15, color='white')

    return b.model

if __name__ == '__main__':
    model = build()
    assert len(parts(model)) <= 400
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=18, width=1400, height=1200)
    view(model, output / 'back.png', az=210, el=20, width=1200, height=1200)
    view(model, output / 'front.png', az=0, el=10, width=1200, height=1200)

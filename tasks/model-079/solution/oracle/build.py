"""Lap-sized love: a little monkey hugging an oversized orangutan plush.

Native LDraw coordinates, with the faces looking toward -Z.
"""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view, parts
from pathlib import Path
import numpy as np

FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)
BROWN = 'reddish brown'
ORANGE = 'orange'
CREAM = 'tan'

class Builder:
    """Place on the authored grid, recording a stud connection when available."""
    def __init__(self, name):
        self.model = Assembly(name)
        self.studs = {}
    @staticmethod
    def key(point):
        return tuple(round(float(v), 6) for v in point)
    def put(self, stem, xyz, color, orient=ID):
        pose = move(*xyz) @ orient
        result = None
        for source in connectors(stem):
            if source.kind != 'hole':
                continue
            for target in self.studs.get(self.key(pose(source.at)), []):
                if compatible(target, source) and np.allclose(pose.dir(source.axis), target.axis, atol=1e-8):
                    result = self.model.attach(stem, to=target, by=source, orient=orient, color=color)
                    assert np.allclose(result.pose.matrix, pose.matrix, atol=1e-8)
                    break
            if result is not None:
                break
        if result is None:
            result = self.model.add(stem, pose=pose, color=color)
        for kind in ('stud', 'open'):
            for c in result.connectors(kind):
                self.studs.setdefault(self.key(c.at), []).append(c)
        return result
    def on(self, stem, target, by, color, orient=ID):
        result = self.model.attach(stem, to=target, by=by, orient=orient, color=color)
        for kind in ('stud','open'):
            for c in result.connectors(kind):
                self.studs.setdefault(self.key(c.at), []).append(c)
        return result


def head(name, width, fur, monkey=False):
    b = Builder(name)
    # Four-stud-deep head; two SNOT courses supply a true 20-LDU face grid.
    base = b.put('3031' if width == 4 else '3032', (0,0,0), fur)
    for y in (-40, -80):
        for x in range(-width*10+20, width*10, 40):
            b.put('22885', (x,y,-30), fur)
        if y == -80:
            for z in (-10,10):
                b.put('3004' if width == 4 else '3010', (0,y+16,z), fur)
                for side in (-1,1):
                    b.put('87087', (side*(width*10-10),y+16,z), fur, spin(UP,side*90))
        else:
            b.put('3001' if width == 4 else '2456', (0,y+16,0), fur)
        b.put('3020' if width == 4 else '3795', (0,y+8,0), fur)
        b.put('3020' if width == 4 else '3795', (0,y,0), fur)
        b.put('3010' if width == 4 else '3009', (0,y+16,30), fur)
        b.put('3710' if width == 4 else '3666', (0,y+8,30), fur)
        b.put('3710' if width == 4 else '3666', (0,y,30), fur)
    # The front cap doubles as the ear bridge.
    b.put('3020' if width == 4 else '3795', (0,-88,0), fur)
    b.put('3710' if width == 4 else '3666', (0,-88,30), fur)
    bridge = '3460' if width == 4 else '4477'
    b.put(bridge, (0,-88,-30), fur)
    for x in range(-width*10+20, width*10,40):
        b.put('15068', (x,-88,-20), fur)
        b.put('15068', (x,-88,20), fur, spin(UP,180))
    for side in (-1,1):
        b.put('15068', (side*width*10,-44,0), fur, spin((0,0,1),side*90))
    b.put('3031' if width == 4 else '3032', (0,-40,-48), fur, FRONT)
    for side in (-1,1):
        x = side*(width*10+30)
        b.put('3005', (side*(width*10+10),-80,-30), fur)
        holder = b.put('87087', (x,-80,-30), fur)
        ear = b.on('18674', holder.open[0], ('tube',0), fur, FRONT)
        b.on('98138', ear.open[0], ('tube',0), CREAM, FRONT)
        b.put('3069b', (side*(width*10+20),-96,-30), fur)
    # Paired round brow/cheek patches and printed pupils.
    for x in (-20,20):
        eye_pad = b.put('18674', (x,-60,-56), CREAM, FRONT)
        b.on('98138p07', eye_pad.open[0], ('tube',0), 'white', FRONT)
    b.put('3020', (0,-20,-56), CREAM, FRONT)
    if monkey:
        nose_base = b.put('15573', (0,-30,-64), CREAM, FRONT)
        b.on('98138', nose_base.open[0], ('tube',0), 'dark brown', FRONT)
    else:
        b.put('1126', (0,-30,-64), 'dark tan', FRONT)
    b.put('3069bp69', (0,-10,-64), CREAM, FRONT)
    for x in (-30,30):
        b.put('11477', (x,-20,-56), CREAM, FRONT)
    if width == 6:
        # The orange cheek flanges are rounded, rather than a rectangular face border.
        for x in (-50,50):
            b.put('11477', (x,-60,-48), fur, FRONT)
            b.put('11477', (x,-20,-48), fur, FRONT @ spin(UP,180))
    return b.model, base.tube.near((0,8,0))


def build():
    b = Builder('small seated monkey')
    # A low rump and bent, tucked-out knees provide the little monkey's lap.
    b.put('3010', (0,0,70), BROWN)
    for x in (-20,20):
        b.put('11211', (x,0,90), BROWN, spin(UP,180))
    for side in (-1,1):
        b.put('2456', (side*60,0,40), BROWN, TURN)
        b.put('3003', (side*100,0,40), BROWN)
        b.put('3020', (side*80,-8,40), BROWN)
        b.put('15068', (side*100,-8,40), CREAM)
        b.put('15068', (side*60,-8,80), BROWN, spin(UP,180))
    b.put('3034', (0,-8,80), BROWN)
    for y in (-32,-56,-80,-104,-128,-152):
        if y == -104:
            b.put('3010', (0,y,70), BROWN)
            for x in (-20,20):
                b.put('11211', (x,y,90), BROWN, spin(UP,180))
        else:
            b.put('3001', (0,y,80), BROWN)
    # The living monkey has a small curling tail behind its seated rump.
    tail_mount = b.studs[b.key((-30,10,100))][0]
    b.on('43892', tail_mount, ('post',0), BROWN, spin((0,0,1),90))
    for x in (-20,20):
        b.put('93606', (x,-64,124), BROWN, spin((1,0,0),-90))
    b.put('3034', (0,-160,80), BROWN)
    for y in (-184,-208):
        if y == -184:
            b.put('3010', (0,y,70), BROWN)
            for x in (-20,20):
                b.put('11211', (x,y,90), BROWN, spin(UP,180))
        else:
            b.put('3001', (0,y,80), BROWN)
    for x in (-20,20):
        b.put('93606', (x,-144,124), BROWN, spin((1,0,0),-90))
    neck = b.put('18674', (0,-216,80), BROWN)
    monkey_head, mount = head('little monkey / tan mask',4,BROWN,True)
    b.model.attach(monkey_head, to=neck.open[0], by=mount, orient=spin(UP,12))

    monkey_builder = b
    b = Builder('large orange orangutan toy')

    # The toy's long legs are continuous builds, with rounded feet on the ground.
    for side in (-1,1):
        x = side*40
        b.put('2456', (x,0,-90), ORANGE, TURN)
        b.put('3003', (x,0,-170), ORANGE)
        b.put('3020', (x,-8,-150), ORANGE, TURN)
        b.put('93606', (x,-32,-150), ORANGE)
        b.put('24309', (x,-24,-80), ORANGE)
    # Plate stack over the rear ends of the legs builds the toy's seated pelvis.
    for y in (-8,-16,-24):
        b.put('3795', (0,y,-30), ORANGE)
    for y in (-48,-72,-96):
        b.put('3009', (0,y,-20), ORANGE)
        if y == -48:
            for x in (-20,20):
                b.put('11211', (x,y,-40), ORANGE)
            for x in (-50,50):
                b.put('3005', (x,y,-40), ORANGE)
        else:
            b.put('3009', (0,y,-40), ORANGE)
    # Two convex SNOT curves give the plush a rounded, generously stuffed tummy.
    for x in (-20,20):
        b.put('93606', (x,-68,-74), ORANGE, FRONT)
    # Long arms have round sections, a common shoulder bridge, and grounded hands.
    for side in (-1,1):
        x = side*100
        b.put('3001', (x,0,-70), ORANGE, TURN)
        b.put('3022', (x,-8,-90), ORANGE)
        b.put('3069b', (x,-8,-60), ORANGE)
        b.put('15068', (x,-8,-90), ORANGE)
        for y in (-24,-48,-72,-96):
            b.put('3941', (x,y,-30), ORANGE)
    b.put('2445', (0,-104,-30), ORANGE)
    b.put('3020', (0,-112,-30), ORANGE)
    for side in (-1,1):
        b.put('15068', (side*100,-104,-30), ORANGE)
        b.put('3069b', (side*70,-112,-30), ORANGE, TURN)
    orangutan_head, _ = head('oversized orangutan / cream muzzle',6,ORANGE)
    b.model.add(orangutan_head, pose=move(0,-120,-30))

    toy_builder = b
    b = monkey_builder

    # Brown arms come down from the shoulders, bend forward, then turn inward.
    for side in (-1,1):
        x = side*70
        for y in (-152,-128,-104):
            b.put('3062b', (x,y,70), BROWN)
        b.put('3460', (x,-80,0), BROWN, TURN)
        for z in (-20,20):
            b.put('11477', (x,-80,z), BROWN)
        for z in (-50,50):
            b.put('3070b', (x,-88,z), BROWN)
        hand = b.put('3023', (side*60,-88,-70), BROWN)
        for finger in hand.stud:
            b.on('11477', finger, ('hole',0), CREAM)
    scene = Assembly('A hug bigger than me')
    scene.add(b.model, pose=move(0,0,-10))
    scene.add(toy_builder.model)
    return scene

if __name__ == '__main__':
    model = build()
    if len(parts(model)) > 400:
        raise ValueError('The set exceeds the 400-piece limit')
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=35, el=20)

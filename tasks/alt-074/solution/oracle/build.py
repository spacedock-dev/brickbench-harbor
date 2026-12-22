"""Crocodile Creek: a timber footbridge and its two wild residents."""
from pathlib import Path

from brickagent import Assembly, UP, move, spin, connectors, compatible, placement, check, view


class Builder:
    """Seat a requested grid pose on an existing connector, recording the join."""
    def __init__(self, name):
        self.model = Assembly(name)
        self.receivers = []

    def put(self, stem, color, x=0, y=0, z=0, turn=0):
        orient = spin(UP, turn)
        wanted = move(20*x, y, 20*z) @ orient
        for source in connectors(stem):
            if source.type not in ('hole', 'tube') or source.axis != (0.0, 1.0, 0.0):
                continue
            expected = wanted(source.at)
            for target in reversed(self.receivers):
                if not compatible(target, source):
                    continue
                if max(abs(a-b) for a,b in zip(target.at,expected)) > .001:
                    continue
                pose = placement(target, source, orient=orient)
                if max(abs(a-b) for a,b in zip(pose.t,wanted.t)) < .001:
                    part = self.model.attach(stem, to=target, by=source, orient=orient, color=color)
                    self.receivers.extend(part.stud)
                    self.receivers.extend(part.open)
                    return part
        if self.model.children:
            raise ValueError(f'No seated connector for {stem} at {wanted.t}')
        part = self.model.add(stem, color=color, pose=wanted)
        self.receivers.extend(part.stud)
        self.receivers.extend(part.open)
        return part


def upper_jaw():
    b = Builder('raised upper jaw')
    hinge = b.put('60471', 'black')
    b.put('3021','green',z=1,y=-8,turn=90)
    b.put('3004','dark green',z=1,y=-32)
    for x in (-.5,.5):
        eye = b.put('4070','green',x=x,z=0,y=-32,turn=270 if x<0 else 90)
        b.model.attach('98138p07',to=eye.open[0],by=('tube',0),color='white')
    # The broad end tapers down to a blunt crocodile nose.
    b.put('3039','green',z=2,y=-32,turn=180)
    return b.model, hinge.hinge[0]


def build():
    b = Builder('Crocodile Creek')
    b.put('91405','bright green')
    # One continuous four-stud-wide stream, with a lighter pool downstream.
    for z in (-6,-2,2):
        b.put('3031','blue',z=z,y=-8)
    for z in (5,7):
        b.put('3020','medium azure',z=z,y=-8)
    b.put('3028','bright green',x=-5,z=0,y=-8,turn=90)
    b.put('3031','bright green',x=6,z=0,y=-8)
    for z in (-1,1):
        b.put('3022','tan',x=3,z=z,y=-8)

    # Broad masonry feet and timber trestles. All four reach the same height.
    for x in (-3,3):
        for z in (-1,1):
            b.put('3003','dark tan',x=x,z=z,y=-32)
            b.put('3002','reddish brown',x=x+(.5 if x>0 else -.5),z=z,y=-56)
        for z in (-1.5,1.5):
            for y in (-80,-104):
                b.put('30136','dark orange',x=x,z=z,y=y)
    for x in (-4,4):
        for z in (-1.5,1.5):
            b.put('3010','reddish brown',x=x,z=z,y=-128)
    for z in (-1,1):
        b.put('3795','reddish brown',z=z,y=-136)
    # Tan planks extend the deck onto both banks.
    for x in (-4,4):
        b.put('3020','tan',x=x,z=0,y=-136,turn=90)
    for x in (-5.5,5.5):
        for z in (-1,1):
            b.put('3023b','tan',x=x,z=z,y=-136,turn=90)
    # Slender posts leave the rail openings clear above the water.
    for x in (-2.5,2.5):
        for z in (-1.5,1.5):
            for y in (-160,-184):
                b.put('3005','medium nougat',x=x,z=z,y=y)
    for z in (-1.5,1.5):
        b.put('3009','dark orange',z=z,y=-208)

    # The crocodile is anchored in the stream, not floating above it.
    for z in (-3,1):
        b.put('3001','green',z=z,y=-32,turn=90)
    for x in (-1.5,1.5):
        for z in (0,2):
            b.put('3004','dark green',x=x,z=z,y=-32,turn=90)
            b.put('85984','green',x=x,z=z,y=-32,turn=90 if x<0 else 270)
    # Back ridges and a tapered tail.
    for z in (-.5,1.5):
        b.put('3039','green',z=z,y=-56,turn=180)
    b.put('3003','green',z=4,y=-32)
    for x in (-.5,.5):
        b.put('3040b','green',x=x,z=4.5,y=-56,turn=180)
    b.put('3040b','green',x=.5,z=6.5,y=-32,turn=180)
    # A thin lower jaw with two broad fangs and a pink mouth lining.
    b.put('3021','green',z=-5.5,y=-40,turn=90)
    for x in (-.5,.5):
        b.put('3040b','white',x=x,z=-5.5,y=-64)
        b.put('54200','dark pink',x=x,z=-4.5,y=-40)
    hinge = b.put('92582','black',z=-3,y=-40,turn=90)
    jaw, joint = upper_jaw()
    b.model.attach(jaw,to=hinge.hinge[0],by=joint,
                   orient=spin((1,0,0),-45) @ spin(UP,180))

    # A compact white bird with a black eye mask and an orange pointed bill.
    b.put('6141','reddish brown',x=.5,z=-1.5,y=-216)
    b.put('3004','white',x=.5,z=-1,y=-240,turn=90)
    neck = b.put('47905','black',x=.5,z=-1.5,y=-264)
    head = b.model.attach('47905',to=neck.open[0],by=('hole',0),
                          orient=spin((1,0,0),90) @ spin(UP,90),color='black')
    for stud in head.open:
        b.model.attach('98138p07',to=stud,by=('tube',0),color='white')
    b.model.attach('59900',to=head.stud[0],by=('tube',0),color='trans orange')
    b.put('3069b','white',x=.5,z=-1.5,y=-272,turn=90)
    b.put('3069b','white',x=.5,z=0,y=-248,turn=90)

    for x,z in ((-1.5,-6),(1.5,-4),(-1.5,6),(1.5,7)):
        b.put('3023b','dark azure',x=x,z=z,y=-16,turn=90)

    # Riparian plants and stepping stones frame the main subjects.
    for x,z in ((-5.5,-4.5),(-6.5,4.5),(6.5,6.5)):
        y = -32 if x<0 else -24
        plant = b.put('4727','bright green',x=x,z=z,y=y)
        b.model.attach('33291',to=plant.open[0],by=('tube',0),color='bright light orange')
    for x,z in ((-6,-1),(-6,1)):
        b.put('3068b','dark tan',x=x,z=z,y=-16)
    for x,z in ((6,-4),(6,4)):
        b.put('3003','medium nougat',x=x,z=z,y=-24)
        b.put('3068b','dark tan',x=x,z=z,y=-32)
    return b.model


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=330, el=25)
    view(model, output / 'back.png', az=150, el=30)

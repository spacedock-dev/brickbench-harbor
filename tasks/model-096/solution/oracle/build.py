"""Brick-built folk dancer: a squat kick on a parquet display plinth."""
from pathlib import Path
from brickagent import Assembly, ID, UP, Pose, move, spin, connectors, check, view, parts

FACE = spin((1, 0, 0), 90)

class Builder:
    """Place a specified frame by an exact available stud connection."""
    def __init__(self, model):
        self.model = model
        self.studs = {}
    def record(self, occurrence):
        for kind in ('stud', 'open'):
            for c in getattr(occurrence, kind):
                key = tuple(round(v, 6) for v in (*c.at, *c.axis))
                self.studs[key] = c
        return occurrence
    def put(self, stem, pose, color):
        for kind in ('hole', 'tube'):
            for i, c in enumerate(connectors(stem, kind)):
                key = tuple(round(v, 6) for v in (*pose(c.at), *pose.dir(c.axis)))
                if key in self.studs:
                    target = self.studs[key]
                    p = self.model.attach(stem, to=target, by=(kind, i), orient=Pose(pose.rot), color=color)
                    return self.record(p)
        raise ValueError(f'No stud beneath {stem} at {pose.t}')
    def rect(self, stem, w, d, x, z, h, color, turn=0):
        return self.put(stem, move(20*(x+(w-1)/2), -8*h, 20*(z+(d-1)/2)) @ spin(UP, turn), color)
    def on(self, stem, to, by=('hole',0), orient=ID, color='dark green'):
        return self.record(self.model.attach(stem, to=to, by=by, orient=orient, color=color))

def folded_arm(name, reverse=False):
    arm = Assembly(name)
    b = Builder(arm)
    bar = b.record(arm.add('3666', color='dark green')) # plate 1x6
    # Rounded sleeve, narrow cuff, and a hand tucked against the opposite elbow.
    for center in ((0,40) if reverse else (-40,0)):
        high = center+10 if reverse else center-10
        b.rect('3024',1,1,high/20,0,1,'dark green')
        b.put('11477',move(center,0,0) @ spin(UP,-90 if reverse else 90),'dark green')
    b.rect('3070b',1,1,-1.5 if reverse else 1.5,0,1,'green')
    b.rect('25269',1,1,-2.5 if reverse else 2.5,0,1,'tan',turn=180 if reverse else 0)
    return arm, bar.hole[0 if not reverse else -1]

def build():
    scene = Assembly('The squat-kick dancer')
    b = Builder(scene)
    # Black, two-layer plinth. The central upper plate locks all four lower quadrants.
    for x in (-8,0):
        for z in (-8,0):
            p = scene.add('41539', pose=move(20*(x+3.5),0,20*(z+3.5)), color='black')
            b.record(p)
    b.rect('41539',8,8,-4,-4,1,'reddish brown')
    for x in (-8,4):
        b.rect('3035',4,8,x,-4,1,'reddish brown',90)
    for x in (-8,0):
        for z in (-8,4):
            b.rect('3035',8,4,x,z,1,'reddish brown')
    # Leave live studs only under the two boots.
    foot_cells = {(x,z) for x in (-4,-3) for z in range(1,5)} | {(x,z) for x in (1,2) for z in range(-7,-4)}
    for z in range(-8,8):
        for x in range(-8,8,4):
            cells = [(xx,z) for xx in range(x,x+4)]
            edge = z in (-8,7)
            c = 'dark brown' if edge else ('medium nougat' if (z+x//4)%3 else 'dark tan')
            if any(p in foot_cells for p in cells):
                for xx,zz in cells:
                    if (xx,zz) not in foot_cells:
                        b.rect('3070b',1,1,xx,zz,2,c)
            else:
                b.rect('2431',4,1,x,z,2,c)
    # Weight-bearing folded leg and its short, round-toed boot.
    b.rect('3020',2,4,-4,1,2,'black',90)
    b.rect('3020',2,4,-4,1,3,'black',90)
    b.rect('3003',2,2,-4,3,6,'black')
    b.put('3039',move(-70,-48,40),'black')
    # The other boot is thrust far forward, with a broad toe and a high cuff.
    b.rect('3021',2,3,1,-7,2,'black',90)
    b.put('3039',move(30,-40,-120),'black')
    b.rect('3004',2,1,1,-5,5,'black')
    b.rect('3069b',2,1,1,-6,6,'black')
    b.rect('3034',2,8,1,-5,6,'dark purple',90)
    b.rect('3004',2,1,1,-5,9,'black')
    for z in (-4,-2,0):
        b.rect('3004',1,2,1,z,9,'dark purple',90)
        cloth = b.rect('11211',1,2,2,z,9,'dark purple',90)
        side = spin((0,0,1),90)
        b.on('3024',to=cloth.open[1],orient=side,color='dark purple')
        b.on('15068',to=cloth.open[0],by=('hole',2),orient=side,color='dark purple')
    # Two long tiles make a clean, continuous trouser leg.
    for x in (1,2):
        b.rect('6636',1,6,x,-4,10,'dark purple',90)
    b.rect('3069b',2,1,1,-5,10,'black')
    # The supporting knee comes forward, while its boot sits behind it.
    b.rect('3020',2,4,-4,0,7,'dark purple',90)
    b.rect('3003',2,2,-4,-1,10,'dark purple')
    b.put('30602',move(-70,-80,-10),'dark purple')
    # Crosswise hip platform joins both posed legs.
    b.rect('3020',4,2,-2,2,7,'dark purple')
    b.rect('2456',6,2,-3,2,10,'dark purple')
    # Back half of the flared coat and two split front tails.
    # A bridge over the hips carries the entire coat.
    b.rect('3032',6,4,-3,2,11,'dark green')
    h = 14
    b.rect('2456',6,2,-3,4,h,'dark green')
    for x in (-3,1):
        tail_mount = b.rect('11211',2,1,x,2,h,'dark green')
        b.rect('3004',2,1,x,3,h,'dark green')
        b.on('22385' if x==-3 else '3068b',to=tail_mount.open[0],by=('hole',0),orient=FACE,color='dark green')
    b.rect('3004',2,1,-1,3,h,'dark green')
    # Sloped side panels taper the flared coat toward the sash.
    for z in (2,4):
        b.put('3039', move(-40,-136,20*(z+.5)) @ spin(UP,-90),'dark green')
        b.put('3039', move(20,-136,20*(z+.5)) @ spin(UP,90),'dark green')
    b.rect('3001',2,4,-1,2,17,'dark green',90)
    # Upper skirt ties the tails into a continuous waist; red wraps all four sides.
    b.rect('3031',4,4,-2,2,18,'dark green')
    b.rect('3031',4,4,-2,2,19,'red')
    b.rect('3710',4,1,-3,2,20,'red')
    sash_mount = b.rect('99781',2,1,1,2,20,'red')
    b.rect('3666',6,1,-3,3,20,'red')
    b.rect('3795',6,2,-3,4,20,'red')
    knot = b.on('6141',to=sash_mount.open[1],by=('tube',0),orient=FACE,color='red')
    b.on('63864',to=knot.stud[0],by=('hole',2),orient=FACE @ spin(UP,90),color='red')
    # Torso has front-facing studs for folded arms and beard clearance.
    fronts = {}
    for h in (23,26,29):
        for x in range(-3,3):
            fronts[x,h] = b.rect('87087',1,1,x,2,h,'dark green')
        b.rect('3009',6,1,-3,3,h,'dark green')
        b.rect('2456',6,2,-3,4,h,'dark green')
    # Smooth outer lapels and a pair of small brass coat buttons.
    for x in (-3,2):
        mount = b.on('3024',to=fronts[x,29].open[0],orient=FACE)
        b.on('3069b',to=mount.stud[0],by=('hole',0),orient=FACE @ spin(UP,90))
    for x in (-1,0):
        b.on('98138',to=fronts[x,26].open[0],by=('tube',0),orient=FACE,color='pearl gold')
    # Sleeves curve over the outside of the torso at the shoulders.
    b.rect('3032',6,4,-3,2,30,'dark green')
    for x in (-4,3):
        # A projecting plate from the torso supports each shoulder cap.
        b.rect('3023',2,1,x if x==-4 else 2,3,31,'dark green')
        b.rect('3023',2,1,x if x==-4 else 2,4,31,'dark green')
        b.rect('3024',1,1,x,4,32,'dark green')
        b.put('11477',move(20*x,-248,70),'dark green')
    # Thin collar and neck.
    b.rect('3020',4,2,-2,3,31,'black')
    b.rect('6636',6,1,-3,5,31,'dark green')
    for x in (-2,0):
        b.rect('3021',2,3,x,2,32,'tan',90)
    # Crossed forearms: opposite angles, spaced to clear both rounded sleeves.
    left, anchor = folded_arm('Left folded sleeve')
    left_spacer = b.on('3024',to=fronts[-3,23].open[0],orient=FACE)
    scene.attach(left, to=left_spacer.stud[0], by=anchor,
                     orient=spin((0,0,1),-15) @ FACE)
    right, anchor = folded_arm('Right folded sleeve', True)
    spacer = b.on('3024',to=fronts[2,23].open[0],orient=FACE)
    spacer = b.on('3024',to=spacer.stud[0],orient=FACE)
    spacer = b.on('3024',to=spacer.stud[0],orient=FACE)
    spacer = b.on('3024',to=spacer.stud[0],orient=FACE)
    scene.attach(right,to=spacer.stud[0],by=anchor,orient=spin((0,0,1),15) @ FACE)
    # Compact tan head, with an expressive stud-built face.
    faces = {}
    for h in (35,38):
        for x in range(-2,2):
            faces[x,h] = b.rect('87087',1,1,x,2,h,'tan')
        b.rect('3001',4,2,-2,3,h,'tan')
    # Half-stud spacing keeps the eyes separate and centered around the nose.
    for x in (-2,0):
        eye_mount = b.on('15573',to=faces[x,38].open[0],by=('hole',0),orient=FACE,color='tan')
        b.on('98138',to=eye_mount.open[0],by=('tube',0),orient=FACE,color='black')
    # Beard: layered downward strands; outer strands shorter than the central pair.
    crown = b.on('3020',to=faces[-2,35].open[0],by=('hole',1),orient=FACE,color='reddish brown')
    strand_orient = FACE @ spin(UP,180)
    for i in (0,6):
        b.on('11477',to=crown.stud[i+1],by=('hole',1),orient=strand_orient,color='dark brown')
    for i in (2,4):
        b.on('11477',to=crown.stud[i],by=('hole',1),orient=strand_orient,color='reddish brown')
    # The nose sits between the eyes, just below them, on a half-stud jumper.
    bridge = b.on('15573',to=crown.stud[3],by=('hole',0),orient=FACE,color='reddish brown')
    b.on('54200',to=bridge.open[0],orient=FACE @ spin(UP,180),color='tan')
    # Fur hat brim, cylindrical crown, and a staggered textured top.
    b.rect('3032',6,4,-3,2,39,'black')
    for x in (-3,2):
        for z in (2,3,4,5):
            b.rect('6141',1,1,x,z,40,'black')
    for x in (-2,-1,0,1):
        for z in (2,5):
            b.rect('6141',1,1,x,z,40,'black')
    for x in (-3,-1,1):
        for z in (2,4):
            b.rect('3941',2,2,x,z,43,'black')
    b.rect('3032',6,4,-3,2,44,'black')
    for x in range(-3,3):
        for z in range(2,6):
            if x in (-3,2) or z in (2,5):
                b.rect('54200',1,1,x,z,44,'dark brown' if (x+z)%7==0 else 'black',turn=180 if z>=4 else 0)
            else:
                b.rect('3070b',1,1,x,z,45,'black')
    return scene

if __name__ == '__main__':
    model = build()
    check(model)
    assert len(parts(model)) <= 400
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=18, width=1200, height=1200)

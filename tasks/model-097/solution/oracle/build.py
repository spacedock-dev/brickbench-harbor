from pathlib import Path

from brickagent import Assembly, UP, move, spin, connectors, compatible, check, view

# Native LDraw units: 20 per stud, 8 per plate, negative Y is up.
ICE = 'trans light blue'
FUR = 'dark tan'
LIGHT = 'tan'
DARK = 'reddish brown'

class Builder:
    """Place the authored layout and record exact stud joins where available."""
    def __init__(self):
        self.model = Assembly('Frozen temptation')
        self.studs = {}
    def register(self, p):
        for typ in ('stud','open'):
            for c in getattr(p, typ):
                self.studs.setdefault(tuple(round(v,6) for v in c.at), []).append(c)
        return p
    def put(self, stem, x, y, z, col, rot=0, orient=None):
        ori = orient if orient is not None else spin(UP, rot)
        pose = move(x,y,z) @ ori
        for c in connectors(stem):
            if c.kind != 'hole': continue
            point = tuple(round(v,6) for v in pose(c.at))
            for target in self.studs.get(point, []):
                if compatible(target,c):
                    try:
                        p = self.model.attach(stem, to=target, by=(c.type,c.index), orient=ori, color=col)
                        if any(abs(a-b)>1e-6 for a,b in zip(p.pose.t,pose.t)):
                            raise ValueError('Unexpected mount')
                        return self.register(p)
                    except ValueError:
                        pass
        return self.register(self.model.add(stem, pose=pose, color=col))
    def attach(self,stem,to,by,col,**kw):
        return self.register(self.model.attach(stem,to=to,by=by,color=col,**kw))


def build():
    b = Builder()
    p = b.put
    # Thin water-blue foundation. Its projecting lobes form the meltwater pool.
    p('3028',-20,0,0,'light aqua')
    for z in (-80,80): p('2445',-20,0,z,'light aqua') # 2 x 12
    p('3036',180,0,0,'light aqua')
    # Transparent meltwater strips extend around the front and back corners.
    for z in (-90,90): p('3710',100,-8,z,ICE)
    # The ice shell: thin clear faces, thick icy corners, and a closed cap.
    for z in (-70,70):
        for x in (-80,40): p('59349',x,-120,z,'trans clear' if z==-70 else ICE,rot=180 if z==70 else 0)
        for x in (-100,-20,60): p('4215b',x,-192,z,'trans clear' if z==-70 else ICE,rot=180 if z==70 else 0)
    p('59349',-130,-120,0,ICE,rot=90)
    # Upper left face is 6 studs wide, assembled from 4 + 2.
    p('4215b',-130,-192,-20,ICE,rot=90)
    for y in (-144,-168,-192): p('3004',-130,y,40,ICE,rot=90)
    # Right face has a thawed 2-stud opening below its uninterrupted upper sheet.
    for z in (10,30,50):
        for y in (-24,-48,-72): p('3005',110,y,z,ICE)
    # The sill remains below the reaching wrist.
    p('3005',110,-24,-30,ICE)
    p('59349',110,-192,0,ICE,rot=90)
    for z in (-70,70):
        for y in range(-24,-217,-24): p('3005',110,y,z,ICE)
    # One final course gives the ears room below the lid.
    for z in (-70,70):
        for x in (-80,40): p('3009',x,-216,z,ICE)
    for x in (-130,110): p('3009',x,-216,0,ICE,rot=90)
    # Clear cap spans the perimeter panels.
    for x in (-100,-20,60): p('3035',x,-224,0,ICE,rot=90)
    p('3460',110,-224,0,ICE,rot=90)
    # Faceted sheen along the top edges.
    for z in (-60,60):
        for x in (-120,-80,-40,0,40,80):
            p('15068',x,-224,z,ICE,rot=180 if z==60 else 0)
    for x in (-120,-80,-40,0,40,80): p('3068b',x,-232,0,ICE)

    # Squirrel's haunches and feet. The warmer belly faces the acorn.
    for z in (-30,30):
        p('3023',20,-8,z,DARK)
        p('11477',20,-8,z,FUR,rot=90)
    p('3001',0,-24,0,FUR)
    bodyfront=p('30414',0,-48,-10,FUR)
    p('3010',0,-48,10,FUR)
    b.attach('15068',bodyfront.open[0],('hole',2),FUR)
    b.attach('11477',bodyfront.open[3],('hole',1),LIGHT)
    b.attach('3070b',bodyfront.open[2],('hole',0),LIGHT)
    p('3002',-30,-72,0,FUR)
    p('3003',0,-96,0,FUR)
    # Tan chest inset faces forward.
    chest=p('87087',10,-72,-10,LIGHT)
    # The arm is built sideways, preserving a narrow wrist at the thawed hole.
    shoulder=b.attach('6141',chest.open[0],('tube',0),FUR)
    shoulder=b.attach('6141',shoulder.stud[0],('tube',0),FUR)
    arm=b.attach('3460',shoulder.stud[0],('hole',0),FUR,orient=spin((1,0,0),90))
    paw=b.attach('3022',arm.stud[-1],('hole',0),LIGHT,orient=spin((1,0,0),90))
    for i in (2,3):
        finger=b.attach('35480',paw.stud[i],('hole',0),LIGHT,orient=spin((1,0,0),90))
        b.attach('98138',finger.open[-1],('tube',0),LIGHT)

    b.attach('49668',paw.stud[0],('hole',0),LIGHT,orient=spin((1,0,0),90))

    # Neck and large head, with a narrow long muzzle aimed at the prize.
    p('3003',20,-120,0,FUR)
    p('3001',0,-144,0,FUR,rot=90)
    eye_front = p('87087',10,-168,-30,FUR,rot=90)
    eye_back = p('87087',10,-168,30,FUR,rot=90)
    for holder in (eye_front,eye_back):
        # Brown eye rim, convex white sclera, and oversized black pupil.
        rim=b.attach('18674',holder.open[0],('tube',0),DARK)
        white=b.attach('4740',rim.open[0],('tube',0),'white')
        b.attach('98138',white.open[0],('tube',0),'black')
    p('3020',0,-176,0,FUR,rot=90)
    for z in (-10,10): p('11477',0,-176,z,FUR,rot=90)
    # Two pointed ears behind the eyes.
    for z in (-30,30): p('3040b',10,-200,z,FUR,rot=270)
    # A tapered upper muzzle sits over the long tan lower jaw.
    p('3020',60,-128,0,LIGHT)
    p('3039',50,-152,0,FUR,rot=90)
    nose=p('87087',90,-152,-10,DARK,rot=90)
    nosepad=b.attach('35480',nose.open[0],('hole',0),'black',
                     orient=spin(UP,90) @ spin((1,0,0),90))
    for stud in nosepad.open: b.attach('98138',stud,('tube',0),'black')
    p('3005',90,-152,10,DARK)
    # Long saber fangs hang from each side of the mouth.
    for z, rot in ((-10,0),(10,180)):
        mount=p('87087',50,-120,z,LIGHT,rot=rot)
        b.attach('49668',mount.open[0],('hole',0),'white',
                 orient=spin((1,0,0),90) if z==-10 else spin((1,0,0),-90) @ spin(UP,180))

    # Bushy curled tail: a broad rising plume with an open curl under the tip.
    tailbase=p('11211',-60,-24,-10,DARK)
    p('3004',-60,-24,10,DARK)
    b.attach('15068',tailbase.open[0],('hole',2),FUR)
    p('3002',-70,-48,0,DARK)
    for y in (-72,-96,-120):
        p('3004',-70,y,0,DARK,rot=90)
    p('3002',-70,-144,0,DARK)
    tailcurl=p('30414',-60,-168,-10,DARK)
    p('3010',-60,-168,10,DARK)
    b.attach('11477',tailcurl.open[-1],('hole',1),FUR)
    p('3022',-40,-176,0,FUR)
    p('15068',-40,-176,0,FUR,rot=90)
    # Curved fur surfaces, with a lighter longitudinal stripe.
    for y in (-72,-96,-120):
        for z, rot in ((-10,0),(10,180)):
            holder=p('87087',-90,y,z,DARK,rot=rot)
            if y in (-72,-120): b.attach('15068',holder.open[0],('hole',2),FUR)
    p('15068',-80,-168,0,FUR,rot=270)

    # Acorn lies on its side, with a low brown stem, dark cap, and rounded nut.
    p('3024',210,-8,-50,ICE)
    p('6141',210,-16,-50,'dark brown')
    stem=p('87087',210,-40,-50,'dark brown',rot=90)
    cap=b.attach('4740',stem.open[0],('tube',0),'dark brown',orient=spin((0,0,1),90))
    nut=b.attach('98100',cap.open[0],('tube',0),'reddish brown',orient=spin((0,0,1),90))
    b.attach('6908',nut.open[0],('hole',0),'reddish brown')

    # Flat meltwater along the lower perimeter, plus little detached droplets.
    for z in (-90,90):
        for x in range(-120,61,40):
            if x in (-120,-40,40): p('14769',x,-8,z+(10 if z>0 else -10),ICE)
            else: p('3069b',x,-8,z,ICE)
    for x in (160,200,240):
        for z in (-50,50):
            if (x,z)!=(200,-50): p('14769',x,-8,z+(10 if z>0 else -10),ICE)
    for x in (140,180,220):
        p('3068b',x,-8,0,ICE)
    for x in (140,180,220,260):
        for z in (-30,30): p('3069b',x,-8,z,ICE)
    p('3069b',120,-8,-50,ICE)
    p('14769',260,-8,0,ICE)
    for z in (-90,90): p('98138',150,0,z,ICE)
    return b.model

if __name__ == '__main__':
    model=build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=145,el=18)

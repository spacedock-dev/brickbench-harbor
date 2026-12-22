"""Captain Rivet: a 263-piece brick-built robot pirate.

Coordinates are native LDraw units, with -Y upward and -Z facing front.
Import build() to construct the model; running the file validates and exports it.
"""

from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, parts, connectors, compatible
from brickagent.joints import placement

FRONT = spin((1,0,0),90)
VERT = spin((0,0,1),90) @ FRONT

class Builder:
    """Seat parts through exact connectors at their designed positions.

    Some parts precede their bridging plates; these are placed with add() and
    become connected when those plates are added later.
    """
    def __init__(self, name):
        self.m = Assembly(name)
        self.studs = []
        self.holes = []
    def put(self, stem, x=0,y=0,z=0, color='red', rot=ID):
        pose = move(x,y,z) @ rot
        proto = Assembly('probe').add(stem,pose=pose)
        found = None
        for typ, targets in [('hole',self.studs),('tube',self.studs),('stud',self.holes),('open',self.holes)]:
            for source in proto.connectors(typ):
                for target in reversed(targets):
                    if sum((a-b)**2 for a,b in zip(source.at,target.at)) < .00001 and compatible(target,source):
                        try:
                            p=placement(target,connectors(stem,typ)[int(source.address.split('[')[1][:-1])],orient=rot)
                            if sum((a-b)**2 for a,b in zip(p.t,pose.t)) < .00001:
                                found=(target,(typ,int(source.address.split('[')[1][:-1])))
                                break
                        except ValueError: pass
                if found: break
            if found: break
        if found:
            obj=self.m.attach(stem,to=found[0],by=found[1],orient=rot,color=color)
        else:
            obj=self.m.add(stem,pose=pose,color=color)
        self.studs.extend(obj.stud); self.studs.extend(obj.open)
        self.holes.extend(obj.hole); self.holes.extend(obj.tube)
        return obj
    def on(self,stem,target,by,color='red',rot=None):
        obj=self.m.attach(stem,to=target,by=by,orient=rot,color=color)
        self.studs.extend(obj.stud);self.studs.extend(obj.open)
        self.holes.extend(obj.hole);self.holes.extend(obj.tube)
        return obj

def build():
    b=Builder('Captain Rivet - the Iron Corsair')
    # Broad steel boots and three short piston sections.
    for x in (-60,60):
        b.put('3032',x,0,0,'dark bluish gray',spin(UP,90))
        b.put('3031',x,-8,0,'light bluish gray')
        b.put('15068',x-20,-8,-40,'dark bluish gray',spin(UP,180))
        b.put('15068',x+20,-8,-40,'dark bluish gray',spin(UP,180))
        for y,c in [(-32,'dark bluish gray'),(-56,'light bluish gray'),(-80,'dark bluish gray')]:
            b.put('3941',x,y,0,c)
        b.put('4032a',x,-88,0,'pearl gold')
        b.put('2431',x,-8,50,'dark bluish gray')
        for dx in (-30,30): b.put('3069b',x+dx,-16,20,'dark bluish gray',spin(UP,90))
    # The interlocked waist connects both legs.
    b.put('3028',0,-96,0,'dark red')
    # Oval coat: four quarter cylinders around a six-stud straight middle.
    for y in (-120,-144,-168,-192,-216,-240):
        for x,a in [(60,0),(60,90),(-60,180),(-60,270)]:
            # Native quarter runs +X, -Z. Opposite quarters share their radial edges.
            # 90 degree rotation sends +X to +Z.
            b.put('2577',x,y,0,'red',spin(UP,a))
        for z in (-40,0,40): b.put('2456',0,y,z,'red')
        if y == -168:
            b.put('30414',-20,y,70,'red',spin(UP,180))
            b.put('11211',40,y,70,'red',spin(UP,180))
        else: b.put('3009',0,y,70,'red')
        b.put('30414' if y in (-120,-168,-216) else '3010',-20,y,-70,'red')
        b.put('11211' if y in (-120,-168,-216) else '3004',40,y,-70,'red')
    # The coat's two gold edges and double-breasted white buttons.
    for x in (-50,50):
        b.put('6141',x,-158,-88,'pearl gold',FRONT)
        b.put('4162',x,-168,-96,'pearl gold',VERT)
    for y in (-120,-168,-216):
        for x in (-20,20): b.put('14769',x,y,-88,'white',FRONT)
    # Smooth shoulder crown; the central bricks carry the neck.
    for x,a in [(60,0),(60,90),(-60,180),(-60,270)]:
        b.put('5651',x,-264,0,'red',spin(UP,a))
    for z in (-40,0,40): b.put('2456',0,-264,z,'red')
    b.put('3009',0,-264,70,'red')
    b.put('3009',0,-264,-70,'red')
    for zz in (-60,60):
        b.put('3795',0,-272,zz,'pearl gold')
        for dz in (-10,10): b.put('6636',0,-280,zz+dz,'pearl gold')
    # Arms hang from sturdy two-stud-wide shoulder bridges.
    for side in (-1,1):
        x=side*180
        b.put('3795',side*100,-272,0,'pearl gold')
        for zz in (-10,10): b.put('2431',side*100,-280,zz,'pearl gold')
        for xx in (50,150): b.put('3069b',side*xx,-280,0,'pearl gold',spin(UP,90))
        for y in (-264,-240): b.put('87081',x,y,0,'red')
        b.put('14769',x,-272,0,'red')
        for angle in ((0,90) if side>0 else (180,270)):
            r=spin(UP,angle); off=r((-10,0,10))
            b.put('27925',x-off[0],-272,-off[2],'red',r)
        for zz in (-30,30): b.put('98138',x-side*10,-272,zz,'pearl gold')
        b.put('3941',x,-216,0,'light bluish gray')
        b.put('87081',x,-192,0,'red')
        b.put('60474',x,-168,0,'pearl gold')
        b.put('3941',x,-160,0,'light bluish gray')
        # Squared gauntlet, individual knuckles, four long fingers and a thumb.
        b.put('3001',x,-136,0,'dark bluish gray')
        palm=b.put('30414',x,-136,-30,'dark bluish gray')
        b.put('3010',x,-136,30,'dark bluish gray')
        b.put('3031',x,-112,0,'dark bluish gray')
        for dx in (-30,-10,10,30):
            b.put('3062b',x+dx,-104,-10,'light bluish gray')
            b.put('3062b',x+dx,-80,-10,'dark bluish gray')
        for i,stud in enumerate(palm.open):
            if i != (0 if side<0 else 3): b.on('98138',stud,('tube',0),'light bluish gray')
        b.on('3062b',palm.open[0 if side<0 else 3],('tube',0),'light bluish gray',FRONT)
    # Gear-like collar and the compact red robot head.
    b.put('3031',0,-272,0,'pearl gold')
    b.put('6222',0,-296,0,'dark bluish gray')
    b.put('3032',0,-304,0,'red')
    for y in (-328,-352):
        b.put('3001',0,y,0,'red')
        if y == -328: b.put('30414',0,y,-30,'red')
        else:
            for xx in (-30,-10,10,30): b.put('87087' if abs(xx)==30 else '3005',xx,y,-30,'red')
        for x in (-50,50): b.put('3004',x,y,0,'red',spin(UP,90))
    # Single luminous eye, with a black patch on the other side.
    eye=b.put('3062b',-30,-342,-64,'light bluish gray',FRONT)
    b.on('98138',eye.open[0],('tube',0),'medium azure')
    b.put('98138',30,-342,-48,'black',FRONT)
    # Horizontal steel mustache, tapering into two long swept blades.
    # SNOT backing moves the blades clear of the face.
    b.put('3710',0,-318,-48,'dark bluish gray',FRONT)
    for dx,stem,r in [(-80,'78443',spin((0,0,1),90) @ FRONT),(80,'78444',spin((0,0,1),-90) @ FRONT)]:
        b.put(stem,dx,-308,-56,'light bluish gray',r)
    b.put('3794b',0,-318,-56,'dark bluish gray',FRONT)
    b.put('4740',0,-318,-64,'light bluish gray',FRONT)
    for side in (-1,1):
        b.put('2431',side*100,-318,-64,'light bluish gray',FRONT)
        b.put('3069b',side*40,-318,-64,'light bluish gray',FRONT)
        b.put('98138',side*30,-298,-64,'light bluish gray',FRONT)
    # A broad bicorne brim, a real crown behind the sculpted front.
    b.put('3032',0,-360,0,'dark red')
    for x in (-120,120): b.put('3032',x,-360,0,'dark red')
    for x in (-120,-40,40,120): b.put('3020',x,-368,-20,'pearl gold')
    for x in (-40,40): b.put('3001',x,-392,0,'red')
    for x in (-40,40): b.put('3010',x,-392,-30,'red')
    for x in (-90,90): b.put('87087',x,-392,-30,'red')
    for x in (-20,20): b.put('3003',x,-416,0,'red')
    b.put('3010',0,-416,-30,'red')
    b.put('30414',0,-440,-30,'red')
    b.put('3001',0,-440,0,'red')
    b.put('3710',0,-448,10,'red')
    for xx in (-20,20): b.put('15068',xx,-440,0,'red')
    for xx,angle in ((-50,270),(50,90)):
        b.put('3039',xx,-416,0,'red',spin(UP,angle))
        b.put('3069b',xx,-424,0,'red',spin(UP,90))
    # Rear crown echoes the round front, enclosing the structural core.
    for xx in (-120,-40,40,120): b.put('3020',xx,-368,20,'pearl gold')
    for xx in (-40,40): b.put('3010',xx,-392,30,'red')
    b.put('3010',0,-416,30,'red')
    b.put('30414',0,-440,30,'red',spin(UP,180))
    b.put('11213',0,-420,48,'red',spin((1,0,0),-90))
    # Central panel and long tapered wings of the captain's hat.
    b.put('11213',0,-420,-48,'red',FRONT)
    for x,stem,r in [(-120,'54384',spin((0,0,1),90) @ FRONT),(120,'54383',spin((0,0,1),-90) @ FRONT)]:
        b.put(stem,x,-382,-48,'red',r)
    for side in (-1,1):
        b.put('2431',side*140,-402,-56,'pearl gold',FRONT)
        b.put('3069b',side*80,-402,-56,'pearl gold',FRONT)
        b.put('63864',side*90,-382,-56,'red',FRONT)
    # White, brick-built skull badge with black eyes and a smaller steel mustache.
    b.put('3020',0,-440,-56,'white',FRONT)
    for dx in (-30,30):
        b.put('98138',dx,-450,-64,'white',FRONT)
    for dx in (-10,10): b.put('98138',dx,-450,-64,'black',FRONT)
    b.put('3022',0,-400,-56,'white',FRONT)
    b.put('2412b',0,-390,-64,'white',FRONT)
    b.put('3069b',0,-410,-64,'white',FRONT)
    b.put('3710',0,-430,-64,'black',FRONT)
    for xx,angle in ((-20,-90),(20,90)):
        b.put('11477',xx,-430,-64,'light bluish gray',spin((0,0,1),angle) @ FRONT)
    back=spin((1,0,0),-90)
    b.put('3031',0,-148,88,'dark bluish gray',back)
    port=b.put('18674',0,-148,96,'light bluish gray',back)
    dish=b.on('3960',port.open[0],('tube',0),'dark bluish gray',back)
    b.on('4740',dish.stud[0],('tube',0),'pearl gold',back)
    for xx in (-30,30):
        for yy in (-178,-118): b.put('98138',xx,yy,96,'pearl gold',back)
    return b.m

if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    assert len(parts(model)) <= 400
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=20, el=15)
    view(model, output / 'back.png', az=210, el=20)

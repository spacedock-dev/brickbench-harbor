"""RAMPAGE ON THE ELEVATED — a cinematic, brick-built city display.
Native coordinates: street stud surface y=0, negative Y is up.
"""
from pathlib import Path
from brickagent import Assembly, ID, UP, at, move, spin, measure, connectors, check, view

BROWN = 'dark brown'
STEEL = 'dark bluish gray'
LIGHT = 'light bluish gray'

class Builder:
    """Grid construction; seat pieces through their actual underside connectors."""
    def __init__(self, name):
        self.a = Assembly(name)
        self.studs = {}
    @staticmethod
    def key(p): return tuple(round(v, 4) for v in p)
    def record(self, p):
        for kind in ('stud', 'open'):
            for c in getattr(p, kind):
                self.studs[self.key(c.at)] = c
        return p
    def place(self, stem, pose=ID, color=BROWN):
        rot = type(pose)(pose.rot)
        occ = None
        for kind in ('hole', 'tube'):
            for c in connectors(stem, kind):
                target = self.studs.get(self.key(pose(c.at)))
                if target is not None:
                    # Only conventional upright stud seats are constructed here.
                    if sum(a*b for a,b in zip(target.axis, pose.dir(c.axis))) > .999:
                        occ = self.a.attach(stem, to=target, by=(kind, c.index), orient=rot, color=color)
                        break
            if occ is not None: break
        if occ is None:
            occ = self.a.add(stem, pose=pose, color=color)
        return self.record(occ)
    def piece(self, stem, x, z, h, color=BROWN, rot=ID):
        # x/z are the left/front bounding edges in studs; h is the bottom height in LDU.
        bounds = measure(stem)
        if stem in ('22890','14418'):
            bounds=((-20,-4,-10),(20,8,10))
        if stem in ('11211','87087'):
            bounds=((bounds[0][0],bounds[0][1],-10),(bounds[1][0],bounds[1][1],10))
        corners = [rot((xx,yy,zz)) for xx in (bounds[0][0],bounds[1][0]) for yy in (bounds[0][1],bounds[1][1]) for zz in (bounds[0][2],bounds[1][2])]
        low = tuple(min(p[i] for p in corners) for i in range(3))
        high = tuple(max(p[i] for p in corners) for i in range(3))
        return self.place(stem, move(x*20-low[0], -h-high[1], z*20-low[2]) @ rot, color)
    def rect(self, x,z,w,d,h,color=BROWN,plate=False):
        # Greedy tiling, alternating seams on successive brick layers.
        table = {(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',
                 (2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',
                 (4,4):'3031',(6,6):'3958',(6,4):'3032',(8,4):'3035',(10,4):'3030',(8,6):'3036',(16,6):'3027',(16,16):'91405'} if plate else {
                 (1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',
                 (2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
        out=[]
        depth = 0
        while depth<d:
            def cover(n,dd):
                if n==0: return []
                for ww in sorted((a for a,bb in table if bb==dd and a<=n),reverse=True):
                    rest=cover(n-ww,dd)
                    if rest is not None: return [ww]+rest
                return None
            row = max(dd for ww,dd in table if dd<=d-depth and cover(w,dd) is not None)
            xx=0
            while xx<w:
                ww = cover(w-xx,row)[0]
                out.append(self.piece(table[ww,row],x+xx,z+depth,h,color))
                xx+=ww
            depth+=row
        return out
    def solid(self,x,z,w,d,start,levels,color=BROWN):
        for i in range(levels): self.rect(x,z,w,d,start+i*24,color)
    def slope(self,stem,x,z,h,color=BROWN,angle=0):
        return self.piece(stem,x,z,h,color,spin(UP,angle))


def train(name='Metropolitan passenger car',length=16,hands=False):
    b=Builder(name)
    # Flat underside at zero. Four bogie hubs are real side-mounted round plates.
    b.rect(-length/2,-3,length,6,0,STEEL,True)
    b.rect(-length/2,-3,length,6,8,'dark red')
    # Underframe equipment and bogies built underneath, joined through studs.
    for xx in ((-length/2,length/2-2) if hands else (-length/2+2,length/2-4)):
        for zz,angle in ((-3,0),(2,180)):
            holder=b.piece('11211',xx,zz,32,STEEL,spin(UP,angle))
            for c in holder.open:
                wheel=b.a.attach('6141',to=c,by=('tube',0),color='black')
                b.a.attach('98138',to=wheel.stud[0],by=('tube',0),color=LIGHT)
    # Red waistline and warm cream framed, luminous blue passenger windows.
    for zz in (-3,2):
        for xx in range(-length//2,length//2):
            if xx in (-length//2,length//2-1,-1,0):
                b.piece('3005',xx,zz,56,'tan')
                b.piece('3005',xx,zz,80,'tan')
            else:
                b.piece('3005',xx,zz,56,'trans light blue')
                b.piece('3005',xx,zz,80,'trans light blue')
    for xx in (-length/2,length/2-1):
        b.rect(xx,-2,1,4,56,'tan')
        b.rect(xx,-2,1,4,80,'tan')
    # Interior benches glimpsed through glass, and the roof ties every wall together.
    for xx in range(-length//2+2,length//2-1,3):
        b.rect(xx,-1,2,2,32,'dark red')
    b.rect(-length/2,-3,length,6,104,'tan',True)
    for zz in (-3,-1,1):
        mainlen=16 if length>=16 else 12
        b.piece('4282' if mainlen==16 else '2445',-length/2,zz,112,LIGHT)
        if length>mainlen: b.rect(-length/2+mainlen,zz,length-mainlen,2,112,LIGHT,True)
    vents=(-length/2+2,length/2-4)
    for xx in range(-length//2,length//2,2):
        b.slope('15068',xx,-3,120,LIGHT,180)
        b.slope('15068',xx,1,120,LIGHT,0)
        if xx in vents:
            b.piece('2412b',xx,-1,120,STEEL)
            b.piece('3069b',xx,0,120,LIGHT)
        else: b.piece('3068b',xx,-1,120,LIGHT)
    # Hand assemblies form a clamp around the lower car body, leaving glass visible.
    if hands:
        for xx in (-6,4):
            # palm below chassis, outward knuckles and curling fingers
            b.rect(xx,-4,4,8,-24,BROWN)
            b.rect(xx,-4,4,8,-48,BROWN)
            for fx in range(int(xx),int(xx)+4):
                for hh in (0,24,48):
                    b.piece('3062b',fx,-4,hh,BROWN)
                b.piece('98138',fx,-4,72,BROWN)
            # Thumb embraces the far side.
            b.rect(xx,3,2,1,0,BROWN)
            b.slope('15068',xx,3,16,BROWN,180)
            # Thick furred wrists extending back toward the elbows.
            b.rect(xx,4,4,3,-48,BROWN)
            b.rect(xx,4,4,3,-24,BROWN)
            b.piece('3035',xx,-4,-64,BROWN,spin(UP,90))
            b.rect(xx,-4,4,5,-56,BROWN,True)
            b.piece('3032',xx,1,-56,BROWN,spin(UP,90))
        # Joint under the left wrist, clear of the palm.
        socket=b.place('14418',move(-100,56,130) @ spin(UP,180),STEEL)
        return b.a,socket.ball[0]
    return b.a


def building(name,w,d,floors,body,accent):
    b=Builder(name)
    b.rect(0,0,w,d,0,STEEL,True)
    b.rect(0,0,w,d,8,body)
    # Floorplates, opaque structural piers and real translucent window brick courses.
    for floor in range(floors):
        h=32+floor*96
        b.rect(0,0,w,d,h,accent,True)
        for level in range(3):
            y=h+8+level*24
            for z in (0,d-1):
                x=0
                while x<w:
                    span=1 if x%3==0 or x==w-1 else min(2,w-1-x)
                    col=body if span==1 else ('trans light blue' if (x+floor)%5 else 'trans yellow')
                    b.rect(x,z,span,1,y,col)
                    x+=span
            for x in (0,w-1):
                z=1
                while z<d-1:
                    span=1 if z%3==0 else min(2,d-1-z)
                    col=body if span==1 else 'trans light blue'
                    # One-stud wide wall, rotate native 1x2 bricks when needed.
                    b.piece('3005' if span==1 else '3004',x,z,y,col,ID if span==1 else spin(UP,90))
                    z+=span
            # A compact central spine connects the two opposite walls.
            b.rect(1,d//2,w-2,1,y,body)
        b.rect(0,0,w,d,h+80,accent,True)
        b.rect(0,0,w,d,h+88,body,True)
    roof=32+96*floors
    b.rect(-1,-1,w+2,d+2,roof,accent,True)
    b.rect(0,0,w,d,roof+8,STEEL,True)
    for z in (0,d-1): b.rect(0,z,w,1,roof+16,body)
    for x in (0,w-1): b.rect(x,1,1,d-2,roof+16,body)
    # Art Deco setback crown, ducts, rooftop water tank.
    b.solid(3,3,w-6,d-6,roof+16,2,body)
    b.rect(2,2,w-4,d-4,roof+64,accent,True)
    for x in (2,w-4): b.piece('2412b',x,2,roof+72,STEEL)
    b.solid(w//2-1,d//2-1,2,2,roof+72,2,'reddish brown')
    b.piece('3942c',w//2-1,d//2-1,roof+120,STEEL)
    return b.a


def gorilla():
    b=Builder('The giant — sculpted gorilla')
    # Origin body centre is x=0; 32 studs tall, with separate sturdy feet.
    for x in (-7,1):
        b.solid(x,-8,6,9,0,2,BROWN)
        for tx in range(x,x+6,2):
            b.slope('15068',tx,-8,48,'black')
        b.solid(x+1,-5,4,6,48,4,BROWN)
        b.solid(x,-4,6,7,144,3,BROWN)
        # Fur-covered shin panels seat on the feet and bridge into the knees.
        leg_anchor=None
        for hh in (48,72,96,120):
            if hh==72:
                for sx in (x+1,x+3):
                    holder=b.piece('11211',sx,-6,hh,BROWN)
                    if leg_anchor is None: leg_anchor=holder.open[0]
            else: b.piece('3010',x+1,-6,hh,BROWN)
        b.piece('3020',x+1,-6,144,BROWN)
        fur=Builder('Rounded shin fur %s'%x)
        fur_base=fur.piece('3031',-2,-2,0,BROWN)
        fur.rect(-2,0,4,1,8,BROWN,True)
        fur.rect(-2,1,4,1,8,BROWN,True)
        fur.rect(-2,1,4,1,16,BROWN,True)
        for sx in (-2,0): fur.slope('93606',sx,-2,8,BROWN)
        b.a.attach(fur.a,to=leg_anchor,by=fur_base.hole[0],orient=spin((1,0,0),90))
    for xx in (-7,6): b.slope('11477',xx,-4,216,BROWN)
    # Hips, forward belly, expanded chest and exceptionally broad shoulders.
    b.solid(-6,-4,12,8,216,3,BROWN)
    b.solid(-7,-5,14,10,288,4,BROWN)
    b.solid(-8,-5,16,10,384,3,BROWN)
    b.solid(-10,-4,20,8,456,2,BROWN)
    b.solid(-5,-3,10,7,504,1,BROWN)
    # Rounded black chest shield, with separate pectorals and a tapered belly.
    chest=Builder('Sculpted charcoal pectorals')
    chest_base=None
    for zz in (-4,-2,0,2):
        p=chest.piece('2445',-6,zz,0,'black')
        if chest_base is None: chest_base=p
    chest.rect(-4,-2,8,1,8,'black',True)
    chest.rect(-4,-1,8,1,8,'black',True)
    chest.rect(-4,-1,8,1,16,'black',True)
    for xx in (-4,-2,0,2): chest.slope('93606',xx,-4,8,'black')
    chest.slope('93606',-5,0,8,'black',90)
    chest.slope('93606',1,0,8,'black',270)
    chest.piece('87079',-1,0,8,'black',spin(UP,90))
    for xx in (-6,5):
        chest.piece('3666',xx,-2,8,BROWN,spin(UP,90))
        for zz in (-2,0,2): chest.slope('11477',xx,zz,16,BROWN)
    chest_anchor=None
    for level in range(7):
        h=288+24*level
        for xx in range(-6,6,2):
            holder=b.piece('11211' if level==0 else '3004',xx,-6,h,BROWN)
            if level==0 and xx==-6: chest_anchor=holder.open[0]
    b.a.attach(chest.a,to=chest_anchor,by=chest_base.hole[0],orient=spin((1,0,0),90))
    b.rect(-7,-6,14,2,456,BROWN,True)
    # High shoulders, low elbows and strongly bent, tapered forearms.
    for x in (-14,10):
        b.piece('3035',x,-4,280,BROWN,spin(UP,90))
        b.solid(x,-3,4,7,288,9,BROWN)
    # Left forearm, with a broad wrist and fur flowing over its outside edge.
    b.rect(-14,-13,8,4,280,BROWN,True)
    b.solid(-14,-13,8,4,288,3,BROWN)
    b.solid(-14,-9,4,6,288,3,BROWN)
    b.piece('3030',-14,-13,360,BROWN,spin(UP,90))
    b.rect(-10,-13,4,4,360,BROWN,True)
    # The raised right forearm climbs inward in six overlapping courses.
    b.solid(10,-13,4,10,288,1,BROWN)
    b.piece('3030',10,-13,312,BROWN,spin(UP,90))
    for step in range(5):
        xx=8-2*step
        hh=320+24*step
        b.rect(xx,-13,6,4,hh,BROWN)
        if step<4:
            b.slope('15068',xx+4,-13,hh+24,BROWN)
            b.slope('15068',xx+4,-11,hh+24,BROWN,180)
    b.rect(0,-11,6,2,440,BROWN,True)
    for xx in (0,2,4): b.slope('15068',xx,-13,440,BROWN)
    for xx in (-14,5): b.rect(xx,-3,9,7,504,BROWN,True)
    for xx in (-14,-12,-10,-8,6,8,10,12):
        b.slope('93606',xx,-3,512,BROWN)
    b.piece('3004',-12,-13,368,BROWN)
    wrist=b.place('22890',move(-220,-400,-250),STEEL)
    for xx in (-14,-8):
        b.slope('15068',xx,-13,368,BROWN)
        b.slope('15068',xx,-11,368,BROWN,180)
    # head and neck: low brow, dome, ears, deep snout and an open toothy mouth.
    b.rect(-5,-5,10,9,528,BROWN,True)
    b.solid(-4,-4,8,8,536,3,BROWN)
    b.solid(-4,-4,8,7,608,1,BROWN)
    for x in range(-4,4,2):
        b.slope('15068',x,-4,632,BROWN)
        b.slope('15068',x,1,632,BROWN,180)
    b.rect(-3,-2,6,3,632,BROWN)
    for xx in (-3,-1,1): b.slope('15068',xx,-2,656,BROWN)
    for x,angle in ((-5,270),(4,90)):
        b.solid(x,-2,1,1,536,2,BROWN)
        ear=b.piece('87087',x,-2,584,BROWN,spin(UP,angle))
        disc=b.a.attach('4032a',to=ear.open[0],by=('tube',0),color=BROWN)
        b.a.attach('15535',to=disc.stud[0],by=('hole',0),color='dark tan')
    # Face studs, a joined panel covering the central front of the head.
    for h in (536,560,584,608):
        for x in range(-4,4,2):
            holder=b.piece('11211' if h==536 else '3004',x,-5,h,BROWN)
    # Separate facial details attach directly to the face studs.
    face=Builder('Expression — brow muzzle and tusks')
    # A flat backing, 8x6, faces forward once turned upright.
    face_back=face.rect(-4,-3,8,6,0,'black',True)[0]
    # Curved jaw, recessed red mouth, ivory fangs and a heavy gorilla muzzle.
    face.rect(-3,-2,6,1,8,STEEL,True)
    for xx in (-3,-1,1): face.slope('15068',xx,-3,8,STEEL)
    face.rect(-3,-1,6,1,8,'black',True)
    face.piece('3069b',-1,-1,16,'dark red')
    for xx in (-3,2): face.piece('3070b',xx,-1,16,'white')
    face.rect(-3,0,6,1,8,STEEL)
    for xx in (-3,1): face.slope('15068',xx,-1,24,STEEL)
    for xx in (-1,0): face.piece('98138',xx,0,32,'black')
    for xx in (-2,0): face.piece('3069b',xx,1,8,'black')
    face.rect(-2,2,4,1,8,BROWN,True)
    for xx in (-2,0): face.slope('15068',xx,2,16,BROWN)
    for xx in (-4,3): face.slope('11477',xx,-2,8,BROWN)
    # Tiny amber eyes set widely apart, overhung by curved brow ridges.
    for x in (-3,2):
        eye=face.piece('6141',x,1,8,'bright light orange')
        face.a.attach('98138',to=eye.stud[0],by=('tube',0),color='black')
    for x in (-4,2): face.slope('15068',x,2,16,BROWN)
    # Brow backing is seated on the panel with bricks below the slopes.
    face.rect(-4,2,2,1,8,'black',True)
    face.rect(2,2,2,1,8,'black',True)
    # Eye and brow support additional thickness for the sculpted expression.
    anchor=b.studs[(-70.0,-550.0,-100.0)]
    # Native first underside hole (-70,0,-50); rotation maps local Z upward.
    b.a.attach(face.a,to=anchor,by=face_back.hole[0],orient=spin((1,0,0),90))
    return b,wrist


def taxi():
    b=Builder('Tiny yellow city taxi')
    b.rect(0,0,6,4,0,'black',True)
    b.rect(0,1,6,2,8,'yellow')
    for zz,angle in ((0,0),(3,180)):
        for xx in (0,4):
            holder=b.piece('11211',xx,zz,8,'yellow',spin(UP,angle))
            for c in holder.open:
                wheel=b.a.attach('6141',to=c,by=('tube',0),color='black')
        b.piece('3004',2,zz,8,'yellow')
    b.rect(2,0,2,4,32,'trans light blue')
    b.rect(2,0,2,4,56,'yellow',True)
    for zz in (0,2):
        b.slope('15068',0,zz,32,'yellow',270)
        b.slope('15068',4,zz,32,'yellow',90)
        b.piece('3068b',2,zz,64,'yellow')
    return b.a


def build():
    scene=Builder('RAMPAGE ON THE ELEVATED')
    # A 64 x 64 stud presentation plinth, in two overlapping connected plate courses.
    for x in range(-32,32,16):
        for z in range(-32,32,16): scene.piece('91405',x,z,-8,'black')
    for x in range(-32,32,8):
        for z in range(-32,28,6): scene.rect(x,z,8,6,0,STEEL,True)
    for x in range(-32,32,8): scene.rect(x,28,8,4,0,STEEL,True)
    for x in (-20,-4,12): scene.piece('3034',x,26,8,STEEL)
    # Pavement and road paint, clearly visible beneath the steel viaduct.
    for x in range(-32,32,4):
        for z in (-32,-30): scene.piece('87079',x,z,8,STEEL)
    for x in range(-30,32,6):
        scene.piece('3069b',x,-27,8,'white')
    for x in (-31,30):
        for z in range(-16,12,4): scene.piece('2431',x,z,8,'light bluish gray',spin(UP,90))
    scene.a.add(taxi(),pose=at(17,-1,-24))
    for x in (-26,25):
        scene.piece('3024',x,-18,8,STEEL)
        for hh in (16,40,64,88): scene.piece('3062b',x,-18,hh,STEEL)
        scene.piece('3062b',x,-18,112,'trans yellow')
        scene.piece('6141',x,-18,136,'black')
    # Towers framing the action rather than hiding the long columns.
    scene.a.add(building('West tower — limestone and oxidized copper',14,10,8,'tan','sand green'),pose=at(-32,-1,14))
    scene.a.add(building('East tower — brick and limestone',14,10,9,'dark red','tan'),pose=at(18,-1,14))
    # Railway: open, riveted steel support bents descend all the way to street level.
    for x in (-29,-19,5,17,29):
        for z in (5,11):
            scene.rect(x-1,z-1,2,2,8,LIGHT,True)
            for j in range(14):
                scene.piece('2877',x-1,z-1,16+j*24,STEEL)
                scene.piece('2877',x-1,z,16+j*24,STEEL)
            scene.rect(x-2,z-2,4,4,352,STEEL,True)
        scene.rect(x-2,3,4,10,360,STEEL)
    # Horizontal longitudinal girders and wooden ties; deliberate open gap [-14,2].
    for start,end in ((-32,-14),(2,32)):
        scene.rect(start,4,end-start,8,384,STEEL,True)
        for z in (4,11): scene.rect(start,z,end-start,1,392,STEEL)
        scene.rect(start,5,end-start,6,392,STEEL,True)
        for x in range(start,end,2): scene.rect(x,5,1,6,400,'reddish brown',True)
        for z in (6,9):
            scene.rect(start,z,end-start,1,408,LIGHT,True)
        for z in (4,11):
            for x in range(start,end-3,4): scene.piece('3633',x,z,416,STEEL)
    # Torn rails jut toward the gap and torn sleepers cling to the ends.
    for x,sign in ((-14,-1),(2,1)):
        for z in (6,9):
            holder=scene.piece('22890',x-2 if sign==-1 else x,z,416,STEEL,spin(UP,0 if sign==-1 else 180))
            bent=Assembly('Bent severed rail')
            sock=bent.add('14418',color=STEEL)
            beam=bent.attach('3710',to=sock.open[0],by=('hole',0),orient=spin(UP,180),color=LIGHT)
            scene.a.attach(bent,to=holder.ball[0],by=sock.ball[0],orient=spin((0,0,1),sign*18) @ spin(UP,180 if sign==-1 else 0))
    # Bunched passenger stock on both sides of the torn span.
    for i,x in enumerate((-23,11,26)):
        car=train('Passenger car %d'%(i+1),14)
        # bottom sits on the steel rails; joined via matching underside holes.
        scene.a.add(car,pose=at(x, -52,8))
    # Giant, street-anchored legs; place the face separately with an exact stud join.
    giant,wrist=gorilla()
    scene.a.add(giant.a,pose=at(-6,-1,-3))
    grabbed,grab_joint=train('Seized carriage and clutching hands',20,True)
    giant.a.attach(grabbed,to=wrist.ball[0],by=grab_joint,orient=spin((0,0,1),-18))
    return scene.a

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')

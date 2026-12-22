"""Rosso Cove: a Mediterranean flying-boat hideaway."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, measure
import random
import math

class Builder:
    """Seat grid-based parts through their real underside connectors."""
    def __init__(self, name):
        self.m = Assembly(name)
        self.studs = {}
    @staticmethod
    def key(p):
        return tuple(round(v, 6) for v in p)
    def put(self, stem, x=0, y=0, z=0, color='red', rot=ID):
        pose = move(x,y,z) @ rot
        source = connectors(stem, 'hole')
        chosen = None
        for i,c in enumerate(source):
            pt = pose(c.at)
            target = self.studs.get(self.key(pt))
            if target is not None and pose.dir(c.axis) == target.axis:
                chosen = (i,target)
                break
        if chosen:
            o=self.m.attach(stem, to=chosen[1], by=('hole',chosen[0]), orient=rot,color=color)
            assert max(abs(a-b) for a,b in zip(o.pose.t,pose.t)) < 1e-5, (stem,o.pose.t,pose.t)
        else:
            o=self.m.add(stem,pose=pose,color=color)
        for typ in ('stud','open'):
            for c in getattr(o,typ):
                if c.axis == (0.,1.,0.): self.studs[self.key(c.at)]=c
        return o
    def rect(self,stem,x,z,nx,nz,y,color,rot=ID):
        return self.put(stem,(x+nx/2)*20,y,(z+nz/2)*20,color,rot)

R90=spin(UP,90)
R180=spin(UP,180)


def pilot():
    b=Builder('Captain Porco - reclining aviator')
    base=b.put('3031',0,24,0,'dark brown')
    chest=b.put('3003',0,0,0,'reddish brown')
    # A jumper makes the animal head's single neck stud sit centrally.
    neck=b.put('3794b',0,-8,-10,'dark brown')
    head=b.m.attach('67887',to=neck.open[0],by=('hole',0),orient=ID,color='light pink')
    spacer=b.m.attach('35480',to=head.open[0],by=('hole',1),orient=R90,color='dark brown')
    goggles=b.m.attach('99781',to=spacer.open[0],by=('post',0),orient=ID,color='dark brown')
    for c in goggles.open:
        rim=b.m.attach('6141',to=c,by=('tube',0),color='dark bluish gray')
        b.m.attach('98138',to=rim.stud[0],by=('tube',0),color='trans light blue')
    b.m.attach('3069b',to=goggles.stud[0],by=('hole',0),orient=ID,color='reddish brown')
    # Shoes point forward; pink paws rest on the cockpit coaming.
    for x in (-10,10):
        b.put('3023',x,16,-40,'dark brown',R90)
        b.put('54200',x,16,-50,'black',R180)
    for x in (-30,30):
        b.put('3005',x,0,-10,'reddish brown')
        b.put('6141',x,-8,-10,'light pink')
    return b.m, base.hole[0]


def flying_boat():
    b=Builder('Savoia Rosso - red flying boat')
    root=b.put('3027',0,0,0,'red',R90)
    mount=b.put('14418',40,8,10,'trans clear')
    for z in range(-100,141,40): b.put('3001',0,-24,z,'red')
    for x in (-50,50):
        for z in (-40,40,120): b.put('3010',x,-24,z,'red',R90)
        b.put('3004',x,-24,-140,'red',R90)
        b.put('3004',x,-24,-100,'red',R90)
    bow=b.put('43712',0,-24,-140,'red')
    deck=b.put('3027',0,-32,0,'red',R90)
    for x in (-50,50):
        b.put('60477',x,-56,-110,'red')
        b.put('3005',x,-56,-90,'red')
        b.put('3070b',x,-64,-90,'red')
        b.put('3010',x,-56,-40,'red',R90)
        b.put('2431',x,-64,-40,'red',R90)
    for x in (-20,20):
        b.put('30363',x,-56,-110,'red')
        b.put('3004',x,-56,-90,'red')
    b.put('30841',0,-88,-90,'trans light blue')
    seat=b.put('3031',0,-40,-20,'dark brown')
    p,foot=pilot()
    b.m.attach(p,to=seat.stud[0],by=foot,orient=ID)
    for z in (60,100,140):
        b.put('3001',0,-56,z,'red')
        for x in (-50,50): b.put('3004',x,-56,z,'red',R90)
    wing=b.put('3035',0,-64,60,'red')
    for side in (-1,1):
        for xx in (120,200,280):
            b.put('3031',side*xx,-64,60,'red')
            b.put('87079',side*xx,-72,80,'white' if xx==200 else 'red')
        for xx in range(100,301,40):
            b.put('3039',side*xx,-88,30,'white' if 180<=xx<=220 else 'red',R180)
            b.put('3069b',side*xx,-96,30,'white' if 180<=xx<=220 else 'red')
    for side in (-1,1):
        for xx in (100,180,260):
            for zz in (30,90): b.put('3710',side*xx,-56,zz,'red')
    # Four metal pillars frame the open air beneath the engine.
    for x in (-30,30):
        for z in (30,70):
            for yy in (-88,-112,-136): b.put('3062b',x,yy,z,'dark bluish gray')
    platform=b.put('3031',0,-144,60,'red')
    tech=b.put('32064',0,-168,30,'dark bluish gray')
    for z in (50,70,90): b.put('3004',0,-168,z,'red')
    for x in (-30,30):
        for z in (40,80): b.put('3004',x,-168,z,'red',R90)
    roof=b.put('3031',0,-176,60,'red')
    for x in (-20,20):
        for z in (40,80): b.put('15068',x,-176,z,'red',spin(UP,270 if x<0 else 90))
    axle=b.m.attach('4519',to=tech.cross[0],by=('axle',0),align=((1,0,0),(0,0,1)),slide=22,color='black')
    b.m.attach('2952',to=axle.axle[0],by=('cross',0),slide=23,orient=spin((0,0,1),90),color='black')
    # A slim rising stern and conventional horizontal / vertical tail.
    for z in (120,160):
        b.put('3003',0,-80,z,'red')
        b.put('3022',0,-88,z,'red')
    # Overlapping plates connect the cantilevered rear stabilizer.
    boom=b.put('3832',0,-96,160,'red',R90)
    tail=b.put('3035',0,-104,200,'red')
    for x in (-60,60):
        for z in (180,220): b.put('3068b',x,-112,z,'red')
    for z in (190,210,230): b.put('3004',0,-128,z,'red')
    for z in (210,230): b.put('3004',0,-152,z,'red')
    b.put('3004',0,-176,230,'red')
    b.put('3069b',0,-184,230,'white')
    b.put('3039',0,-152,190,'red')
    b.put('3039',0,-176,210,'red')
    return b.m,mount.ball[0]

def mechanic():
    f=Assembly('Cove mechanic')
    hips=f.add('3815b',color='dark blue')
    f.attach('3816',to=hips.hinge[0],by=('hinge',0),color='dark blue')
    f.attach('3817',to=hips.hinge[1],by=('hinge',0),color='dark blue')
    t=f.attach('973pab',to=hips.fixed[1],by=('fixed',0),color='white')
    hands=[]
    for arm,idx,yaw in [('3818',0,230),('3819',1,210)]:
        a=f.attach(arm,to=t.hinge[idx],by=('hinge',0),yaw=yaw,color='yellow')
        hands.append(f.attach('3820',to=a.hinge[1],by=('hinge',0),color='yellow'))
    h=f.attach('3626bpa5',to=t.pin[0],by=('socket',0),color='yellow')
    f.attach('2514',to=h.open[0],color='dark blue')
    f.attach('55299',to=hands[0].clip[0],by=('bar',0),color='light bluish gray')
    return f


def build():
    b=Builder('ROSSO COVE - Mediterranean seaplane hideaway')
    rng=random.Random(26)
    # Six large foundation plates, and a forward strip; studs use cell centres.
    for x in (0,16,32):
        for z in (0,16): b.rect('91405',x,z,16,16,8,'dark blue')
        b.rect('92438',x,32,16,8,8,'dark blue')
    # A second plate course crosses every foundation seam.
    for x in (4,12,20,28,36):
        for z in range(2,38,4): b.rect('3035',x,z,8,4,0,'dark blue')
        for z in (0,38): b.rect('3034',x,z,8,2,0,'dark blue')
    for x in (0,44):
        for z in range(2,38,4): b.rect('3031',x,z,4,4,0,'dark blue')
        for z in (0,38): b.rect('3020',x,z,4,2,0,'dark blue')
    shore_cells={}
    for x in range(0,48,2):
        for z in range(0,40,2):
            # A narrow curving shore, broadening only at the working area.
            edge=28 + (2 if x>34 else 0) - (2 if x<12 else 0)
            land=z>=edge or (x<6 and z>=12) or (x<10 and z>=20)
            if land: shore_cells[(x,z)]=True
            else:
                coast=min(edge-z,x-4 if z>=16 else 50)
                if coast<3: c='dark turquoise'
                elif coast<6: c='dark azure'
                else:
                    field=math.sin(x*.23+z*.09)+math.cos(z*.23-x*.07)
                    c='dark blue' if field>1.35 else 'blue'
                foam={(22,10),(22,16),(22,22),(30,10),(30,22),(28,28),(24,4),(34,8),(16,4),(38,22)}
                if not (28<=x<=32 and 16<=z<=18):
                    if (x,z) in foam:
                        b.put('3069b',(x+1)*20,-8,(z+.5)*20,'white')
                        b.put('3069b',(x+1)*20,-8,(z+1.5)*20,c)
                    else: b.rect('3068b',x,z,2,2,-8,c)
    # Rock shelf with mottled stone slabs.
    for (x,z) in shore_cells:
        b.rect('3003',x,z,2,2,-24,'dark bluish gray' if rng.random()<.22 else 'dark tan')
        b.rect('3022',x,z,2,2,-32,rng.choice(['tan','dark tan','light bluish gray']))
    # Jagged limestone pinnacles, arranged in a horseshoe at the back and left.
    summits=[]
    for (x,z) in shore_cells:
        if z>=34 or (x<4 and z>=16):
            h=5+int(2.2+2.2*math.sin(x*.31)+1.6*math.cos(z*.7))
            if z>=38: h+=2
            if z==34: h-=2
            h=max(3,h+rng.choice([-1,0,1]))
            top=-32
            sculpted=z==34 or (x<4 and z<34)
            for level in range(h-3 if sculpted else h):
                c=rng.choices(['tan','light bluish gray','dark tan'],[88,4,8])[0]
                top-=24
                b.rect('3003',x,z,2,2,top,c)
            if sculpted:
                top-=72
                if z==34:
                    b.put('3684c',(x+1)*20,top,(z+1.5)*20,'tan')
                else:
                    b.put('3684c',(x+.5)*20,top,(z+1)*20,'tan',R90)
            # Sloping caps make an irregular, sunlit limestone skyline.
            if x<4 and z<34:
                cap=b.put('3039',(x+.5)*20,top-24,(z+1)*20,'tan',R90)
            else:
                cap=b.put('3039',(x+1)*20,top-24,(z+1.5)*20,'tan')
            summits.append((x,z,top-24,cap))
    # Scattered low boulders on the outer ledge, keeping the mechanic's path clear.
    for x,z in [(4,16),(8,22),(22,30),(42,32),(46,30)]:
        if (x,z) in shore_cells:
            b.put('3039',(x+1)*20,-56,(z+1.5)*20,'light bluish gray')
    # Salt-tolerant grasses and birds on distinct ledges.
    for x,z,yy,cap in summits:
        if z==36 and x in (2,14,28,42):
            b.m.attach('15279',to=cap.stud[0],by=('tube',0),color='olive green')
    for target in [(6,38),(24,38),(42,38)]:
        entry=next((s for s in summits if s[:2]==target),None)
        if entry:
            perch=b.m.attach('3062b',to=entry[3].stud[0],by=('tube',0),color='tan')
            b.m.attach('12891',to=perch.open[0],by=('tube',0),yaw=25 if target[0]==6 else 160,color='white')
    # Engine work area on the narrow shore.
    for x,z in [(8,26),(10,26)]:
        b.rect('3068b',x,z,2,2,-40,'dark tan')
    fig=mechanic()
    floor=-40
    fy=floor-measure(fig)[1][1]
    b.m.add(fig,pose=move(210,fy,540) @ spin(UP,20))
    # Jerrycans with handles and black filler caps.
    for x,z,c in [(100,550,'olive green'),(140,550,'dark red'),(100,610,'olive green')]:
        can=b.put('3004',x,-56,z,c)
        handle=b.put('2540',x,-64,z,c,R180)
        b.m.attach('98138',to=handle.stud[0],by=('tube',0),color='black')
    # A tool chest and small open-air service bench.
    for x in (220,260): b.put('3003',x,-56,600,'reddish brown')
    bench=b.put('3035',240,-64,600,'dark brown')
    for x in (190,230,270): b.put('2431',x,-72,600,'reddish brown',R90)
    toolclip=b.put('4085c',310,-72,570,'dark bluish gray')
    b.m.attach('604614',to=toolclip.clip[0],by=('bar',0),flip=True,color='light bluish gray')
    b.put('3068bp07',300,-72,620,'light bluish gray')
    # Mooring bollards and a spare drum.
    for x,z in [(170,510),(710,610)]:
        post=b.put('3062b',x,-56,z,'dark bluish gray')
        b.put('98138',x,-64,z,'black')
    drum=b.put('3941',660,-56,660,'dark bluish gray')
    lid=b.put('4032a',660,-64,660,'light bluish gray')
    b.m.attach('98138',to=lid.stud[0],by=('tube',0),color='black')
    # Hidden articulated display connection gives the hull a gentle rocking bank.
    b.put('3023',640,-8,350,'dark blue')
    pedestal=b.put('22890',640,-16,350,'dark blue',R180)
    plane,joint=flying_boat()
    b.m.attach(plane,to=pedestal.ball[0],by=joint,orient=spin(UP,-8) @ spin((0,0,1),3))
    return b.m

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=30,el=30,width=1800,height=1200)

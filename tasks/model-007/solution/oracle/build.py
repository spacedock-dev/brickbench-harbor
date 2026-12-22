"""The Hammer King's small victory. Native LDraw units; all joins seated exactly."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, placement, check, measure, view

class Builder:
    def __init__(self, model):
        self.m=model
        self.studs={}
    def put(self, stem, xyz, color, rot=ID):
        pose=move(*xyz) @ rot
        # Match the desired seat to an existing stud, preserving the authored orientation.
        for typ in ('hole','tube'):
            for i,c in enumerate(connectors(stem,typ)):
                pt=pose(c.at)
                for target in self.studs.get(tuple(round(v,5) for v in pt),[]):
                    if not compatible(target,c): continue
                    try:
                        p=placement(target,c,orient=rot)
                        if max(abs(a-b) for a,b in zip(p.t,pose.t))>1e-6: continue
                        o=self.m.attach(stem,to=target,by=(typ,i),orient=rot,color=color)
                        self.record(o)
                        return o
                    except ValueError: pass
        o=self.m.add(stem,pose=pose,color=color)
        self.record(o)
        return o
    def record(self,o):
        for typ in ('stud','open'):
            for c in o.connectors(typ):
                self.studs.setdefault(tuple(round(v,5) for v in c.at),[]).append(c)

F=spin((1,0,0),90) # top of a SNOT part faces the viewer (-Z)

def build():
    m=Assembly('The Hammer King')
    b=Builder(m)
    # A shallow snowy display plinth, interlocked across every seam.
    for x in (-80,80,240):
        for z in (-60,60): b.put('3036',(x,8,z),'dark blue')
    for x in (-40,200):
        for z in (-80,0,80): b.put('3029',(x,16,z),'dark blue')
    for x in (-80,80,240):
        for z in (-80,0,80): b.put('3035',(x,0,z),'white')
    # Small throne lying on its back: gilded backrest is flat on the snow;
    # the red seat stands up, and its four short legs point forwards.
    b.put('3031',(-60,-8,-80),'pearl gold')
    b.put('3022',(-60,-16,-80),'dark red')
    for x in (-90,-30): b.put('3023',(x,-16,-80),'pearl gold',spin(UP,90))
    for x in (-90,-70): b.put('87087',(x,-32,-110),'pearl gold')
    seat=b.put('3020',(-60,-32,-128),'dark red',F)
    for i in (0,1,6,7):
        leg=m.attach('3062b',to=seat.stud[i],by=('tube',0),orient=F,color='pearl gold')
        m.attach('98138',to=leg.open[0],by=('tube',0),color='pearl gold')
    # Yellow foot on the gold and red backrest, with a raised ankle.
    b.put('3021',(-40,-24,-70),'yellow',spin(UP,90))
    for x in (-50,-30): b.put('11477',(x,-16,-100),'yellow')
    b.put('3022',(-40,-32,-60),'yellow')
    b.put('3022',(-40,-40,-60),'yellow')
    # The second foot stands on the snow.
    b.put('3020',(40,-8,-60),'yellow',spin(UP,90))
    for x in (30,50): b.put('11477',(x,0,-100),'yellow')
    b.put('3003',(40,-32,-40),'yellow')
    b.put('3022',(40,-40,-40),'yellow')
    # Interlocked body bottom and white hem.
    b.put('3036',(0,-48,0),'white',spin(UP,90))
    for x in (-80,80):
        b.put('3020',(x,-48,0),'white',spin(UP,90))
        for z in (-60,60):
            r={(-80,-60):180,(80,-60):270,(-80,60):90,(80,60):0}[(x,z)]
            rot=spin(UP,r); off=rot((10,0,10))
            b.put('79491',(x-off[0],-48,z-off[2]),'white',rot)
    # Rounded robe, 10 x 8 studs. A white shirt shows through the front opening.
    def body_layer(y,c,front=False):
        for x in (-80,80):
            for z in (-60,60):
                # native rounded corner is north-east; rotate around footprint center
                r={(-80,-60):270,(80,-60):0,(-80,60):180,(80,60):90}[(x,z)]
                # part origin offset from footprint centre: (+10,-10)
                rot=spin(UP,r)
                off=rot((10,0,-10))
                b.put('3063b',(x-off[0],y,z-off[2]),c,rot)
        b.put('2456',(0,y,60),c)
        for x in (-80,80):
            if y==-144:
                for xx in (x-10,x+10):
                    for zz in (-30,-10,10,30):
                        if abs(xx)==90 and zz==-10: continue
                        b.put('3005',(xx,y,zz),c)
            else: b.put('3001',(x,y,0),c,spin(UP,90))
        b.put('2456',(0,y,-20),'blue')
        b.put('2456',(0,y,20),'blue')
        if front:
            for x in (-50,50): b.put('87087',(x,y,-70),c)
            b.put('30414',(0,y,-70),'white')
            b.put('3009',(0,y,-50),'white')
        else: b.put('2456',(0,y,-60),c)
    body_layer(-72,'white')
    for y in (-96,-120,-144): body_layer(y,'red',True)
    # Rounded, scalloped fur down both sides of the robe opening.
    for o in list(m.children):
        if o.what=='87087' and o.pose.t[1] in (-96,-120,-144):
            for c in o.open:
                m.attach('98138',to=c,by=('tube',0),color='white')
    # Smooth white shirt with a round gold royal clasp.
    fronts=[o for o in m.children if o.what=='30414']
    for o in fronts:
        if o.pose.t[1]==-120:
            jumper=m.attach('3794b',to=o.open[1],by=('hole',0),orient=F,color='white')
            m.attach('98138',to=jumper.open[0],by=('tube',0),color='pearl gold')
            for i in (0,3): m.attach('3070b',to=o.open[i],by=('hole',0),orient=F,color='white')
        else:
            m.attach('2431',to=o.open[0],by=('hole',0),orient=F,color='white')
    # Shoulders narrow gently; curved blue head has a flat front for its facial mask.
    b.put('3036',(0,-152,0),'white')
    for x in (-90,90):
        b.put('3666',(x,-152,0),'white',spin(UP,90))
        for z in (-50,-30,-10,10,30,50):
            puff=b.put('6141',(x,-160,z),'white')
            m.attach('98138',to=puff.stud[0],by=('tube',0),color='white')
    for x in (-50,-30,30,50):
        puff=b.put('6141',(x,-152,-70),'white')
        m.attach('98138',to=puff.stud[0],by=('tube',0),color='white')
    for x in (-50,-30,-10,10,30,50):
        puff=b.put('6141',(x,-152,70),'white')
        m.attach('98138',to=puff.stud[0],by=('tube',0),color='white')
    # Head core, rounded 8 x 6 stud footprint.
    def head_layer(y,face=False):
        for x in (-60,60):
            for z in (-40,40):
                r={(-60,-40):270,(60,-40):0,(-60,40):180,(60,40):90}[(x,z)]
                rot=spin(UP,r); off=rot((10,0,-10))
                b.put('3063b',(x-off[0],y,z-off[2]),'blue',rot)
        b.put('3001',(0,y,40),'blue')
        b.put('3001',(0,y,0),'blue')
        for x in (-60,60): b.put('3003',(x,y,0),'blue')
        if face:
            for x in (-30,-10,10,30):
                b.put('3005' if y==-176 and abs(x)==30 else '87087',(x,y,-50),'blue')
            b.put('3010',(0,y,-30),'blue')
        else: b.put('3001',(0,y,-40),'blue')
    head_layer(-176,True)
    head_layer(-200,True)
    # White eye surrounds, black pupils, and a broad projecting bill.
    face=[o for o in m.children if o.what=='87087' and o.pose.t[1] in (-176,-200)]
    for o in face:
        x,y,z=o.pose.t
        if y==-200 and abs(x)==30:
            orient=F @ spin(UP,90)
            eye=m.attach('35480',to=o.open[0],by=('hole',1),orient=orient,color='white')
            m.attach('98138',to=eye.open[1],by=('tube',0),color='black')
            m.attach('98138',to=eye.open[0],by=('tube',0),color='white')
        elif y==-200:
            m.attach('98138',to=o.open[0],by=('tube',0),color='blue')
    for o in face:
        if o.pose.t[:2]==(-10.0,-176.0):
            bill=m.attach('3004',to=o.open[0],by=('hole',0),orient=F,color='yellow')
            lip=m.attach('3023',to=bill.stud[0],by=('hole',0),orient=F,color='black')
            m.attach('85984',to=lip.stud[0],by=('hole',0),orient=F,color='yellow')
    # A white brim and a low, round red cap with a white pom-pom.
    b.put('3032',(0,-208,0),'white',spin(UP,90))
    for x in (-60,60):
        b.put('3022',(x,-208,0),'white')
        for z in (-40,40):
            r={(-60,-40):180,(60,-40):270,(-60,40):90,(60,40):0}[(x,z)]
            rot=spin(UP,r); off=rot((10,0,10))
            b.put('79491',(x-off[0],-208,z-off[2]),'white',rot)
    for x in (-30,30):
        for z in (-30,30):
            r={(-30,-30):270,(30,-30):0,(-30,30):180,(30,30):90}[(x,z)]
            rot=spin(UP,r); off=rot((20,0,-20))
            b.put('88293',(x-off[0],-256,z-off[2]),'red',rot)
    b.put('18674',(0,-264,0),'red')
    pom=b.put('20953',(0,-304,0),'white')
    m.attach('98138',to=pom.stud[0],by=('tube',0),color='white')
    # A relaxed left flipper, its blue tip below a fur cuff.
    left=b.put('87087',(-90,-144,-10),'red',spin(UP,270))
    cuff=m.attach('4032a',to=left.open[0],by=('hole',0),color='white')
    m.attach('30367a',to=cuff.stud[0],by=('hole',0),color='blue')
    # A raised blue flipper with a white sleeve cuff.
    shoulder=b.put('87087',(90,-144,-10),'red',spin(UP,90))
    cuff=m.attach('4032a',to=shoulder.open[0],by=('hole',0),color='white')
    arm=m.attach('3941',to=cuff.stud[0],by=('hole',0),color='blue')
    m.attach('30367a',to=arm.stud[0],by=('hole',0),color='blue')
    # Oversized mallet: polished wooden shaft with gold ferrules.
    for k in range(11):
        b.put('3941',(180,-24-24*k,0),'blue' if k==5 else ('reddish brown' if k not in (0,10) else 'pearl gold'))
    # Head is built upright as a connected barrel, then mounted sideways.
    hammer=Assembly('Wooden barrel mallet head')
    h=Builder(hammer)
    for k in range(8):
        h.put('18897',(0,-24*k,0),'dark brown' if k in (1,6) else 'medium nougat')
    h.put('7212',(0,-176,0),'tan')
    # Reverse-facing end cap uses a stud-ended Technic pin and a broad dish.
    cap_pin=hammer.attach('4274',to=hammer.children[0].socket[4],by=('pin',0),orient=spin((0,0,1),90),seat='center',slide=-8,color='tan')
    dish=hammer.attach('44375a',to=cap_pin.open[0],by=('tube',0),orient=spin((1,0,0),180),color='tan')
    hammer.attach('7212',to=dish.open[0],by=('hole',8),orient=spin((1,0,0),180),color='tan')
    # An axle joins the handle to a radial socket in the barrel.
    shaft_top=b.put('4032a',(180,-272,0),'reddish brown')
    axle=m.attach('4519',to=shaft_top.cross[0],by=('axle',0),orient=spin((0,0,1),90),slide=10,color='dark brown')
    m.attach(hammer,to=axle.axle[0],by=hammer.children[4].socket[3],orient=spin((0,0,1),90),slide=16,color='medium nougat')
    # Small snow accents leave the model's load-bearing studs exposed.
    for x,z in [(-120,80),(-120,-80),(-40,100),(40,100),(120,100),(240,80),(280,-80)]:
        b.put('14769',(x,-8,z),'white')
    # Tile the exposed snow, keeping every occupied stud and toe support clear.
    occupied=set()
    cells={(x,z) for x in range(-150,320,20) for z in range(-110,120,20)}
    for o in m.children:
        if not isinstance(o.what,str): continue
        if o.what=='3035' and o.pose.t[1]==0: continue
        low,high=measure(o)
        if low[1] < -0.1 and high[1] > -8.1:
            for x,z in cells:
                if low[0] < x+9.9 and high[0] > x-9.9 and low[2] < z+9.9 and high[2] > z-9.9:
                    occupied.add((x,z))
    free=cells-occupied
    for nx,nz,stem in ((4,2,'87079'),(2,2,'3068b'),(2,1,'3069b'),(1,1,'3070b')):
        for z in range(-110,120,20):
            for x in range(-150,320,20):
                patch={(x+20*i,z+20*j) for i in range(nx) for j in range(nz)}
                if patch <= free:
                    b.put(stem,(x+10*(nx-1),-8,z+10*(nz-1)),'white')
                    free-=patch
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=18)
    view(model,output / 'back.png',az=205,el=22)

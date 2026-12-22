"""The Banana Bargain -- a four-tentacle pirate encounter."""
import math
from pathlib import Path
from brickagent import Assembly, ID, UP, Pose, move, spin, connectors, check, view

PURPLE='dark purple'

class Surface:
    def __init__(self, model):
        self.model=model
        self.studs={}
    def remember(self,p):
        for kind in ('stud','open'):
            for c in getattr(p,kind):
                if abs(c.axis[1]-1)<1e-7:
                    self.studs[tuple(round(v,5) for v in (c.at[0],c.at[2]))]=c
        return p
    def lay(self,stem,x,z,color,r=ID,by=('hole',0)):
        h=connectors(stem,by[0])[by[1]]
        hx,hy,hz=r(h.at)
        key=(round(x+hx,5),round(z+hz,5))
        target=self.studs[key]
        p=self.model.attach(stem,to=target,by=by,orient=r,color=color)
        return self.remember(p)


def pirate(label, shirt, trousers, hat, head, swings, item=None):
    a=Assembly(label)
    hips=a.add('3815b',color=trousers)
    legs=[a.attach('3816c',to=hips.hinge[0],by=('hinge',0),color=trousers),
          a.attach('3817c',to=hips.hinge[1],by=('hinge',0),color=trousers)]
    torso=a.attach(shirt,to=hips.fixed[1],by=('fixed',0),color='white')
    hands=[]
    for stem,i,ang in [('3818',0,swings[0]),('3819',1,swings[1])]:
        arm=a.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=ang,color='white')
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    h=a.attach(head,to=torso.pin[0],by=('socket',0),color='yellow')
    a.attach(hat,to=h.open[0],color='black' if hat=='2544' else 'red')
    if item=='banana':
        a.attach('33085',to=hands[0].clip[0],by=('bar',0),color='yellow',yaw=180)
    if item=='bucket':
        a.attach('95343c01',to=hands[1].clip[0],by=('bar',0),yaw=270,color='light bluish gray')
    return a,legs[0].hole[2]


def tentacle(a,surf,x,z,angles,heading=0,thin=2,tipangle=None,end=True):
    rot=spin(UP,heading)
    foot=surf.lay('3023',x,z,PURPLE,r=rot)
    anchor=a.attach('22890',to=foot.stud[0],by=('hole',0),orient=rot,color=PURPLE)
    prev=anchor.ball[0]
    chain=[]
    for i,ang in enumerate(angles):
        r=rot @ spin((0,0,1),ang)
        seg=a.attach('14419',to=prev,by=('ball',1),orient=r,color=PURPLE)
        if i < len(angles)-thin:
            body=a.attach('11211',to=seg.open[0],by=('hole',0),orient=r,color=PURPLE)
            a.attach('15068',to=body.stud[0],by=('hole',2),orient=r,color=PURPLE)
            for c in body.open:
                cup=a.attach('6141',to=c,by=('tube',0),color='medium lavender')
                a.attach('85861',to=cup.stud[0],by=('tube',0),color='light pink')
        else:
            skin=a.attach('3023',to=seg.open[0],by=('hole',0),orient=r,color=PURPLE)
            if not (heading == -90 and i == len(angles)-1):
                for c in skin.stud:
                    a.attach('85861',to=c,by=('tube',0),color='light pink')
        chain.append((seg, skin if i >= len(angles)-thin else body))
        prev=seg.ball[0]
    if not end: return chain,None
    tip=a.attach('14418',to=prev,by=('ball',0),orient=rot @ spin((0,0,1),angles[-1] if tipangle is None else tipangle),color=PURPLE)
    skin=a.attach('3023',to=tip.open[0],by=('hole',0),orient=tip.pose,color=PURPLE)
    for c in skin.stud:
        a.attach('98138',to=c,by=('tube',0),color=PURPLE)
    return chain,tip


def spiral(a,prev):
    # The ball-jointed taper travels almost a full revolution around the mast.
    import numpy as np
    for i in range(7):
        p=np.array(prev.at)
        radial=np.array([p[0]+40,p[2]])
        theta=math.atan2(radial[1],radial[0])+math.radians(45)
        goal=np.array([-40+78*math.cos(theta),p[1]-3,78*math.sin(theta)])
        direction=goal-p; direction/=np.linalg.norm(direction)
        xx=-direction
        outward=np.array([(p[0]+goal[0])/2+40,0,(p[2]+goal[2])/2])
        outward-=xx*np.dot(outward,xx);outward/=np.linalg.norm(outward)
        yy=-outward;zz=np.cross(xx,yy)
        r=Pose(tuple(np.column_stack([xx,yy,zz]).ravel()))
        seg=a.attach('14419',to=prev,by=('ball',1),orient=r,color=PURPLE)
        skin=a.attach('3023',to=seg.open[0],by=('hole',0),orient=r,color=PURPLE)
        for c in skin.stud:a.attach('85861',to=c,by=('tube',0),color='light pink')
        prev=seg.ball[0]
    return prev


def chest():
    a=Assembly('Lifted open treasure chest')
    floor=a.add('3031',color='reddish brown')
    s=Surface(a);s.remember(floor)
    for z in (-30,30): s.lay('3010',0,z,'reddish brown')
    for x in (-30,30):s.lay('3004',x,0,'reddish brown',r=spin(UP,90))
    # The side-opening lid has an actual finger hinge.
    hinge=s.lay('4275b',20,30,'reddish brown')
    lidhinge=a.attach('4276b',to=hinge.hinge[0],by=('hinge',0),yaw=290,color='reddish brown')
    lid=a.attach('3031',to=lidhinge.open[0],by=('hole',3),orient=lidhinge.pose,color='reddish brown')
    # Gold studs inside are stacks of treasure, below the hinged rim.
    for x in (-10,10):
        for z in (-10,10):
            coin=s.lay('6141',x,z,'pearl gold',by=('tube',0))
            s.lay('98138',x,z,'pearl gold',by=('tube',0))
    for i in (0,3,12,15):a.attach('98138',to=lid.stud[i],by=('tube',0),color='pearl gold')
    return a,floor.hole[0]


def build():
    a=Assembly('The Banana Bargain')
    s=Surface(a)
    # Staggered structural layers bind the tiled sea into one rigid base.
    for x in range(-320,321,160):
        for z in range(-240,241,160):
            s.remember(a.add('41539',pose=move(x,0,z),color='dark blue'))
    xe=[-400,-320,-160,0,160,320,400]
    ze=[-320,-240,-80,80,240,320]
    for xl,xr in zip(xe,xe[1:]):
        for zl,zr in zip(ze,ze[1:]):
            w,d=xr-xl,zr-zl
            if w==d==160: stem,r='41539',ID
            elif w==d==80: stem,r='3031',ID
            elif w==160: stem,r='3035',ID
            else: stem,r='3035',spin(UP,90)
            s.lay(stem,(xl+xr)/2,(zl+zr)/2,'dark blue',r=r)
    sea=dict(s.studs)
    # The hull flares from an eight-stud waterline to a ten-stud deck.
    xs=list(range(-180,141,40))
    for x in xs+[-220,180,220]:
        width=8 if x in xs else (6 if x!=220 else 2)
        zs=list(range(-width*10+20,width*10,40))
        for z in zs:
            s.lay('3022',x,z,'black')
        if x in xs:
            for z in (-40,0,40): s.lay('3003',x,z,'reddish brown')
            for z in (-70,70):
                s.lay('3660',x,z,'reddish brown',r=ID if z<0 else spin(UP,180))
            for z in (-40,0,40):s.lay('3003',x,z,'dark brown')
            for z in (-90,90):
                r=ID if z<0 else spin(UP,180)
                rail=s.lay('11211',x,z,'dark brown',r=r)
                for c in rail.open:
                    p=a.attach('6141',to=c,by=('tube',0),color='pearl gold')
                    a.attach('98138',to=p.stud[0],by=('tube',0),color='black')
                s.lay('3004',x,z+20 if z<0 else z-20,'dark brown')
            for z in (-80,-40,0,40,80): s.lay('3022',x,z,'tan')
        else:
            for z in zs:
                s.lay('3003',x,z,'reddish brown')
                s.lay('3003',x,z,'dark brown')
                s.lay('3022',x,z,'tan')
    for z in (-50,50):s.lay('3005',170,z,'reddish brown')
    s.lay('2625',210,0,'tan',r=spin(UP,90))
    deck=dict(s.studs)
    # Gunwales: gold-capped posts and horizontal wooden rails.
    for z in (-90,90):
        for x in range(-170,151,40):
            post=s.lay('3062b',x,z,'reddish brown',by=('tube',0))
            s.lay('6141',x,z,'pearl gold',by=('tube',0))
        for x in (-140,-60,20,100):
            s.lay('3710',x,z,'reddish brown')
            s.lay('2431',x,z,'dark brown')
    # Raised stern deck and captain's wheel.
    for x in (-220,-180):
        for z in (-40,0,40):
            s.lay('3003',x,z,'reddish brown')
            s.lay('3022',x,z,'tan')
    s.lay('3829c01',-180,10,'reddish brown')
    for z in (-50,50):
        for x in (-230,-190):
            s.lay('3062b',x,z,'reddish brown',by=('tube',0))
        s.lay('3710',-200,z,'dark brown')
        s.lay('3069b',-200,z,'dark brown')
    s.lay('3710',-230,0,'dark brown',r=spin(UP,90))
    s.lay('2431',-230,0,'dark brown',r=spin(UP,90))
    for z in (-50,50):
        lantern=s.lay('3062b',-230,z,'trans yellow',by=('tube',0))
        s.lay('98138',-230,z,'black',by=('tube',0))
    # Two compact swivel guns on carriages.
    for z in (-60,60):
        base=s.lay('3022',-100,z,'dark red')
        riser=a.attach('3005',to=base.stud[0],by=('hole',0),color='dark red')
        riser=a.attach('3005',to=riser.stud[0],by=('hole',0),color='dark red')
        pivot=a.attach('87087',to=riser.stud[0],by=('hole',0),color='black',orient=ID if z<0 else spin(UP,180))
        barrel=a.attach('3941',to=pivot.open[0],by=('tube',0),color='black')
        muzzle=a.attach('4032a',to=barrel.stud[0],by=('hole',0),orient=barrel.pose,color='black')
    # Mast, collar, and a sideways Jolly Roger.
    mast=s.lay('3941',-40,0,'reddish brown')
    for i in range(12):
        mast=a.attach('3941',to=mast.stud[0],by=('hole',0),orient=ID,color='reddish brown')
    collar=a.attach('3022',to=mast.stud[0],by=('hole',0),orient=ID,color='black')
    ballbase=a.attach('22890',to=collar.stud[0],by=('hole',0),orient=ID,color='black')
    tilt=spin((0,0,1),-35) @ spin(UP,180)
    flagmount=a.attach('14418',to=ballbase.ball[0],by=('ball',0),orient=tilt,color='black')
    polebase=a.attach('3062b',to=flagmount.open[0],by=('tube',0),orient=tilt,color='black')
    rod=a.attach('63965a',to=polebase.open[0],by=('post',1),color='black')
    a.attach('2525p31',to=rod.bar[0],by=('clip',0),slide=40,yaw=90,color='black')
    # Bow figures stand together; the captain offers exactly one banana.
    f,c=pirate('Banana negotiator','973p36','dark blue','2544','3626bpa3',(260,220),'banana')
    a.attach(f,to=deck[(210,-10)],by=c,orient=spin(UP,90))
    f,c=pirate('Bucket mate','973p31','dark brown','2543','3626cp30',(220,250),'bucket')
    a.attach(f,to=deck[(150,10)],by=c,orient=spin(UP,90))
    # Smooth timber planks and coins already scattered on the deck.
    for x in (-120,-40,40):
        for z in (-50,-30,-10,10,30,50):
            if (x==-120 and abs(z)>10) or (x==-40 and abs(z)==10):continue
            s.lay('2431',x,z,'dark tan' if (x+z)%40==10 else 'tan')
    for x,z in ((70,70),(90,50),(110,10)):
        a.attach('98138',to=deck[(x,z)],by=('tube',0),color='pearl gold')
    # Four independent arms, rooted around the ship.
    s.studs=sea.copy()
    banana,bt=tentacle(a,s,360,-90,[100,90,70,40,0,-35],thin=2,end=False)
    s.studs=sea.copy()
    treasure,tt=tentacle(a,s,50,-240,[95,90,70,40,10,0],heading=-90,thin=1)
    # A chest is balanced on the upper surface of the curled end.
    coffer,foot=chest()
    lift=a.attach('3005',to=treasure[-1][1].stud[0],by=('hole',0),orient=ID,color=PURPLE)
    palm=a.attach('3623',to=lift.stud[0],by=('hole',0),orient=ID,color=PURPLE)
    cargo=a.attach(coffer,to=palm.stud[2],by=foot,orient=ID,color='reddish brown')
    lip=a.attach('60897',to=cargo.connector(coffer.children[2].stud[0]),by=('hole',0),orient=spin(UP,180),color='reddish brown')
    cascade=a.attach('63965a',to=lip.clip[0],by=('bar',0),orient=spin((1,0,0),180),slide=-38,color='trans clear')
    for shift,angle in [(-30,0),(0,30),(30,-30)]:
        carrier=a.attach('60897',to=cascade.bar[0],by=('clip',0),orient=spin(UP,angle),slide=shift,color='trans clear')
        a.attach('98138',to=carrier.stud[0],by=('tube',0),color='pearl gold')
    s.studs=sea.copy()
    stern,st=tentacle(a,s,-320,110,[85,90,70,35,0,-35],heading=180,thin=2)
    s.studs=sea.copy()
    wrapped,wt=tentacle(a,s,-30,200,[90,90,80,60,30,0],heading=90,thin=1,end=False)
    spiral(a,wrapped[-1][0].ball[0])
    # A tiled, rippling sea. Leave the roots and hull free of surface tiles.
    s.studs=sea.copy()
    roots=[(360,-90),(50,-240),(-320,110),(-30,200)]
    for x in range(-380,381,40):
        for z in range(-300,301,40):
            hull=(-240<=x<=160 and abs(z)<=100) or (160<=x<=200 and abs(z)<=60) or (200<=x<=240 and abs(z)<=20)
            root=any(abs(x-rx)<65 and abs(z-rz)<55 for rx,rz in roots)
            if hull or root: continue
            wave=math.sin(x*.025+z*.017)+math.cos(z*.028-x*.009)
            col='dark blue' if wave<0.3 else ('blue' if wave<1.3 else 'medium azure')
            near=min(math.hypot(x-rx,z-rz) for rx,rz in roots)
            if 85<near<125 and (x//40+z//40)%3==0:
                waveplate=s.lay('3022',x,z,'blue')
                for j,c in enumerate((waveplate.stud[0],waveplate.stud[2])):
                    a.attach('11477',to=c,by=('hole',1),orient=ID,color='white' if j==0 else 'trans light blue')
            else:
                s.lay('3068b',x,z,col)
    return a

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=210,el=28,width=1800,height=1200)
    view(model,output / 'front.png',az=30,el=27,width=1800,height=1200)

"""The Captain’s Last Step: a 1,143-piece sinking-boat harbor diorama."""

from brickagent import Assembly, ID, UP, move, spin, check, view
import math
from pathlib import Path

# Native LDraw coordinates: +Y points down.
BROWN='reddish brown'
DARK='dark brown'

def figure(label, torso_id, shirt, head_id, hat_id, hat_color, stretch=False):
    fig=Assembly(label)
    hips=fig.add('3815b', color='dark blue' if not stretch else DARK)
    right=fig.attach('3816c',to=hips.hinge[0],by=('hinge',0),yaw=-90 if stretch else 0,color='white' if not stretch else DARK)
    left=fig.attach('3817c',to=hips.hinge[1],by=('hinge',0),yaw=0,color='white' if not stretch else DARK)
    torso=fig.attach(torso_id,to=hips.fixed[1],by=('fixed',0),color=shirt)
    hands=[]
    for stem, i, angle in [('3818',0,230 if stretch else 210),('3819',1,255 if stretch else 220)]:
        arm=fig.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=angle,color=shirt)
        hands.append(fig.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    head=fig.attach(head_id,to=torso.pin[0],by=('socket',0),yaw=-65 if stretch else 10,color='yellow')
    fig.attach(hat_id,to=head.open[0],by=('tube',0),color=hat_color)
    return fig,left.hole[2],hands

def rope_ladder():
    ladder=Assembly('Rope ladder • three timber rungs')
    first=None
    rail_clips=[]
    for n in range(3):
        rung=ladder.add('3023',pose=move(0,0,30*n),color=BROWN)
        if first is None: first=rung.hole[0]
        for x,angle in [(-10,-90),(10,90)]:
            c=ladder.attach('6019',to=rung.stud.near((x,0,30*n)),by=('hole',0),orient=spin(UP,angle),color=BROWN)
            if n==0: rail_clips.append(c.clip[0])
    for c in rail_clips:
        axis=c.axis
        slide=30 if axis[2]>0 else -30
        ladder.attach('30374',to=c,by=('bar',0),orient=spin((1,0,0),90),slide=slide,color='tan')
    return ladder,first

def build():
    """Return the complete, connected LEGO display model."""
    m=Assembly('The Captain’s Last Step')
    # A sturdy, two-layer, interlocked black display foundation, 32 x 24 studs.
    foundation=[]
    for x in (-240,-80,80,240):
        for z in (-160,0,160):
            foundation.append(m.add('41539',pose=move(x,24,z),color='black'))
    ground=[]
    for z in range(-220,221,40):
        for stem,x in [('3020',-280),('3034',-160),('3034',0),('3034',160),('3020',280)]:
            if x==0 and z in (-100,-60):
                for gx in range(-70,71,20):
                    for gz in (z-10,z+10):
                        matching=(gx in (-30,-10) and gz>=-90) or (gx in (-50,10) and gz>=-50)
                        if gx<=30 and not matching:
                            m.add('3070b',pose=move(gx,16,gz),color='dark blue')
                        else:
                            ground.append(m.add('3024',pose=move(gx,16,gz),color='dark blue'))
            else:
                ground.append(m.add(stem,pose=move(x,16,z),color='dark blue'))
    def gstud(x,z):
        p=min(ground,key=lambda p: sum((a-b)**2 for a,b in zip(p.stud.near((x,16,z)).at,(x,16,z))))
        return p.stud.near((x,16,z))
    # Real rowboat, sunk to its gunwale. All but its upper lip lies below the waterline.
    hull=m.attach('2551',to=gstud(-30,10),by=('hole',13),orient=ID,color=BROWN)
    # Water surrounds the sunken hull. Surface seams run across the support seams.
    water={}
    reserved=lambda x,z: -80 < x < 40 and -160 < z < 120
    for x in range(-300,301,40):
        for z in range(-220,221,40):
            if reserved(x,z) or (x,z) in ((100,-140),(100,100),(260,-140),(260,100)): continue
            a=m.attach('3003',to=gstud(x-10,z-10),by=('hole',0),orient=ID,color='dark blue')
            b=m.attach('3003',to=a.stud[0],by=('hole',0),orient=ID,color='black' if abs(x)==300 or abs(z)==220 else 'blue')
            for c in b.stud: water[(round(c.at[0]),round(c.at[2]))]=c
    # Blue water fills the actual floor, with translucent panels over the sunken rim.
    for c in hull.stud:
        x,_,z=(round(v) for v in c.at)
        if (x,z)==(-10,10): continue
        for _ in range(4):
            p=m.attach('3024',to=c,by=('hole',0),color='trans dark blue'); c=p.stud[0]
        water[(x,z)]=c
    # Small infill columns follow the narrowing bow, without touching the hull.
    for x,z in [(-70,-150),(-70,-130),(-50,-150),(10,-150),(30,-150),(30,-130)]:
        a=m.attach('3005',to=gstud(x,z),by=('hole',0),color='dark blue')
        b=m.attach('3005',to=a.stud[0],by=('hole',0),color='blue')
        water[(x,z)]=b.stud[0]
    mount_cells={(-10,10),(50,-150)}
    done=set()
    # The hull is visible beneath flat, clear water panels; only the high bow protrudes.
    for z in (-90,-70,-50,-30,-10,10,30,50):
        if z==10:
            m.attach('63864',to=water[(-50,z)],by=('hole',1),color='trans dark blue')
            m.attach('3069b',to=water[(10,z)],by=('hole',0),color='trans dark blue')
            done.update((x,z) for x in (-70,-50,-30,10,30))
        else:
            stem='2431' if z==-10 else '6636'
            start=-50 if z==-10 else -70
            count=4 if z==-10 else 6
            choices=[x for x in range(start,start+20*count,20) if (x,z) in water]
            x=choices[0]
            m.attach(stem,to=water[(x,z)],by=('hole',(x-start)//20),color='trans dark blue')
            done.update((xx,z) for xx in range(start,start+20*count,20))
    for x in (-50,-30,-10,10):
        m.attach('63864',to=water[(x,70)],by=('hole',0),orient=spin(UP,90),color='trans dark blue')
        done.update((x,z) for z in (70,90,110))
    # A loose wooden plank floats clear of the sinking boat.
    m.attach('2431dm1',to=water[(-210,-130)],by=('hole',0),color=BROWN)
    done.update((x,-130) for x in (-210,-190,-170,-150))
    foam={(-90,-110),(-90,-70),(-90,50),(-90,90),(50,-110),(50,-50),(50,10),(50,90),
          (-30,130),(-30,-170),(90,70),(270,70),(90,-170)}
    for (x,z),c in sorted(water.items()):
        if (x,z) in done or (x,z) in mount_cells: continue
        if (x,z) in foam:
            m.attach('98138',to=c,by=('tube',0),color='white'); done.add((x,z)); continue
        edge=abs(x)==310 or abs(z)==230
        c2=water.get((x,z+20))
        if c2 and (x,z+20) not in done and (x,z+20) not in mount_cells and (x,z+20) not in foam and abs(z)!=230 and abs(z+20)!=230:
            orient=spin(UP,90); stem='3069b'
            crest=math.sin((z+x*.35)/58)+.45*math.cos((x-z*.7)/63)
            tone='trans light blue' if crest>1.05 and (x//20+z//20)%3 else ('dark azure' if crest>.2 and (x//20+z//20)%4 else 'trans dark blue')
            if edge: tone='black'
            m.attach(stem,to=c,by=('hole',0),orient=orient,color=tone)
            done.add((x,z+20))
        else:
            m.attach('3070b',to=c,by=('hole',0),color='black' if edge else 'dark azure')
        done.add((x,z))
    # Mast is rooted in the flooded boat; its little yard is the pirate's perch.
    mast=m.attach('3062b',to=hull.stud.near((-10,0,10)),by=('tube',0),color=DARK)
    for _ in range(3): mast=m.attach('3062b',to=mast.open[0],by=('tube',0),color=BROWN)
    collar=m.attach('87087',to=mast.open[0],by=('hole',0),orient=spin(UP,180),color=BROWN)
    yard=m.attach('3022',to=collar.stud[0],by=('hole',1),orient=ID,color=DARK)
    perch=m.attach('3022',to=yard.stud[0],by=('hole',0),orient=ID,color=BROWN)
    # A brick-built cream triangular sail, broad at its submerged foot.
    sail=m.attach('48208',to=collar.open[0],by=('hole',14),orient=spin((0,0,1),-90)@spin((1,0,0),-90),color='white')
    # Smooth canvas panels and a few weathered patches.
    for i,c in enumerate(sail.stud):
        m.attach('3070b',to=c,by=('hole',0),color='tan' if i in (1,8) else 'white')
    # Proud captain, facing the dock with a raised forward leg.
    pirate,foot,_=figure('Captain • impossible stride','973p36','red','3626bpa3','2544',BROWN,True)
    m.attach(pirate,to=perch.stud.near((10,-136,10)),by=foot,orient=spin(UP,90))
    # Timber pier: four stout piles carry transverse beams and two deck layers.
    tops=[]
    for x in (100,260):
        for z in (-140,100):
            c=gstud(x-10,z-10)
            for n in range(5):
                p=m.attach('3941',to=c,by=('hole',0),color=DARK if n in (0,3) else BROWN)
                c=p.stud[0]
            tops.append(p)
    beams=[]
    for z in (-140,100):
        pile=next(p for p in tops if abs(p.pose.t[0]-100)<1 and abs(p.pose.t[2]-z)<1)
        b=m.attach('3006',to=pile.stud[0],by=('hole',0),orient=ID,color=DARK)
        beams.append(b)
    # The deck spans X 60..300, Z -180..140.
    deck=[]
    for x in (120,240):
        for z in (-100,60):
            deck.append(m.add('3036',pose=move(x,-136,z)@spin(UP,90),color=BROWN))
    decktop=[]
    for z in range(-160,121,40):
        decktop.append(m.add('2445',pose=move(180,-144,z),color=BROWN))
    def dstud(x,z):
        return min(decktop,key=lambda p: abs(p.pose.t[2]-z)).stud.near((x,-144,z))
    # Plank joints and colors deliberately vary. Mountings occupy their own plank cells.
    bare={(110,-70),(110,-50),(130,10),(130,30),(230,-130),(250,-130),(230,-110),(250,-110),
          (270,-50),(290,-50),(270,-30),(290,-30),(70,-170),(290,-170),(290,130),(70,130)}
    for z in range(-170,131,20):
        x=70
        while x<=290:
            if (x,z) in bare:
                x+=20; continue
            run=1
            while run<4 and x+run*20<=290 and (x+run*20,z) not in bare: run+=1
            stem={1:'3070b',2:'3069b',3:'63864',4:'2431'}[run]
            tone=[BROWN]*8+[DARK,'dark tan']
            tone=tone[((z+170)//20+x//20)%10]
            if run==4 and ((z+170)//20)%3==0:
                stem='2431dm1'; tone=BROWN
            m.attach(stem,to=dstud(x,z),by=('hole',0),orient=ID,color=tone)
            x+=20*run
    # Two imperial harbor guards turn to watch the captain.
    for label,x,z,head in [('Harbor sentry',111.25,-60,'3626bpa1'),('Harbor officer',131.25,20,'3626bp41')]:
        guard,foot,hands=figure(label,'973p3n','blue',head,'2545p01','black')
        if label=='Harbor sentry':
            guard.attach('2561',to=hands[1].clip[0],by=('bar',1),flip=True,yaw=330,color=BROWN)
        # Boot mounting studs sit at the same height as the wooden plank surface.
        support=m.attach('3023',to=dstud(round(x-1.25),z-10),by=('hole',0),orient=spin(UP,90),color=BROWN)
        m.attach(guard,to=support.stud[0],by=foot,orient=spin(UP,-90))
    # Small corner mooring posts and capped lantern standard.
    for x,z in [(70,-170),(290,-170),(290,130),(70,130)]:
        c=dstud(x,z)
        for _ in range(2):
            p=m.attach('3062b',to=c,by=('tube',0),color=DARK); c=p.open[0]
        if (x,z)==(290,-170):
            collar=m.attach('6141',to=c,by=('tube',0),color='black')
            glass=m.attach('3062b',to=collar.stud[0],by=('tube',0),color='trans yellow')
            cap=m.attach('4589',to=glass.open[0],by=('tube',0),color='black')
            m.attach('98138',to=cap.open[0],by=('tube',0),color='black')
        else:
            m.attach('98138',to=c,by=('tube',0),color='tan')
    # Rope ladder hangs off the boat-facing edge, beside the floating barrel.
    bracket=m.add('87087',pose=move(70,-128,-90)@spin(UP,-90),color=DARK)
    ladder,lmount=rope_ladder()
    m.attach(ladder,to=bracket.open[0],by=lmount,orient=spin(UP,90)@spin((1,0,0),-90))
    # A sideways floating barrel, clipped to an inconspicuous water-colored support.
    c=water[(50,-150)]
    for _ in range(2):
        p=m.attach('3024',to=c,by=('hole',0),color='trans dark blue'); c=p.stud[0]
    barrel_support=m.attach('87087',to=c,by=('hole',0),orient=spin(UP,-90),color='trans dark blue')
    m.attach('2489',to=barrel_support.open[0],by=('tube',0),orient=spin((0,0,1),-90),color=BROWN)
    # Dockside cargo.
    crate=m.attach('61780',to=dstud(230,-130),by=('hole',0),color='dark tan')
    m.attach('2489',to=dstud(270,-50),by=('hole',0),color=DARK)
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=-40,el=29,width=1600,height=1100)
    view(model,output/'back.png',az=140,el=28,width=1600,height=1100)

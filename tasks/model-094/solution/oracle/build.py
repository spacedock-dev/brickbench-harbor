"""A ground sloth carefully cradling three oversized eggs.

All coordinates are LDraw units. Beige sculpture, curved shell eggs,
and reusable subassemblies; no external geometry is used.
"""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, Pose

TAN = 'tan'
CREAM = 'light nougat'
DARK = 'dark tan'
FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)


def make_egg():
    egg=Assembly('white oval egg')
    rod=egg.add('63965a',color='white')
    egg.attach('49308',to=rod.bar[1],by=('clip',0),orient=spin((1,0,0),180),color='white')
    top=egg.attach('1744',to=rod.bar[0],by=('clip',0),orient=ID,slide=40,color='white')
    egg.attach('6908',to=top.open[0],by=('hole',0),orient=ID,color='white')
    return egg,rod.post[1]



def upper_arm():
    a=Assembly('long upper arm')
    socket=a.add('14418',color=TAN)
    plate=a.attach('3666',to=socket.open[0],by=('hole',4),orient=ID,color=TAN)
    wrist=a.attach('22890',to=plate.stud[1],by=('hole',0),orient=spin(UP,180),color=TAN)
    a.attach('11477',to=wrist.open[0],by=('hole',1),orient=TURN,color=TAN)
    a.attach('11477',to=plate.stud[-1],by=('hole',1),orient=TURN,color=TAN)
    a.attach('3069b',to=plate.stud[2],by=('hole',0),orient=ID,color=TAN)
    for i in (1,3):
        a.attach('24201',to=plate.hole[i],by=('open',0),orient=TURN,color=TAN)
    return a,socket.ball[0],wrist.ball[0]


def forearm():
    a=Assembly('hand with three curved claws')
    socket=a.add('14418',color=TAN)
    hand=a.attach('2540',to=socket.open[0],by=('hole',0),orient=spin(UP,-90),color=TAN)
    for i in (0,1,2):
        a.attach('16770',to=hand.bar[i],by=('clip',0),orient=spin(UP,-90),color=DARK)
    a.attach('11477',to=hand.stud[0],by=('hole',1),orient=ID,color=TAN)
    return a,socket.ball[0]


def limb_orientation(direction, normal=(0,0,1)):
    import numpy as np
    x=-np.array(direction,dtype=float); x/=np.linalg.norm(x)
    y=np.array(normal,dtype=float); y-=x*np.dot(x,y); y/=np.linalg.norm(y)
    z=np.cross(x,y)
    return Pose(tuple(np.column_stack([x,y,z]).reshape(-1)),(0.,0.,0.))


def curved_panel():
    """A fully backed curved 2x4 shell, with its three seating depths supported."""
    a=Assembly('backed curved shell')
    back=a.add('3020',pose=TURN,color=TAN)
    upper=a.attach('3023',to=back.stud.near((-10,0,30)),by=('hole',0),orient=ID,color=TAN)
    upper=a.attach('3023',to=upper.stud[0],by=('hole',0),orient=ID,color=TAN)
    a.attach('3023',to=back.stud.near((-10,0,10)),by=('hole',0),orient=ID,color=TAN)
    a.attach('93606',to=upper.stud[0],by=('hole',0),orient=ID,color=TAN)
    return a,back.hole.near((-10,8,-30))



def small_curved_panel():
    a=Assembly('rounded torso shell')
    back=a.add('3022',color=TAN)
    step=a.attach('3023',to=back.stud[1],by=('hole',0),orient=ID,color=TAN)
    a.attach('15068',to=step.stud[0],by=('hole',0),orient=ID,color=TAN)
    return a,back.hole[0]

def neck_panel():
    a=Assembly('continuous curved neck shell')
    back=a.add('3034',pose=move(0,0,-40) @ TURN,color=TAN)
    upper=a.attach('3023',to=back.stud.near((-10,0,30)),by=('hole',0),orient=ID,color=TAN)
    upper=a.attach('3023',to=upper.stud[0],by=('hole',0),orient=ID,color=TAN)
    a.attach('3023',to=back.stud.near((-10,0,10)),by=('hole',0),orient=ID,color=TAN)
    a.attach('42918',to=upper.stud[0],by=('hole',0),orient=ID,color=TAN)
    return a,back.hole.near((-10,8,-110)),back.hole.near((10,8,-110))

def build():
    """Return the finished, connected 362-piece sculpture."""
    m = Assembly('The egg guardian')
    panel, panel_mount=curved_panel()
    long_panel,right_mount,left_mount=neck_panel()
    small_panel,small_mount=small_curved_panel()
    def put(stem, x=0, y=0, z=0, c=TAN, r=ID):
        return m.add(stem, pose=move(x,y,z) @ r, color=c)

    foot_mids=[]
    # Wide, outward-facing feet. The inner heels carry the two slim legs.
    for side in (-1, 1):
        sole = put('3032', side*80, 0, -10, DARK)
        put('3020',side*40,-8,-10,r=TURN)
        foot_mids.append((side,put('3020',side*80,-8,-10,r=TURN)))
        # Smooth toe caps across the broad end.
        for z in (-40,-20,0,20):
            put('3024',side*110,-8,z)
            if z<20:
                put('49668',side*130,-8,z,'white',r=spin(UP,side*90))
            else:
                put('3024',side*130,-8,z)
        for z in (-30,10):
            put('30602',side*120,-8,z,r=spin(UP,side*90))
        # Front of the instep, away from the ankle.
        for x in (side*30,side*50,side*70):
            put('11477',x,-8,-30,r=ID)
        # Structural ankle and shins.
        for y in (-32,-56,-80,-104,-128):
            if y==-80:
                shin=put('11211',side*40,y,0)
                put('3004',side*40,y,20)
                m.attach(panel,to=shin.open[0],by=panel_mount,orient=FRONT,color=TAN)
            else:
                put('3003',side*40,y,10)

    # Rounded torso built on a 20-LDU SNOT lattice.
    put('3020',0,-136,10)
    put('3020',0,-144,10)
    put('3031',0,-152,10)
    put('3031',0,-160,10)
    def torso_level(top):
        front=put('22885',0,top,-20)
        back=put('22885',0,top,40,r=spin(UP,180))
        for z in (0,20):
            put('3004',0,top+16,z)
            put('3023',0,top+8,z)
            put('3023',0,top,z)
        for side in (-1,1):
            for z in (-20,0,20,40):
                holder=put('32952',side*30,top,z,r=spin(UP,side*90))
                if z in ((-20,20) if side==1 else (0,40)):
                    m.attach(small_panel,to=holder.open[1],by=small_mount,
                             orient=spin(UP,side*90) @ FRONT,color=TAN)
        for holder,c,r in ((front,CREAM,FRONT),(back,TAN,spin((1,0,0),-90))):
            face=m.attach('3020',to=holder.open[2],by=('hole',2 if c==CREAM else 5),orient=r,color=c)
            for idx in (1,5):
                m.attach('3023',to=face.stud[idx],by=('hole',0),orient=r,color=c)
            for idx in (0,4):
                m.attach('15068',to=face.stud[idx],by=('hole',2),orient=r,color=c)
    torso_level(-200)
    for x in (-40,40):
        put('3795',x,-208,-30,r=TURN)
    lower_cradle=put('3795',0,-216,-90)
    put('3031',0,-216,10)
    torso_level(-256)
    torso_level(-296)
    shoulder_cap=put('3035',0,-304,10)
    put('3022',0,-312,10)
    jumper=put('3794b',0,-312,-20)
    anchor=m.attach('15712',to=jumper.open[0],by=('hole',0),orient=ID,color=TAN)
    spar=m.attach('4095',to=anchor.clip[0],by=('bar',1),orient=FRONT,slide=6,color=TAN)
    upper_holder=m.attach('4733',to=spar.bar[0],by=('clip',0),orient=FRONT,slide=56,color=TAN)

    m.attach('98138',to=upper_holder.open[0],by=('tube',0),orient=FRONT,color=TAN)
    for idx,side in ((1,-1),(4,1)):
        m.attach('98138',to=upper_holder.open[idx],by=('tube',0),orient=spin(UP,side*90) @ FRONT,color=TAN)

    egg, bottom = make_egg()
    for x in (-30,30):
        seat=m.attach('3794b',to=lower_cradle.stud.near((x,-216,-100)),by=('hole',0),orient=TURN,color=TAN)
        m.attach(egg,to=seat.open[0],by=bottom,orient=ID)
    m.attach(egg,to=upper_holder.open[3],by=bottom,orient=ID)

    # Ball-jointed arms sweep forward; the three fingers turn inward.
    ua, shoulder, elbow = upper_arm()
    fa, wrist_socket = forearm()
    for side in (-1,1):
        shoulder_base=put('14417',side*70,-312,10,r=spin(UP,side*90))
        upper=m.attach(ua,to=shoulder_base.ball[0],by=shoulder,
                       orient=limb_orientation((side*.24,.05,-.97),normal=(0,1,0)) @ spin((1,0,0),side*90))
        m.attach(fa,to=upper.connector(elbow),by=wrist_socket,
                 orient=limb_orientation((-side*.85,.53,0)) @ spin((1,0,0),side*15))

    # A hinged, tiled spine closes the back of the swept neck.
    spine_base=m.attach('3937',to=shoulder_cap.stud.near((-10,-304,40)),
                        by=('hole',1),orient=spin(UP,180),color=TAN)
    spine_angle=spin((1,0,0),-64)
    spine_top=m.attach('3938',to=spine_base.hinge[0],by=('hinge',0),orient=spine_angle,color=TAN)
    spine=m.attach('3034',to=spine_top.open[0],by=('hole',15),orient=spine_angle @ TURN,color=TAN)
    for i in (0,8):
        m.attach('87079',to=spine.stud[i],by=('hole',0),orient=spine_angle @ TURN,color=TAN)

    # A long continuous curve follows the forward-leaning neck.
    for y,z in [(-336,10),(-360,10),(-384,-10),(-408,-30),(-440,-50)]:
        if y==-336:
            for side in (-1,1):
                holder=put('87087',side*10,y,z-10,r=spin(UP,side*90))
                m.attach(long_panel,to=holder.open[0],by=right_mount if side==1 else left_mount,
                         orient=spin((1,0,0),26) @ spin(UP,side*90) @ FRONT,color=TAN)
            put('3004',0,y,z+10)
        else:
            put('3003',0,y,z)
    put('3022',0,-416,-30)
    put('3022',0,-448,-50)
    for side in (-1,1):
        put('3005',side*10,-472,-80)

    put('3004',0,-472,-60)
    put('3022',0,-480,-70)
    put('3022',0,-488,-70)
    put('3022',0,-496,-70)
    headbase=put('3031',0,-504,-70)
    # Lower head and the forward-facing mouth mount.
    mouthmount=put('30414',0,-528,-100)
    put('3003',0,-528,-70)
    for side in (-1,1):
        h=put('87087',side*30,-528,-80,r=spin(UP,side*90))
        put('3005',side*30,-528,-60)
        m.attach(panel,to=h.open[0],by=panel_mount,orient=spin(UP,side*90) @ FRONT,color=TAN)
    rear=put('30414',0,-528,-40,r=spin(UP,180))
    for idx in (0,2):
        m.attach(panel,to=rear.open[idx],by=panel_mount,orient=spin((1,0,0),-90) @ spin(UP,180),color=TAN)
    put('3001',0,-552,-70)
    put('3004',0,-552,-40)
    put('3710',0,-552,-100)
    skull=put('3031',0,-560,-70)
    eye_mounts=[]
    for x in (-20,20):
        eye_mounts.append(put('22885',x,-600,-100))
        put('3004',x,-584,-80)

    put('3010',0,-584,-60)
    put('3004',0,-608,-60)
    for side in (-1,1):
        ear=put('87087',side*30,-608,-60,r=spin(UP,side*90))
        m.attach('6908',to=ear.open[0],by=('hole',0),orient=spin(UP,side*90) @ FRONT,color=DARK)
    for x in (-20,20):
        put('15068',x,-600,-50,r=spin(UP,180))
    # Rounded brow caps and small ear tufts.
    for em in eye_mounts:
        m.attach('15068',to=em.stud[0],by=('hole',2),orient=ID,color=TAN)
    face = m.attach('3020',to=mouthmount.open[0],by=('hole',0),
                    orient=FRONT,color='dark brown')
    mouth=m.attach('3710',to=face.stud[0],by=('hole',0),orient=FRONT,color='black')
    for i in (1,2):
        m.attach('1126',to=mouth.stud[i],by=('hole',2),
                 orient=FRONT @ spin(UP,87 if i==1 else 93),color='white')
    for i in (0,3):
        m.attach('25269',to=mouth.stud[i],by=('hole',0),orient=FRONT,color='black')
    m.attach('15068',to=face.stud[1],by=('hole',3),orient=FRONT @ spin(UP,-90),color=TAN)
    m.attach('15068',to=face.stud[7],by=('hole',2),orient=FRONT @ TURN,color=TAN)
    # Googly eyes on offset studs, with a small dark oval nose below.
    for i,em in enumerate(eye_mounts):
        spacer=m.attach('6141',to=em.open[0 if i==0 else 1],by=('tube',0),orient=FRONT,color=TAN)
        white=m.attach('18674',to=spacer.stud[0],by=('tube',0),
                       orient=FRONT,color='white')
        m.attach('98138',to=white.open[0],by=('tube',0),
                 orient=FRONT,color='black')
    m.attach('1126',to=eye_mounts[0].open[3],by=('hole',0),orient=FRONT,color='dark brown')
    # Smooth exposed studs into finished foot and shoulder surfaces.
    for side,foot in foot_mids:
        indices=(1,2,3,4,5,6,7) if side==-1 else (0,2,3,4,5,6,7)
        for i in indices:
            m.attach('3070b',to=foot.stud[i],by=('hole',0),orient=ID,color=TAN)
    for i in (0,1,4,5,6,7,10,11):
        m.attach('3070b',to=lower_cradle.stud[i],by=('hole',0),orient=ID,color=TAN)
    for i in (0,3,4,5,6,7,8,9,10,11,20,21,22,23,24,25,26,27,28,31):
        m.attach('3070b',to=shoulder_cap.stud[i],by=('hole',0),orient=ID,color=TAN)
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=15,width=1400,height=1400)

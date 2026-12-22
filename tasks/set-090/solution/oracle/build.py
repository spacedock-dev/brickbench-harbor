"""Skull Cove Swing: a brick-built pirate amusement ride.
All dimensions are LDraw units.  The boat is authored in its own level frame,
then mounted on the real axle at a 22 degree display angle.
"""
from brickagent import Assembly, ID, UP, move, spin, check, view
import math
from pathlib import Path

RX = lambda a: spin((1, 0, 0), a)
RY = lambda a: spin(UP, a)
RZ = lambda a: spin((0, 0, 1), a)

def put(a, stem, x=0, y=0, z=0, c='black', r=ID):
    return a.add(stem, pose=move(x,y,z) @ r, color=c)


def rider(index, raised=False):
    a=Assembly('Rider_%d'%index)
    hips=put(a,'3815b',c=['dark blue','dark brown','blue','black','dark bluish gray'][index])
    legs=[]
    for stem, n in [('3816c',0),('3817c',1)]:
        legs.append(a.attach(stem,to=hips.hinge[n],by=('hinge',0),orient=RX(-90),color=['dark blue','dark brown','blue','black','dark bluish gray'][index]))
    torso=a.attach(['973p34','973p1r','973p3f','973p01','973'][index],to=hips.fixed[1],by=('fixed',0),color=['red','bright light blue','white','yellow','lime'][index])
    hands=[]
    for stem,n,angle in [('3818',0,300 if raised else 225),('3819',1,60 if raised else 180)]:
        arm=a.attach(stem,to=torso.hinge[n],by=('hinge',0),yaw=angle,color=['red','bright light blue','white','yellow','lime'][index])
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),yaw=180 if raised else (90 if n==0 else 0),color='yellow'))
    head=a.attach(['3626bp01','3626bp86','3626bp01','3626bp01','3626bp01'][index],to=torso.pin[0],by=('socket',0),color='yellow')
    a.attach(['3901','43751','3901','4530','3901'][index],to=head.open[0],color=['black','reddish brown','dark brown','tan','orange'][index])
    if not raised:
        a.attach('87994',to=hands[0].clip[0],by=('bar',0),slide=-20,color='light bluish gray')
    return a, legs[0].hole[0]


def ship():
    a=Assembly('Black_Gold_Pirate_Gondola')
    # Narrow keel and flared inverted slopes form the rounded lower hull.
    put(a,'3026',y=64)
    for x in range(-220,221,40):
        put(a,'3660b',x,40,-50)
        put(a,'3660b',x,40,50,r=RY(180))
    for x in [-200,-120,-40,40,120,200]:
        for z in [-20,20]: put(a,'3001',x,40,z)
    # Wall: porthole brackets and the two load-bearing Technic sockets.
    mounts=[]
    for z in [-70,70]:
        for x in range(-230,231,20):
            if x in [-10,10]: continue
            p=put(a,'87087',x,16,z,r=ID if z<0 else RY(180))
            if x in [-190,-110,-30,50,130,210]:
                ring=a.attach('6141',to=p.open[0],by=('tube',0),color='pearl gold')
                a.attach('98138',to=ring.stud[0],by=('tube',0),color='trans light blue')
        mounts.append(put(a,'3700',0,16,z))
    for x in [-200,-120,-40,40,120,200]:
        for z in [-40,0,40]: put(a,'3001',x,16,z)
    for x in [-160,0,160]:
        for z in [-40,40]: put(a,'3035',x,8,z)
    deck=put(a,'3026',y=0,c='dark tan')
    # Raised gunwales capped with the gold stripe.
    for z in [-70,70]:
        for x in [-180,-60,60,180]:
            put(a,'3009',x,-16,z)
            put(a,'3666',x,-24,z,c='pearl gold')
            for dx in [-40,0,40]: put(a,'3069b',x+dx,-32,z,c='pearl gold')
    # Tapered bow and stern: progressively narrower, with sloped black shells.
    for end in [-1,1]:
        platform=put(a,'3020',end*220,-8,0)
        wedge=a.attach('6069',to=platform.stud.near((end*250,-8,-10)),by=('hole',0 if end>0 else 1),orient=RY(90 if end>0 else -90),color='black')
        for stud in wedge.stud:
            cap=a.attach('6141',to=stud,by=('tube',0),color='pearl gold')
            a.attach('98138',to=cap.stud[0],by=('tube',0),color='pearl gold')
    # Five genuinely seated minifigures.
    for i,x in enumerate([-160,-80,0,80,160]):
        seat=put(a,'4079',x,-8,0,c='red')
        f, connector=rider(i,i==4)
        a.attach(f,to=seat.stud[0],by=connector,orient=ID)
    # Suspension arms: Technic pins join the boat sides to the 13L beams.
    tops=[]
    for i,mount in enumerate(mounts):
        pin=a.attach('2780',to=mount.socket[0],by=('pin',0),orient=RY(-90 if i==0 else 90),color='black')
        beam=a.attach('41239',to=pin.pin[1],by=('socket',0),orient=RX(90),color='black')
        tops.append(beam.socket[-1])
    # Stern pennant on a stud-secured mast.
    mastbase=put(a,'3062b',-230,-24,30,c='pearl gold')
    pole=a.attach('30374',to=mastbase.clip[0],by=('bar',0),slide=36,orient=RX(180),color='black')
    a.attach('2335p05',to=pole.bar[0],by=('clip',0),slide=-22,orient=RY(90),color='white')
    return a,tops


def rock_tower(label):
    a=Assembly(label)
    outside=-1 if 'Front' in label else 1
    for x in [-40,40]:
        for z in [-20,20]: put(a,'3001',x,-24,z,c='dark bluish gray')
    for layer in range(1,20):
        y=-24*(layer+1)
        facet=layer<15 and layer%3 in [1,2]
        shade='dark bluish gray' if layer in [4,10,17] else 'light bluish gray'
        if layer in [3,6,9,12,15,18] and (outside>0 or layer>=9):
            put(a,'3001',0,y,-outside*20,c='light bluish gray')
            put(a,'3010',0,y,outside*10,c=shade)
            holders=[]
            for x in [-30,-10,10,30]:
                holders.append(put(a,'87087',x,y,outside*30,c=shade,r=ID if outside<0 else RY(180)))
            for n in [0,2]:
                a.attach('3039',to=holders[n].open[0],by=('hole',0),orient=RX(90 if outside<0 else -90),color='dark bluish gray' if (layer+n)%4==0 else 'light bluish gray')
        else:
            for z in [-20,20]:
                put(a,'3003' if facet else '3001',0,y,z,c=shade if z==20 else 'light bluish gray')
        if facet:
            for side in [-1,1]:
                put(a,'3660b' if layer%3==1 else '3039',side*30,y,0,c='dark bluish gray' if layer in [1,8,13] else 'light bluish gray',r=RY(-90 if side<0 else 90))
    pivot=put(a,'3700',0,-504,-10,c='dark bluish gray')
    put(a,'3700',0,-504,10,c='light bluish gray')
    for x in [-30,30]:
        for z in [-10,10]: put(a,'3005',x,-504,z,c='light bluish gray')
    for x in [-90,90]:
        for z in [-20,20]: put(a,'3039',x,-24,z,c='dark bluish gray',r=RY(-90 if x<0 else 90))
    return a,pivot.socket[0]



def shark():
    a=Assembly('Open_Jawed_Shark_Sculpture')
    put(a,'3035',0,-8,0,c='white')
    floor=put(a,'3035',0,-16,0,c='light bluish gray')
    put(a,'3002',30,-40,0,c='light bluish gray')
    for y in [-64,-88]:
        for z in [-20,20]: put(a,'3002',30,y,z,c='light bluish gray')
    put(a,'3035',0,-96,0,c='light bluish gray')
    for z in [-30,30]:
        for x in [-70,-50,-30]:
            p=put(a,'87087',x,-120,z,c='light bluish gray',r=ID if z<0 else RY(180))
            a.attach('49668',to=p.open[0],by=('hole',0),orient=RX(90) if z<0 else RX(-90)@RY(180),color='white')
        eye=put(a,'87087',-10,-120,z,c='light bluish gray',r=ID if z<0 else RY(180))
        rim=a.attach('6141',to=eye.open[0],by=('tube',0),color='white')
        a.attach('98138',to=rim.stud[0],by=('tube',0),color='black')
        for x in [-70,-30]: put(a,'54200',x,-16,z,c='white')
    back=put(a,'3001',40,-120,0,c='light bluish gray')
    forehead=put(a,'3001',-40,-120,0,c='light bluish gray')
    for x in [-70,-30]:
        a.attach('15068',to=forehead.stud.near((x,-120,10)),by=('hole',2),orient=RY(-90),color='light bluish gray')
    for z in [-10,10]:
        for x in [20,60]:
            if not (z==-10 and x==60): put(a,'3069b',x,-128,z,c='light bluish gray')
    for x in [-60,-20]: put(a,'3068b',x,-24,0,c='dark red')
    put(a,'4460b',50,-192,-10,c='dark bluish gray',r=RY(90))
    # Rear body and tail are bonded to the lagoon and bridged to the jaw.
    put(a,'3034',160,-8,0,c='white')
    put(a,'3034',160,-16,0,c='light bluish gray')
    put(a,'3020',100,-24,0,c='light bluish gray')
    put(a,'3001',120,-48,0,c='light bluish gray')
    put(a,'3298',90,-72,0,c='light bluish gray',r=RY(90))
    for z,stem in [(-40,'43722'),(40,'43723')]:
        put(a,stem,30,-24,z,c='dark bluish gray',r=RY(90))
    put(a,'44661',190,-24,0,c='dark bluish gray',r=RY(-90))
    return a


def skeleton():
    a=Assembly('Skeleton_Pirate_Gatekeeper')
    torso=put(a,'60115',c='white')
    legs=[]
    for n in [2,3]: legs.append(a.attach('6266',to=torso.bar[n],by=('clip',0),orient=ID,color='white'))
    head=a.attach('3626bpaq',to=torso.open[0],by=('hole',0),color='white')
    a.attach('2528a',to=head.open[0],by=('hole',0),color='black')
    arms=[]
    for n in [0,1]:
        arms.append(a.attach('93061',to=torso.bar[n],by=('clip',0),yaw=15 if n==0 else -15,color='white'))
    a.attach('2530',to=arms[0].clip[1],by=('bar',0),color='light bluish gray')
    return a,legs[0].tube[0]


def dock():
    a=Assembly('Timber_Boarding_Dock')
    post_x=[-290,-130,30,190,310]
    for x in post_x:
        for z in [-50,50]:
            for y in [-24,-48,-72]: put(a,'3062b',x,y,z,c='dark brown')
    for x in [-240,-80,80,240]:
        for z in [-50,50]: put(a,'3008',x,-96,z,c='dark brown')
    for x in [-160,160]: put(a,'3027',x,-104,0,c='reddish brown')
    for x in range(-310,311,20):
        if x==-310: continue
        put(a,'3666' if x in post_x else '6636p10',x,-112,0,c='reddish brown' if (x//20)%3 else 'dark tan',r=RY(90))
    for x in post_x:
        for z in [-50,50]:
            for y in [-136,-160]: put(a,'3005',x,y,z,c='dark brown')
    for z in [-50,50]:
        for x in [-240,-80,80,240]: put(a,'3008',x,-184,z,c='reddish brown')
        for x in post_x: put(a,'6141',x,-192,z,c='pearl gold')
    # A wider entrance apron sits on four additional timber piles.
    for x in [-350,-270]:
        for z in [-150,-90]:
            for y in [-24,-48,-72]: put(a,'3062b',x,y,z,c='dark brown')
    for z in [-150,-90]: put(a,'3009',-320,-96,z,c='dark brown')
    put(a,'3035',-320,-104,-120,c='reddish brown')
    for x in range(-390,-249,20):
        if x==-310: continue
        put(a,'3710' if x in [-370,-350,-330,-310,-250] else '2431p03',x,-112,-120,c='dark tan',r=RY(90))
    put(a,'60479',-310,-112,-40,c='reddish brown',r=RY(90))
    patch=put(a,'3020',-340,-120,-100,c='reddish brown')
    f,foot=skeleton()
    a.attach(f,to=patch.stud[2],by=foot,orient=ID)
    # Silver cutlass height-check gauge with yellow measurement ticks.
    for y in [-136,-160,-184]: put(a,'3005',-250,y,-130,c='dark brown')
    put(a,'3020',-260,-192,-120,c='pearl gold')
    blade=None
    for n,y in enumerate([-216,-240,-264,-288]):
        blade=put(a,'87087',-250,y,-130,c='light bluish gray')
        a.attach('3070bp01' if n==0 else ('3070bp02' if n==2 else '3070b'),to=blade.open[0],by=('hole',0),orient=RX(90),color='yellow' if n%2==0 else 'light bluish gray')
    a.attach('3040b',to=blade.stud[0],by=('hole',1),color='light bluish gray')
    return a


def build():
    a=Assembly('SKULL_COVE_SWING')
    for x in [-320,0,320]:
        for z in [-160,160]: put(a,'91405',x,0,z,c='dark blue')
    # Tile a lagoon, leaving structurally occupied areas open to the stud grid.
    for x in range(-460,461,40):
        for z in range(-300,301,40):
            occupied=(abs(x)<140 and (abs(z+140)<80 or abs(z-140)<80)) or (-420<x<340 and -320<z<-160) or (-420<x<-220 and z<-300) or (160<x<480 and abs(z)<100)
            if occupied or (abs(x)<80 and abs(z)<80): continue
            if abs(x)>420 or abs(z)>260:
                c='dark bluish gray'
            else:
                ripple=math.sin(x/130+math.sin(z/100))*math.cos(z/130)
                c='blue' if ripple>0.68 else 'dark blue'
            if c!='dark bluish gray' and (x+3*z)%280==0 and abs(x)>160:
                water=put(a,'3022',x,-8,z,c='dark blue')
                a.attach('3069b',to=water.stud[0],by=('hole',0),color='trans light blue')
                a.attach('3069b',to=water.stud[1],by=('hole',0),color='white' if z>0 else 'trans light blue')
            else:
                put(a,'3068b',x,-8,z,c=c)
    # Join the six base plates with seam-crossing plates where the towers/dock sit.
    for x in [-160,160]: put(a,'3034',x,-8,-240,c='dark bluish gray')
    for x in [-40,40]: put(a,'3034',x,-8,0,c='dark blue',r=RY(90))
    towers=[]
    for z in [-140,140]:
        t,s=rock_tower('Front_Rock_Tower' if z<0 else 'Rear_Rock_Tower')
        occ=put(a,t,0,0,z,c='dark bluish gray')
        towers.append(occ.connector(s))
    axle=a.attach('50451',to=towers[0],by=('axle',0),orient=RY(90),slide=-150,color='light bluish gray')
    boat,top=ship()
    # The beam sockets are coaxial with the central ride axle.
    gondola=a.attach(boat,to=axle.axle[0],by=top[0],orient=RZ(22),slide=90)
    # A tied upper crossbeam carries the giant molded skull facade.
    put(a,'4282',0,-512,0,c='dark bluish gray',r=RY(90))
    for z in [-80,80]: put(a,'3007',0,-536,z,c='dark bluish gray',r=RY(90))
    mount=put(a,'3034',0,-544,-140,c='dark bluish gray')
    skull_face=a.attach('47991',to=mount.stud.near((-70,-544,-150)),by=('hole',4),orient=ID,color='white')
    put(a,shark(),280,0,0,c='light bluish gray')
    put(a,dock(),0,0,-240,c='reddish brown')
    # Explicit loop-closure checks for the two axle supports and skull mounting.
    a.validation_contacts=((axle.axle[0],towers[1]),
                           (axle.axle[0],gondola.connector(top[1])),
                           (mount.stud.near((-70,-544,-130)),skull_face.hole[5]))
    return a

if __name__=='__main__':
    model=build()
    check(model,contacts=model.validation_contacts)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=35,el=22)
    view(model,output/'back.png',az=210,el=24)
    view(model,output/'front.png',az=10,el=28)
    gondola,_=ship()
    view(gondola,output/'ride_detail.png',az=10,el=20)

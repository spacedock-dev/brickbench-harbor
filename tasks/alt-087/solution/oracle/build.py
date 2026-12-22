"""Barrel-bound buccaneer: a brick-built crocodile encounter."""
from pathlib import Path
from brickagent import Assembly, ID, UP, at, move, spin, connectors, check, view


def on(a, stem, support, x, z, color, rot=ID, by=0):
    """Seat a part at the requested horizontal origin using a real stud."""
    offset=rot.dir(connectors(stem,'hole')[by].at)
    target=support.stud.near((20*x+offset[0],0,20*z+offset[2]))
    result=a.attach(stem,to=target,by=('hole',by),orient=rot,color=color)
    if abs(result.pose.t[0]-20*x)>1e-6 or abs(result.pose.t[2]-20*z)>1e-6:
        raise ValueError(f'{stem} origin missed grid: {result.pose.t} / {x,z}')
    return result


def crocodile():
    c=Assembly('Crocodile')
    left=c.add('3001',pose=at(x=-1,z=2)@spin(UP,90),color='dark green')
    right=c.add('3001',pose=at(x=1,z=2)@spin(UP,90),color='dark green')

    # Small scales and the rounded shoulders.
    for x,base in [(-1,left),(1,right)]:
        on(c,'3039',base,x,3.5,'green',spin(UP,180),by=1)
    for x in [-1.5,1.5]:
        on(c,'85984',left if x<0 else right,x,1,'green',spin(UP,90))
    # Lower jaw: two inverted slopes make the long tapered underside.
    jaw=[]
    for x in [-.5,.5]:
        j=on(c,'4287c',left if x<0 else right,x,.5,'green')
        jaw.append(j)
    lower=c.attach('3021',to=jaw[0].open[0],by=('hole',5),orient=spin(UP,90),color='green')
    for i in [0,1]:
        c.attach('3069b',to=lower.stud[i],by=('hole',0),orient=spin(UP,90),color='white')
    # Neck and upper jaw hinge.
    neck=on(c,'3003',left,0,2,'green')
    neck=on(c,'3003',neck,0,2,'green')
    hinge=on(c,'60471',neck,0,1.5,'black')
    jawrot=spin((1,0,0),-30)@spin(UP,90)
    pivot=c.attach('92582',to=hinge.hinge[0],by=('hinge',0),orient=jawrot,color='black')
    upper=c.attach('3021',to=pivot.stud[0],by=('hole',4),orient=jawrot,color='green')
    # Teeth hang from the free underside sockets.
    for idx in [0,1]:
        c.attach('3005',to=upper.hole[idx],by=('stud',0),orient=jawrot,color='white')
    # Smooth, elongated snout surface.
    for i in [0,1]:
        c.attach('2431',to=upper.stud[i],by=('hole',2),orient=jawrot,color='green')
    # Eyes sit on the rear of the hinged jaw, pointing to either side.
    for i,turn in [(4,0),(5,180)]:
        eye=c.attach('4070',to=upper.stud[i],by=('hole',1),orient=jawrot@spin(UP,turn),color='green')
        c.attach('98138p07',to=eye.open[0],by=('tube',0),color='white')
    # Tail narrows from two studs to one.
    tail=c.add('3003',pose=at(z=5),color='green')
    on(c,'85984',tail,0,5.5,'green')
    tip=c.add('3004',pose=at(x=-.5,z=7)@spin(UP,90),color='dark green')
    on(c,'85984',tip,-.5,7,'green',spin(UP,90))

    for x,turn in [(-2.5,270),(2.5,90)]:
        for z in [.5,3.5]:
            c.add('3040b',pose=at(x=x,z=z)@spin(UP,turn),color='green')
    return c


def pirate():
    p=Assembly('Captain Redcoat')
    boots=[]
    for x in [-1.5,1.5]:
        boot=p.add('3004',pose=at(x=x)@spin(UP,90),color='black')
        leg=on(p,'3004',boot,x,0,'dark blue',spin(UP,90))
        boots.append(leg)
    belt=on(p,'2456',boots[0],0,0,'black',by=2)
    coat=on(p,'3001',belt,0,0,'red')
    chest=on(p,'3001',coat,0,0,'red')
    # White shirt between the red lapels.
    front=p.attach('44728',to=chest.stud[2],by=('hole',0),orient=ID,color='white')
    p.attach('3069b',to=front.open[0],by=('hole',0),color='white')
    # Hands and sleeves on the broad belt's outer studs.
    for x in [-2.5,2.5]:
        hand=on(p,'3005',belt,x,-.5,'yellow')
        if x==2.5:
            cuff=p.attach('44728',to=hand.stud[0],by=('hole',0),orient=ID,color='white')
            sleeve=on(p,'60481a',cuff,x,.5,'red',by=0)
            spacer=p.attach('6141',to=cuff.open[2],by=('tube',0),color='red')
            griprot=spin((0,0,1),-80)@spin((1,0,0),90)
            grip=p.attach('61252',to=spacer.stud[0],by=('hole',0),orient=griprot,color='light bluish gray')
            blade=p.attach('3957b',to=grip.clip[0],by=('bar',0),orient=spin((0,0,1),10)@spin((1,0,0),180),slide=35,color='light bluish gray')
            guard=p.attach('6141',to=grip.stud[0],by=('tube',0),color='dark bluish gray')
            p.attach('2431',to=guard.stud[0],by=('hole',0),orient=spin((0,0,1),100)@spin((1,0,0),90),color='light bluish gray')
        else:
            on(p,'60481a',hand,x,.5,'red',by=0)
    # Face: a black eye-patch band above a yellow chin.
    chin=on(p,'3003',front,0,0,'yellow')
    eyes=[]
    for x in [-.5,.5]:
        eyes.append(on(p,'47905',chin,x,-.5,'black'))

    for eye in eyes:
        p.attach('3005',to=eye.open[1],by=('hole',0),orient=spin((1,0,0),-90),color='yellow')
    p.attach('98138p07',to=eyes[0].open[0],by=('tube',0),color='white')
    p.attach('6141',to=eyes[1].open[0],by=('tube',0),color='dark bluish gray')
    hat=on(p,'2456',eyes[0],0,0,'black',by=4)
    for x,rot in [(-.5,spin(UP,270)),(.5,spin(UP,90))]:
        for z in [-.5,.5]:
            crest=on(p,'3040b',hat,x,z,'black',rot)
    return p


def build():
    a=Assembly('The Crocodile and the Captain')
    ground=a.add('91405',color='bright green')
    # Sand patches and low tropical flowers frame the encounter.
    for x,z in [(4,-5),(-5,-3)]:
        sand=on(a,'3022',ground,x,z,'tan')
        on(a,'3068b',sand,x,z,'dark tan')
    for x,z in [(5.5,5.5),(-6.5,1.5),(5.5,-1.5)]:
        plant=a.attach('4727',to=ground.stud.near((20*x,0,20*z)),by=('tube',0),orient=ID,color='bright green')
        a.attach('33291',to=plant.open[0],by=('tube',0),orient=ID,color='bright light orange')
    # Shallow river plates form a continuous support surface.
    water=[]
    for x in [-3,-1,1,3]:
        water.append(on(a,'3020',ground,x,2,'medium azure',spin(UP,90)))
    for x in [-2,2]:
        on(a,'3031',ground,x,6,'blue')
    # Crocodile authored in a local frame, seated to the river.
    c=crocodile()
    # Origin puts the bottom of each body brick onto the river surface.
    a.add(c,pose=move(-20,-32,0))
    # Barrel, with octagonal lower staves, a dark iron hoop and wooden lid.
    lower=[]
    for z,rot in [(-6.5,ID),(-5.5,spin(UP,180))]:
        lower.append(on(a,'3660b',ground,-1,z,'reddish brown',rot))
    band=on(a,'87081',lower[0],-1,-6,'black',by=3)
    upper=[]
    for z in [-7,-5]:
        upper.append(on(a,'3002',band,-1.5,z,'reddish brown',by=3 if z==-7 else 2))
        on(a,'30136',band,.5,z,'dark orange',spin(UP,90),by=1 if z==-7 else 0)
    lid=[]
    for z,base in zip([-7,-5],upper):
        lid.append(on(a,'3020',base,-1,z,'tan'))
    # The captain faces down the river, directly into the open jaws.
    p=pirate()
    a.add(p,pose=move(-20,-104,-120)@spin(UP,180))
    return a


if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=120,el=23)

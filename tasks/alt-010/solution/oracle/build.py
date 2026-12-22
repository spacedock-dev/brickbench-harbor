"""A brick-built little mage with a swept, floppy golden hat."""
from brickagent import Assembly, UP, move, spin, connectors, check, view


def seated(model, stem, color, pose, supports):
    """Seat a planned grid position using an exact, authored stud connection."""
    if not isinstance(supports, (list, tuple)):
        supports = [supports]
    for kind in ('hole', 'tube'):
        for c in connectors(stem, kind):
            point = pose(c.at)
            for support in supports:
                for stud in (*support.stud, *support.open):
                    if sum((a-b)**2 for a,b in zip(point, stud.at)) < 1e-9:
                        index = int(c.address.split('[')[1][:-1])
                        return model.attach(stem, color=color, to=stud, by=(kind,index), orient=pose)
    raise ValueError(f'No stud seats {stem} at {pose.t}')


def build():
    m = Assembly('The little golden-hat mage')
    turn = spin(UP,90)
    legs=[]
    for x in (-40,40):
        sole=m.add('3795',color='reddish brown',pose=move(x,-8,-20)@turn)
        toe=seated(m,'3002','reddish brown',move(x,-32,-50)@turn,sole)
        heel=seated(m,'3002','reddish brown',move(x,-32,10)@turn,sole)
        seated(m,'3068b','dark tan',move(x,-40,-60),toe)
        cuff=seated(m,'3660b','reddish brown',move(x,-56,10),heel)
        stripe=cuff
        for y,col in ((-64,'tan'),(-72,'dark azure'),(-80,'tan'),(-88,'orange')):
            stripe=seated(m,'3023b',col,move(x,y,10),stripe)
        legs.append(seated(m,'3004','dark blue',move(x,-112,10),stripe))
    waist=seated(m,'3020','medium azure',move(0,-120,20),legs)
    lower=[seated(m,'3002','blue',move(x,-144,20),waist) for x in (-30,30)]
    platform=seated(m,'3031','blue',move(0,-152,20),lower)
    layer=[platform]
    forearm_mount=seated(m,'30414','blue',move(0,-176,-10),layer)
    layer=[forearm_mount,
           seated(m,'3004','dark blue',move(-20,-176,10),layer),
           seated(m,'3004','dark blue',move(20,-176,10),layer),
           seated(m,'3001','blue',move(0,-176,40),layer)]
    layer=[seated(m,'3001','blue',move(0,-200,z),layer) for z in (0,40)]
    front=seated(m,'30414','blue',move(0,-224,-10),layer)
    back=seated(m,'3001','blue',move(0,-224,40),layer)
    middle=[seated(m,'3004','dark blue',move(x,-224,10),layer) for x in (-20,20)]
    neck=[front,back,*middle]
    face_low=[seated(m,'3002','black',move(x,-248,20),neck) for x in (-30,30)]
    face_mid=[seated(m,'3002','black',move(x,-272,20),face_low) for x in (-30,30)]
    rails=[]
    for x in (-30,30):
        rail=seated(m,'2926','black',move(x,-280,40)@turn,face_mid)
        rails.append(rail)
        m.attach('6014b',color='yellow',to=rail.hinge[0],by=('hinge',0))
    cap=[seated(m,'3002','black',move(x,-304,20),rails) for x in (-30,30)]
    brim=seated(m,'3032','yellow',move(0,-312,20),cap)
    brim_slopes=[]
    for x in (-40,40):
        brim_slopes.append(seated(m,'3037','yellow',move(x,-336,-10),brim))
        brim_slopes.append(seated(m,'3037','yellow',move(x,-336,50)@spin(UP,180),brim))
    crown=[
        seated(m,'6081','yellow',move(0,-368,10),brim_slopes),
        seated(m,'6081','yellow',move(0,-368,30)@spin(UP,180),brim_slopes),
    ]
    crown_mid=seated(m,'3001','yellow',move(0,-384,20),crown)
    hinge=seated(m,'92582','black',move(0,-392,20),crown_mid)
    tail=m.attach('30387',color='yellow',to=hinge.hinge[0],by=('hinge',1),orient=spin((0,0,1),-45))
    seated(m,'6081','yellow',tail.pose@move(0,-16,0),tail)
    droop=m.attach('30387',color='yellow',to=tail.hinge[0],by=('hinge',1),orient=spin((0,0,1),45))
    seated(m,'6081','yellow',droop.pose@move(0,-16,0),droop)

    # A pair of raised lapels frame the featureless face.
    forward=spin((1,0,0),90)
    for x in (-20,20):
        seated(m,'3039','blue',move(x,-234,-44)@forward,front)
    # The left sleeve bends down into a broad forearm across the coat.
    left_sleeve=seated(m,'3002','blue',move(-70,-168,20),lower)
    elbow=seated(m,'3004','dark blue',move(-50,-192,0)@turn,left_sleeve)
    seated(m,'3039','blue',move(-50,-216,20)@spin(UP,-90),elbow)
    crossed=seated(m,'3460','medium azure',move(20,-166,-28)@forward,forearm_mount)
    for x in (-20,60):
        seated(m,'3023b','dark azure',move(x,-166,-36)@forward,crossed)
        seated(m,'93273','medium azure',move(x,-166,-28)@forward@turn,crossed)

    # The other bent sleeve reaches the upper grip.
    elbow=seated(m,'3004','dark blue',move(50,-168,20)@turn,lower)
    arm=seated(m,'3002','blue',move(70,-192,20),elbow)
    seated(m,'3039','blue',move(50,-216,20)@spin(UP,90),arm)
    upper_glove=seated(m,'3660b','reddish brown',move(100,-216,10),arm)

    # Two mittens encircle the shaft. The lower grip joins the upper sleeve.
    shaft=None
    for i,col in enumerate(['dark orange']*4+['reddish brown']):
        pose=move(110,-24*(i+1),10)
        if shaft is None:
            shaft=m.add('3062b',color=col,pose=pose)
        else:
            shaft=seated(m,'3062b',col,pose,shaft)
    shaft=seated(m,'30136','dark orange',move(120,-144,10),shaft)
    lower_glove=seated(m,'3660b','reddish brown',move(100,-168,10),shaft)
    seated(m,'3062b','reddish brown',move(110,-192,10),lower_glove)
    shaft=seated(m,'30136','dark orange',move(120,-240,-10),upper_glove)
    shaft=seated(m,'30136','dark orange',move(140,-264,-10),shaft)
    shaft=seated(m,'30136','dark orange',move(140,-288,-10),shaft)
    shaft=seated(m,'3010','reddish brown',move(120,-312,-10),shaft)
    for x in (90,110):
        seated(m,'3040b','reddish brown',move(x,-336,-10),shaft)
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=20,el=15)

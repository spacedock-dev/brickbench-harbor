"""Flower Thief: a mischievous mountain goat on a blue hatchback."""
from brickagent import Assembly, ID, UP, move, spin, check, view, connectors


def seated(a, stem, xyz, supports, color, orient=ID, hole=0):
    """Seat the requested origin on an actual stud, retaining an authored join."""
    if not isinstance(supports, (list,tuple)):
        supports=[supports]
    pose=move(*xyz)@orient
    kind='hole' if len(connectors(stem,'hole')) else 'tube'
    target=pose(connectors(stem,kind)[hole].at)
    choices=[(b, getattr(b,kind).near(target)) for b in supports for kind in ('stud','open') if len(getattr(b,kind))]
    b,c=min(choices,key=lambda t:sum((u-v)**2 for u,v in zip(t[1].at,target)))
    assert max(abs(u-v) for u,v in zip(c.at,target))<1e-5,(stem,xyz,target,c.at)
    return a.attach(stem,to=c,by=(kind,hole),orient=orient,color=color)


def hatchback():
    a=Assembly('Blue hatchback')
    # Two hidden supports allow a securely attached display model with true wheels.
    feet=[]; axles=[]
    for x in (-50,50):
        b=a.add('3004',pose=move(x,-24,0)@spin(UP,90),color='black'); feet.append(b)
        ax=seated(a,'2926',(x,-32,0),b,'black',spin(UP,90),hole=1); axles.append(ax)
        for i in range(2):
            rim=a.attach('6014b',to=ax.hinge[i],by=('hinge',0),color='yellow')
            a.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    decks=[seated(a,'3031',(-40,-40,0),axles,'blue',hole=4), seated(a,'3031',(40,-40,0),axles,'blue',hole=8)]
    body=[seated(a,'3001',(x,-64,0),decks,'blue',spin(UP,90)) for x in (-20,20)]
    for x,ang in ((70,90),(-70,-90)):
        nose=seated(a,'30414',(x,-64,0),decks,'blue',spin(UP,ang)); body.append(nose)
        for z in (-20,20):
            body.append(seated(a,'3004',(50 if x>0 else -50,-64,z),decks,'dark blue',spin(UP,90)))
        for index in (0,3):
            a.attach('6141',to=nose.open[index],by=('tube',0),color='trans orange' if x>0 else 'red')
        a.attach('85984',to=nose.open[1],by=('hole',0),color='black')
    for x,angle in ((70,90),(-70,-90)):
        for z in (-20,20):
            seated(a,'3039',(x,-88,z),body,'blue',spin(UP,angle),hole=1)
    glazing=[]
    for z in (-20,20):
        glazing.append(seated(a,'3039',(30,-88,z),body,'trans clear',spin(UP,90),hole=1))
        glazing.append(seated(a,'3004',(-30,-88,z),body,'dark blue',spin(UP,90)))
    for z in (-30,30):
        glazing.append(seated(a,'3065',(0,-88,z),body,'trans clear'))
    roof=seated(a,'3031',(0,-96,0),glazing,'blue')
    return a, feet, roof


def goat():
    g=Assembly('Goat with two curved horns')
    legs=[]
    for x in (-30,30):
        for z in (-10,10):
            legs.append(g.add('3005',pose=move(x,-24,z),color='white'))
    body=[]
    body.append(seated(g,'6215',(-20,-48,0),legs,'white',spin(UP,180),hole=2))
    body.append(seated(g,'6215',(20,-48,0),legs,'white',hole=2))
    neck=[]
    for z in (-10,10):
        neck.append(seated(g,'60481a',(50,-96,z),body,'white',spin(UP,-90)))
    head=seated(g,'6215',(60,-120,0),neck,'white')
    for z,angle in ((-10,0),(10,180)):
        bracket=seated(g,'44728',(60,-128,z),head,'white',spin(UP,angle))
        # Opposing brackets place the eyes and horns on both sides of the head.
        eye=bracket.open.near((70,-118,-26 if z<0 else 26))
        horn=bracket.open.near((50,-118,-26 if z<0 else 26))
        g.attach('98138p07',to=eye,by=('tube',0),color='white')
        g.attach('50950',to=horn,by=('hole',1),orient=spin((1,0,0),90) @ (ID if z<0 else spin((0,0,1),180)),color='tan')
        seated(g,'3069b',(60,-136,z),bracket,'white')
    # Rounded haunches, with a small smooth white tail/back ridge.
    seated(g,'3069b',(-30,-56,0),body,'white',spin(UP,90))
    return g, legs


def flower():
    f=Assembly('Red flower in purple pot')
    pot=f.add('3941',pose=move(0,-24,0),color='dark purple')
    rim=f.attach('33291',to=pot.stud[0],by=('tube',0),color='bright light orange')
    stem=f.attach('4070',to=rim.open[0],by=('hole',1),color='green')
    for i in range(3):
        if i in (0,2):
            leaf=f.attach('4727',to=stem.stud[0],by=('tube',0),color='bright green')
            stem=f.attach('4070',to=leaf.open[0],by=('hole',1),color='green')
        else:
            stem=f.attach('4070',to=stem.stud[0],by=('hole',1),color='green')
    # A four-petal pinwheel blossom, built flat then turned toward the goat.
    bloom=Assembly('Scarlet four petal flower')
    core=bloom.add('3003',color='red')
    for point,angle,hole in (((-10,0,-10),180,0),((10,0,-10),-90,0),((10,0,10),0,0),((-10,0,10),90,0)):
        bloom.attach('85984',to=core.stud.near(point),by=('hole',hole),orient=spin(UP,angle),color='red')
    # Offset the blossom upward to leave space above the upper leaf.
    f.attach(bloom,to=stem.open[0],by=core.hole[0],orient=spin((1,0,0),90),color='red')
    return f,pot


def build():
    s=Assembly('Flower Thief')
    lawn=s.add('91405',color='bright green')
    road=seated(s,'3029',(-40,-8,-40),lawn,'dark bluish gray')
    car,feet,roof=hatchback()
    parked=s.attach(car,to=road.stud.near((-90,-8,-50)),by=feet[0].hole[0],orient=ID)
    # Place the goat by one foot; all four legs seat on the same studded roof.
    animal,legs=goat()
    s.attach(animal,to=parked.connector(roof.stud.near((-30,-96,-10))),by=legs[0].hole[0],orient=ID)
    # Bonded stone wall: two masonry courses, eight studs long, two studs wide.
    wall=Assembly('Low garden wall')
    lower=[]
    for z in (-40,40):
        lower.append(wall.add('3001',pose=move(0,-24,z)@spin(UP,90),color='dark tan'))
    top=[]
    top.append(seated(wall,'3001',(0,-48,0),lower,'light bluish gray',spin(UP,90)))
    for z in (-70,-50,50,70):
        top.append(seated(wall,'3004',(0,-48,z),lower,'light bluish gray'))
    caps=[]
    for z in (-40,40):
        caps.append(seated(wall,'3020',(0,-56,z),top,'tan',spin(UP,90)))
    s.attach(wall,to=lawn.stud.near((150,0,-110)),by=lower[0].hole[0],orient=ID)
    plant,pot=flower()
    # A turntable rotates the entire flower to face the reaching goat.
    turn=seated(wall,'3680',(0,-64,0),caps,'blue')
    crown=wall.attach('3679',to=turn.hinge[0],by=('hinge',0),orient=spin(UP,-45),color='light bluish gray')
    wall.attach(plant,to=crown.stud[0],by=pot.hole[0],orient=spin(UP,-45))
    # Small border plants keep the composition grounded in a garden setting.
    for xyz in ((-130,-24,110),(-90,-24,110),(110,-24,110)):
        seedling=seated(s,'3062b',xyz,lawn,'dark orange')
        s.attach('33291',to=seedling.open[0],by=('tube',0),color='bright green')
    return s

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=-30,el=25)
    view(model,'/work/back.png',az=220,el=25)

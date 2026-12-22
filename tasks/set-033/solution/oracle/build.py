"""Test Chamber 07: a physically connected LEGO portal diorama."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, measure, connectors

WALL = spin((1,0,0), -90)

def portal(name, hue, reserved):
    a=Assembly(name)
    a.add('3035', pose=move(-20,0,0) @ spin(UP,90), color='black')
    a.add('3034', pose=move(40,0,0) @ spin(UP,90), color='black')
    anchors={(x,z) for x in [-30,30] for z in [-50,50]}
    anchors.update((x,z) for x in [-50,50] for z in [-10,10])
    for x in [-50,-30,-10,10,30,50]:
        for z in [-70,-50,-30,-10,10,30,50,70]:
            if abs(x)==10 and z in reserved:continue
            outside=x*x+max(0,abs(z)-20)**2 > 48**2
            a.add('3024' if (x,z) in anchors else '3070b',pose=move(x,-8,z),color='white' if outside else 'black')
    for x,z,angle in [(0,-20,0),(0,-20,270),(0,20,90),(0,20,180)]:
        a.add('79393', pose=move(x,-16,z) @ spin(UP,angle), color=hue)
    for x in [-50,50]:
        a.add('3069b',pose=move(x,-16,0) @ spin(UP,90),color=hue)
    return a

def upper_figure(a, support):
    torso=a.attach('973p5a',to=support.open[1],by=('hole',0),orient=spin(UP,180),color='orange')
    for stem,i,angle in [('3818',0,240),('3819',1,110)]:
        arm=a.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='orange')
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat')
    head=a.attach('3626bpq3',to=torso.pin[0],by=('socket',0),yaw=-12,color='light nougat')
    a.attach('6093a',to=head.open[0],by=('hole',0),color='dark brown')

def cube():
    a=Assembly('Weighted Companion Cube')
    base=a.add('3031',color='dark bluish gray')
    for z in [-20,20]:
        a.add('3001',pose=move(0,-24,z),color='light bluish gray')
    # Central layer has four independently mounted face medallions.
    for x,z,angle in [(0,-30,0),(0,30,180),(-30,0,270),(30,0,90)]:
        b=a.add('11211',pose=move(x,-48,z)@spin(UP,angle),color='dark bluish gray')
        panel=a.attach('87580',to=b.open[0],by=('hole',0),orient=spin(UP,angle)@spin((1,0,0),90),color='light bluish gray')
        a.attach('39739',to=panel.open[0],by=('hole',0),yaw=45,color='bright pink')
    for x in [-30,30]:
        for z in [-30,30]:a.add('3005',pose=move(x,-48,z),color='light bluish gray')
    a.add('3003',pose=move(0,-48,0),color='dark bluish gray')
    for z in [-20,20]:a.add('3001',pose=move(0,-72,z),color='light bluish gray')
    top=a.add('3031',pose=move(0,-80,0),color='dark bluish gray')
    cap=a.attach('87580',to=top.stud[5],by=('hole',0),color='light bluish gray')
    a.attach('39739',to=cap.open[0],by=('hole',0),yaw=45,color='bright pink')
    for x,z,ang in [(-30,0,90),(30,0,90),(0,-30,0),(0,30,0)]:
        a.add('3069b',pose=move(x,-88,z)@spin(UP,ang),color='light bluish gray')
    for x,z in [(-30,-30),(-30,30),(30,-30),(30,30)]:a.add('3070b',pose=move(x,-88,z),color='light bluish gray')
    return a,base.hole[0]

def turret():
    a=Assembly('Sentry Turret')
    hub=a.add('30033',pose=move(0,-56,0),color='white')
    for index,rot in [(0,spin((0,0,1),55)),(7,spin((0,0,1),-55)),(3,spin((1,0,0),55)@spin(UP,90))]:
        joint=a.attach('11090',to=hub.bar[index],by=('clip',0),orient=rot,color='white')
        a.attach('87994',to=joint.clip[1],by=('bar',0),orient=rot,slide=-31,color='white')
    # Rounded white body, with a separate front lens mount on the same deck.
    a.add('18674',pose=move(0,-64,0),color='white')
    a.add('3021',pose=move(0,-72,10)@spin(UP,90),color='white')
    body=a.add('3941',pose=move(0,-96,0),color='white')
    a.attach('30367a',to=body.stud[0],by=('hole',0),color='white')
    sensor=a.add('11211',pose=move(0,-96,30)@spin(UP,180),color='white')
    mask=a.attach('18674',to=sensor.open[0],by=('hole',3),orient=WALL,color='white')
    bezel=a.attach('6141',to=mask.open[0],by=('tube',0),color='black')
    a.attach('98138',to=bezel.stud[0],by=('tube',0),color='trans red')
    return a

def _chamber():
    m=Assembly('PORTAL • TEST CHAMBER 07')
    # Interleaved plate foundation. The contrasting rim gives a finished display base.
    for x in [-160,0,160]:
        for z in [-160,-80,0,80,160]:m.add('3035',pose=move(x,0,z),color='black')
    deck=[]
    for x in [-120,120]:
        for z in [-140,-20,100]:deck.append(m.add('3028',pose=move(x,-8,z),color='dark bluish gray'))
    for x in [-160,0,160]:deck.append(m.add('3034',pose=move(x,-8,180),color='dark bluish gray'))
    def deck_stud(x,z):
        return min((s for b in deck for s in b.stud),key=lambda s:(s.at[0]-x)**2+(s.at[2]-z)**2)
    # Back wall: upright SNOT sheets with native stud-grid paneling.
    for x in [-230,-110,10,130,230]:
        s=m.attach('87087',to=deck_stud(x,-190),by=('hole',0),orient=spin(UP,180),color='dark bluish gray')
        if x in [-230,10]:
            m.attach('3028',to=s.open[0],by=('hole',5),orient=WALL,color='white')
    # The upper sheets are joined to the reinforcing ribs behind the wall.
    for x in [-120,120]:m.add('3028',pose=move(x,-192,-172)@WALL,color='white')
    # Back reinforcing ribs bind the upper sheets to the foundation.
    for x in [-230,-110,10,130,230]:
        for level in range(1,10):
            stem='87087' if level in [5] else '3005'
            m.add(stem,pose=move(x,-32-24*level,-190)@spin(UP,180),color='dark bluish gray')
    # 2x2 white wall panels, with a recessed portal area.
    blue=portal('Blue Wall Portal','medium blue',[10])
    for x in range(-220,221,40):
        for y in range(-32,-233,-40):
            if -160<=x<=-40 and -192<=y<=-72:continue
            m.add('3022' if y==-232 or (y==-192 and x in [100,140,180]) or (y in [-152,-112,-72] and x in [100,140,180,220]) else '3068b',pose=move(x,y,-164)@WALL,color='white')
    m.add(blue,pose=move(-100,-132,-164)@WALL)
    # Figure mounting brick occupies the throat, with its side studs facing upward.
    for z in [-156,-148,-140,-132]:m.add('3023',pose=move(-100,-122,z)@WALL,color='black')
    mount=m.add('11211',pose=move(-100,-122,-108)@WALL,color='black')
    m.attach('3069b',to=mount.stud[0],by=('hole',0),orient=WALL,color='black')
    upper_figure(m,mount)
    # White tiled floor, punctuated by an orange inset and red pressure plate.
    for x in range(-220,221,40):
        for z in range(-150,191,20):
            if -160<=x<=-40 and -20<=z<=140:continue
            if 20<=x<=140 and 40<=z<=160:continue
            if 140<=x<=220 and -100<=z<=0:continue
            if x==180 and z<=110:
                p=m.add('3794b',pose=move(x,-16,z),color='white')
                m.attach('98138',to=p.open[0],by=('tube',0),color='yellow')
            else:
                m.add('3069b',pose=move(x,-16,z),color='dark bluish gray' if z==190 else 'white')
    orange=portal('Orange Floor Portal','orange',[-30,-10])
    # A pair of brackets grips the back holes of the inverted legs.
    m.add(orange,pose=move(-100,-16,60))
    for stem,x in [('3816c',-110),('3817c',-90)]:
        m.add('3024',pose=move(x,-24,30),color='black')
        bracket=m.add('36840',pose=move(x,-32,30)@spin(UP,180),color='black')
        m.attach(stem,to=bracket.open[0],by=('hole',0),orient=spin((1,0,0),180),color='orange')
    # Red button raised in a square white surround.
    button_holes={(80+c.at[0],100+c.at[2]) for c in connectors('11213','hole')}
    for x in [30,50,70,90,110,130]:
        for z in [50,70,90,110,130,150]:
            m.add('3024' if (x,z) in button_holes else '3070b',pose=move(x,-16,z),color='white')
    for x in [10,150]:
        for z in [50,70,90,110,130,150]:
            p=m.add('3024' if x==150 and z==110 else '3070b',pose=move(x,-16,z),color='white')
            if x==150 and z==110:m.attach('98138',to=p.stud[0],by=('tube',0),color='yellow')
    red=m.add('11213',pose=move(80,-24,100),color='red')
    for stud in red.stud:
        if abs(stud.at[0]-80)>40 or abs(stud.at[2]-100)>40:
            m.attach('98138',to=stud,by=('tube',0),color='red')
    c,anchor=cube()
    m.attach(c,to=red.stud[2],by=anchor,orient=ID)
    # Complete the floor around the independently standing tripod.
    for x in [150,170,190,210]:
        for z in [-90,-70,-50,-30,-10]:
            if x in [170,190]:continue
            m.add('3070b',pose=move(x,-16,z),color='white')
    for x in [130,230]:
        for z in [-90,-70,-50,-30,-10]:
            m.add('3070b',pose=move(x,-16,z),color='white')
    for z in [-90,-70,-50,-30,-10]:
        p=m.add('3794b',pose=move(180,-16,z),color='white')
        m.attach('98138',to=p.open[0],by=('tube',0),color='yellow')
    t=turret()
    m.add(t,pose=move(140,-16-measure(t)[1][1],-80))
    # Wall light bands and control/status panels.
    for x in range(-210,211,20):
        p=m.add('3024',pose=move(x,-242,-156)@WALL,color='dark bluish gray')
        m.attach('3070b',to=p.stud[0],by=('hole',0),color='trans light blue' if abs(x)<190 else 'white')
    for x in range(-230,231,20):
        m.add('3070b',pose=move(x,-222,-156)@WALL,color='white')
    for x in [90,110,130,150,170,190]:
        m.add('2412b',pose=move(x,-192,-156)@WALL@spin(UP,90),color='light bluish gray')
    # Oversized, brick-built chamber number below the ventilation bank.
    zero=['111','101','101','101','111']
    seven=['111','001','010','010','010']
    pixels={(210-20*c,-142+20*r) for r,row in enumerate(zero) for c,v in enumerate(row) if v=='1'}
    pixels.update((130-20*c,-142+20*r) for r,row in enumerate(seven) for c,v in enumerate(row) if v=='1')
    for x in range(90,231,20):
        for y in range(-162,-61,20):
            m.add('3070b',pose=move(x,y,-156)@WALL,color='black' if (x,y) in pixels else 'white')
    return m

def build():
    """Return the complete 683-piece model, facing the default viewing direction."""
    scene=Assembly('Portal Laboratory — Test Chamber 07')
    scene.add(_chamber(),pose=spin(UP,180))
    return scene

if __name__=='__main__':
    model=build()
    checked=check(model)
    assert 400 <= len(checked) <= 4000
    destination=Path(__file__).resolve().parent
    model.write(destination / 'model.mpd')
    view(model,destination / 'preview.png',az=330,el=28)
    view(model,destination / 'detail.png',az=30,el=36)

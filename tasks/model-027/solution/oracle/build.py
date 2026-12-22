"""Little Blue Toy Express -- fixed-wheel, stud-connected display model."""
from brickagent import Assembly, ID, UP, Pose, move, spin, connectors, check, view, parts

FACE = Pose((0,1,0, 0,0,1, 1,0,0))

def build():
    m = Assembly('Little Blue Toy Express')

    def seat(stem, support, x, z, color, angle=0, by=None):
        orient = spin(UP, angle)
        candidates = ([connectors(stem, by[0])[by[1]]] if by else connectors(stem,'hole'))
        targets = list(support.stud) + list(support.open)
        pairs=[]
        for c in candidates:
            dx, _, dz = orient(c.at)
            for target in targets:
                dist=(target.at[0]-x-dx)**2+(target.at[2]-z-dz)**2
                pairs.append((dist,c,target))
        _,c,target=min(pairs,key=lambda pair:pair[0])
        by=(c.type,c.index)
        p = m.attach(stem, to=target, by=by, orient=orient, color=color)
        assert abs(p.pose.t[0]-x)<.001 and abs(p.pose.t[2]-z)<.001, (stem, x,z,p.pose.t)
        return p

    # Narrow, continuous plinth. The upper deck bridges the lower seam.
    bottom = [m.add('3028', pose=move(x,0,0), color='black') for x in (-120,120)]
    deck = []
    deck.append(seat('3029',bottom[0],0,0,'tan'))
    for x, b in zip((-180,180),bottom):
        deck.append(seat('3032',b,x,0,'tan'))
    for x in (-180,-60,60,180):
        b = bottom[0 if x<0 else 1]
        for z in (-50,50):
            rim=seat('3666',b,x,z,'tan')
            seat('6636',rim,x,z,'tan')
    # Rails are tiled around the mounting studs for the fixed wheel supports.
    for x in range(-230,240,20):
        if x in (-170,-110,-50,70,170):
            continue
        d = min(deck,key=lambda p:min(abs(c.at[0]-x) for c in p.stud))
        for z in (-30,30):
            seat('3070b',d,x,z,'dark bluish gray')

    def deck_at(x):
        return min(deck,key=lambda p:min(abs(c.at[0]-x) for c in p.stud))

    def wheel_unit(hub):
        w=Assembly('Fixed wheel '+hub)
        disc=w.add('18674',color='black')
        cap=w.attach('4740',to=disc.open[0],by=('tube',0),orient=ID,color=hub)
        w.attach('98138',to=cap.open[0],by=('tube',0),orient=ID,color='light bluish gray')
        return w,disc.tube[0]

    wheels={c:wheel_unit(c) for c in ('blue','red')}
    def underframe(xs,hub):
        supports=[]
        for x in xs:
            # A hidden central pier lifts the wheel edges clear of the rails.
            pier=seat('3022',deck_at(x),x+10,0,'black')
            pier=seat('3022',pier,x+10,0,'black')
            middle=seat('3003',pier,x+10,0,'red')
            supports.append(middle)
            # Holders reach the same level as the central pier.
            for z,angle in ((-30,0),(30,180)):
                foot=seat('3024',deck_at(x),x,z,'black')
                foot=seat('3024',foot,x,z,'black')
                holder=seat('87087',foot,x,z,'red',angle)
                unit,ref=wheels[hub]
                m.attach(unit,to=holder.open[0],by=ref,orient=spin((1,0,0),90 if z<0 else -90))
        return supports

    eng_support=underframe((-170,-110,-50),'blue')
    frame=seat('3030',eng_support[0],-100,0,'red')
    # Running board: small red extensions beyond the blue body.
    # Main boiler foundation, six studs long and four wide.
    low=[]
    for z in (-20,20):
        low.append(seat('2456',frame,-140,z,'blue'))
    cablow=[seat('3001',frame,-40,z,'blue') for z in (-20,20)]

    # Front SNOT wall and the recessed circular face.
    front=seat('11211',low[0],-190,0,'blue',-90)
    for z in (-30,30):
        seat('3005',low[0 if z<0 else 1],-190,z,'blue')
    for z,base in zip((-20,20),low):
        seat('3002',base,-150,z,'blue')
        seat('3003',base,-100,z,'blue')
    # Use the front wall as a reference for the upper boiler course.
    upper=[]
    for z in (-20,20):
        # The six-stud bricks span the entire course below.
        upper.append(seat('2456',front,-140,z,'blue'))

    face=m.attach('60474',to=front.open[0],by=('hole',4),orient=FACE,color='light bluish gray')
    # Printed eyes, smile and gently raised nose; remaining studs become cheeks/rim.
    for idx in (2,6):
        m.attach('98138p07',to=face.stud[idx],by=('tube',0),orient=FACE,color='white')
    m.attach('3069bp69',to=face.stud[4],by=('hole',2),orient=FACE @ spin(UP,180),color='light bluish gray')
    nose=m.attach('15573',to=face.stud[3],by=('hole',0),orient=FACE,color='light bluish gray')
    m.attach('98138',to=nose.open[0],by=('tube',0),orient=FACE,color='light bluish gray')
    for idx in (0,1,5,9,10,11):
        m.attach('98138',to=face.stud[idx],by=('tube',0),orient=FACE,color='light bluish gray')

    # Curved boiler shoulders. A flat front saddle carries the chimney.
    saddle=seat('3020',upper[0],-180,0,'blue',90)
    for z in (-30,30):
        seat('3069b',saddle,-180,z,'blue')
    chimney=seat('18674',saddle,-180,0,'black')
    stem=m.attach('3062b',to=chimney.open[0],by=('tube',0),orient=ID,color='black')
    stem=m.attach('3062b',to=stem.open[0],by=('tube',0),orient=ID,color='black')
    brim=m.attach('4740',to=stem.open[0],by=('tube',0),orient=ID,color='black')
    m.attach('98138',to=brim.open[0],by=('tube',0),orient=ID,color='black')
    for x in (-140,-100):
        for z,base,angle,by in ((-20,upper[0],0,('hole',2)),(20,upper[1],180,('hole',2))):
            seat('15068',base,x,z,'blue',angle,by)

    # Cab: two open side windows, a rear window and solid blue corner pillars.
    cabmid=[seat('3001',p,-40,z,'blue') for p,z in zip(cablow,(-20,20))]
    windows=[]
    for z,base in zip((-30,30),cabmid):
        windows.append(seat('60592',base,-40,z,'blue'))
        for x in (-70,-10):
            p=seat('3005',base,x,z,'blue')
            seat('3005',p,x,z,'blue')
    for x in (-70,-10):
        windows.append(seat('60592',cabmid[0],x,0,'blue',90))
    roof=seat('3958',windows[0],-40,0,'black')
    for x in (-80,-40,0):
        for z,angle in ((-40,0),(40,180)):
            seat('15068',roof,x,z,'black',angle,('hole',2))
        p=seat('3022',roof,x,0,'black')
        seat('3068b',p,x,0,'black')

    # Short visible drawbar between the two vehicles.
    draw=m.add('3710',pose=move(20,-48,-10),color='black')
    # One low wagon, eight studs long, with a warm yellow rim.
    wagon_support=underframe((70,170),'red')
    wagonframe=seat('3035',wagon_support[0],120,0,'red')
    floor=seat('3035',wagonframe,120,0,'dark orange')
    for z in (-30,30):
        side=seat('3008',floor,120,z,'yellow')
        seat('4162',side,120,z,'yellow')
    for x in (50,190):
        end=seat('3004',floor,x,0,'yellow',90)
        seat('3069b',end,x,0,'yellow',90)

    # Several distinct toy blocks, with exposed studs and lively stepped heights.
    red=seat('3003',floor,80,0,'red')
    red=seat('3003',red,80,0,'red')
    seat('3022',red,80,0,'yellow')
    green=seat('3004',floor,120,-10,'bright green')
    seat('3005',green,110,-10,'medium azure')
    purple=seat('3004',floor,120,10,'dark purple')
    purple=seat('3005',purple,110,10,'dark purple')
    seat('3005',purple,110,10,'orange')
    perch=seat('3022',floor,160,0,'medium azure')
    perch=seat('3022',perch,160,0,'medium azure')
    teddybase=seat('18674',perch,160,0,'medium azure')
    m.attach('98382',to=teddybase.open[0],by=('tube',0),orient=ID,color='reddish brown')
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=225,el=23,width=1600,height=1000)

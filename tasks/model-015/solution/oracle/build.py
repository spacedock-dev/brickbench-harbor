from brickagent import Assembly, ID, UP, move, spin, check, view, parts

# All dimensions below are LDraw units. The front is -Z.
def build():
    m = Assembly('Wildflower road van')
    def put(s,x,y,z,c,rot=ID):
        return m.add(s,pose=move(x,y,z)@rot,color=c)
    R=spin(UP,90)
    L=spin(UP,-90)
    # Four transverse chassis panels, bound together by the floor stringers.
    for z in (-120,-40,40,120): put('3035',0,-8,z,'black')
    for x in (-20,20):
        for z in (-80,0,80): put('3020',x,-16,z,'dark bluish gray',R)
    for z in (-100,100):
        for side in (-1,1):
            axle=put('4600',side*60,0,z,'black')
            rim=m.attach('6014b',to=axle.hinge[0 if side<0 else 1],by=('hinge',0),color='white')
            m.attach('6015',to=rim.fixed[0],by=('fixed',0),color='black')
    # Recessed arches leave a clean, uninterrupted second body course.
    for side in (-1,1):
        for z in (-100,100): put('98282',side*60,-32,z,'green',R if side>0 else L)
        for z in (-50,-30,-10,10,30,50): put('3005',side*70,-32,z,'green')
    for z in (-150,150):
        for x in (-70,-50,-30,10,30,50,70): put('3005',x,-32,z,'green')
        mount=put('87087',-10,-32,z,'green',ID if z<0 else spin(UP,180))
        extension=m.attach('3023',to=mount.open[0],by=('hole',0),yaw=90,color='light bluish gray')
        low=max(extension.stud,key=lambda c:c.at[1])
        m.attach('4162',to=low,by=('hole',3),orient=spin((1,0,0),90 if z<0 else -90),color='light bluish gray')
    for y,c in ((-56,'green'),):
        for side in (-1,1):
            for z in (-100,-20,60): put('3010',side*70,y,z,c,R)
            put('3004',side*70,y,120,c,R)
        for z in (-150,150):
            for x in (-70,-30,30,70): put('3005',x,y,z,c)
            if z<0:
                grille=put('11211',0,y,z,c)
                m.attach('2412b',to=grille.open[0],by=('hole',0),orient=spin((1,0,0),90),color='dark bluish gray')
            else:
                for x in (-10,10): put('3005',x,y,z,c)
            for x in (-50,50):
                mount=put('87087',x,y,z,c,ID if z<0 else spin(UP,180))
                if z<0:
                    lamp=m.attach('4032a',to=mount.open[0],by=('tube',0),color='white')
                    m.attach('14769',to=lamp.stud[0],by=('hole',0),orient=lamp.pose,color='trans clear')
                else:
                    m.attach('98138',to=mount.open[0],by=('tube',0),color='trans red')
    # Cream waistline, then a blue sill one brick-equivalent above the lower course.
    for side in (-1,1):
        for z in (-100,-20,60): put('3710',side*70,-64,z,'tan',R)
        put('3023',side*70,-64,120,'tan',R)
        for y in (-72,-80):
            for z in (-100,-20,60): put('3710',side*70,y,z,'blue',R)
            put('3023',side*70,y,120,'blue',R)
    for z in (-150,150):
        put('3460',0,-64,z,'tan')
        for y in (-72,-80): put('3460',0,y,z,'blue')
    # Broad, uninterrupted windshield; blue corner posts and open passenger windows.
    put('64453',0,-152,-150,'trans light blue')
    for side in (-1,1):
        for z in (-150,-10,50,150): put('14716',side*70,-152,z,'blue')
        # Rear passenger window and front open window, with a brick-built dog on the right.
        put('60594',side*70,-152,100,'blue',R if side>0 else L)
        if side<0:
            put('60594',side*70,-152,-80,'blue',L)
        # Solid middle panel is the flower's mounting structure.
        for y in (-104,-128,-152):
            for z in (10,30):
                if side==1 and y==-104 and z==10: continue
                put('3005',side*70,y,z,'blue')
    # Rear glazing, surrounded by the same narrow blue framing.
    put('64453',0,-152,150,'trans light blue',spin(UP,180))
    # Roof frame; overlapping plates make the roof a single rigid assembly.
    for z in (-120,-40,40,120): put('3035',0,-160,z,'blue')
    for x in (-60,-20,20,60):
        for z in (-80,80): put('3034',x,-168,z,'blue',R)
    # Fill the raised halves of the curved shoulders and tie the roof finish.
    for x in (-50,50):
        for z in (-80,80): put('3460',x,-176,z,'blue',R)
    for x in (-20,20):
        for z in (-80,80): put('3034',x,-176,z,'blue',R)
    # Smooth roof surface, rounded shoulders and a cream center stripe.
    for z in range(-140,141,40):
        for x in (-60,60): put('15068',x,-168,z,'blue',R if x>0 else L)
        for x in (-20,20): put('3068b',x,-184,z,'tan' if x==-20 else 'blue')
    # A large six-petal flower integrated into the right middle side panel.
    holder=put('87087',70,-104,10,'blue',R)
    flower=Assembly('Orange flower side mosaic')
    backing=flower.add('35442',color='orange')
    center=flower.add('18674',pose=move(0,-8,0),color='orange')
    flower.attach('14769',to=center.open[0],by=('tube',0),color='yellow')
    m.attach(flower,to=holder.open[0],by=backing.tube[0],color='orange')
    # The dog leans out on two studs of the open window sill.
    dog=Assembly('Biscuit the brown dog')
    lower=[]
    for z in (-10,10):
        for x in (-10,10):
            lower.append(dog.add('87087' if x==10 else '3005',pose=move(x,0,z)@(R if x==10 else ID),color='reddish brown'))
    for z in (-10,10):
        for x in (-10,10):
            b=dog.add('87087',pose=move(x,-24,z)@(R if x==10 else (ID if z<0 else spin(UP,180))),color='reddish brown')
            if x==10:
                dog.attach('98138p07',to=b.open[0],by=('tube',0),color='white')
            else:
                dog.attach('1126',to=b.open[0],by=('hole',0),yaw=90,color='dark brown')
    muzzle=dog.attach('15573',to=lower[1].open[0],by=('hole',0),color='medium nougat')
    dog.attach('98138',to=muzzle.open[0],by=('tube',0),color='black')
    dog.add('3023',pose=move(-10,-32,0)@R,color='reddish brown')
    dog.add('15068',pose=move(0,-24,0)@R,color='reddish brown')
    m.add(dog,pose=move(80,-104,-80))
    # A small upholstered bench is visible through the glazing.
    put('3001',0,-40,-20,'tan')
    put('3020',0,-48,-20,'medium nougat')
    put('3010',0,-72,-10,'tan')
    return m

if __name__ == '__main__':
    model=build()
    assert len(parts(model)) <= 400
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=55,el=22)

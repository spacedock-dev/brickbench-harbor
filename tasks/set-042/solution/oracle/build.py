from brickagent import *
X=(1,0,0)
def alien(tilt=-18, selected=False):
 a=Assembly('alien_looking_up' if tilt else 'chosen_alien')
 # Four-stud-wide body and two individual blue boots.
 base=a.add('3020',color='blue')
 for x in [-30,30]:
  shoe=a.attach('3023',to=base.stud.near((x,0,-10)),by=('hole',0),orient=spin(UP,90),color='dark blue')
 # Uniform body seats across both boots at their common height.
 b=a.add('3001',pose=move(0,-32,0),color='blue')

 # uniform collar with chest insignia and side arm mounts
 cols=[]
 for x in [-30,-10,10,30]:
  c=a.add('87087',pose=move(x,-56,-10),color='blue');cols.append(c)
  arm=a.add('87087' if abs(x)==30 else '3005',pose=move(x,-56,10)@spin(UP,-90 if x<0 else 90),color='blue')
  if abs(x)==30:
   sleeve=a.attach('3062b',to=arm.open[0],by=('tube',0),orient=spin((0,0,1),-90 if x<0 else 90),color='blue')
   a.attach('6141',to=sleeve.open[0],by=('tube',0),orient=spin((0,0,1),-90 if x<0 else 90),color='lime')
 a.attach('98138',to=cols[1].open[0],by=('tube',0),color='yellow')
 neck=a.attach('3937',to=cols[2].stud[0],by=('hole',0),orient=spin(UP,180),color='lime')
 ht=a.attach('3938',to=neck.hinge[0],by=('hinge',0),orient=spin(X,tilt)@spin(UP,180),color='lime')
 head=a.attach('3021',to=ht.open[1],by=('hole',0),orient=spin(X,tilt),color='lime')
 # broad green lower face and a small curved smile
 lower=[]
 for i in [0,2,4]:lower.append(a.attach('87087' if i==2 else '3005',to=head.stud[i],by=('hole',0),orient=spin(X,tilt),color='lime'))
 a.attach('98138p2n',to=lower[1].open[0],by=('tube',0),yaw=180,color='lime')
 for i in [1,3,5]:a.attach('3005',to=head.stud[i],by=('hole',0),orient=spin(X,tilt),color='lime')
 head=a.attach('3021',to=lower[0].stud[0],by=('hole',0),orient=spin(X,tilt),color='lime')
 # calculate head face by attaching side bricks
 face=[]
 for i in [0,2,4]:
  s=a.attach('87087',to=head.stud[i],by=('hole',0),orient=spin(X,tilt),color='lime');face.append(s)
  a.attach('98138p07',to=s.open[0],by=('tube',0),color='white')
 rear={}
 for i in [1,3,5]:rear[i]=a.attach('87087' if i!=3 else '3005',to=head.stud[i],by=('hole',0),orient=spin(X,tilt)@spin(UP,(-90 if i==1 else 90) if i!=3 else 0),color='lime')
 # ears: curved pointed horns in side ports, kept in the head's frame
 for i,side,ang in [(1,0,90),(5,0,-90)]:
  a.attach('53451',to=rear[i].clip[side],by=('bar',0),orient=spin(X,tilt)@spin(UP,ang),color='lime')
 # head crown
 cap=a.attach('3021',to=face[0].stud[0],by=('hole',0),orient=spin(X,tilt),color='lime')
 for i in [0,4]:a.attach('11477',to=cap.stud[i],by=('hole',1),orient=spin(X,tilt),color='lime')
 ant=a.attach('85861',to=cap.stud[3],by=('tube',0),orient=spin(X,tilt),color='lime')
 if not selected: rod=a.attach('22484',to=ant.clip[0],by=('bar',0),orient=spin(X,tilt)@spin(X,-90),slide=7,color='lime')
 a.attach('54200',to=cap.stud[2],by=('hole',0),orient=spin(X,tilt),color='lime')
 return a,base.hole[0],ant.open[0]

class StudGrid:
    """Seat rectangular cabinet elements by their actual underside connectors."""
    def __init__(self, model):
        self.model = model
        self.top = {}
    @staticmethod
    def key(p):
        return tuple(round(v, 6) for v in p)
    def register(self, item):
        for kind in ('stud', 'open'):
            for c in getattr(item, kind):
                if abs(c.axis[1]-1) < 1e-8:
                    self.top[self.key(c.at)] = c
        return item
    def put(self, stem, x, y, z, tint, rotation=ID):
        pose = move(x,y,z) @ rotation
        item = None
        for c in connectors(stem, 'hole'):
            target = self.top.get(self.key(pose(c.at)))
            if target is not None and compatible(target,c):
                item = self.model.attach(stem,to=target,by=('hole',c.index),orient=rotation,color=tint)
                break
        if item is None:
            item=self.model.add(stem,pose=pose,color=tint)
        assert max(abs(v-w) for v,w in zip(item.pose.t, pose.t))<1e-7
        return self.register(item)

# Width 22, depth 20. Every regular stud is on the odd-ten LDU lattice.
STRIPS = [(-180,4),(-100,4),(-20,4),(60,4),(140,4),(200,2)]

def slab(g, y, tint, front=-180, back=180):
    for z in range(front,back+1,40):
        for x,w in STRIPS:
            g.put('3020' if w==4 else '3022',x,y,z,tint)

def build():
    m=Assembly('THE CLAW - Galactic Prize Arcade')
    g=StudGrid(m)
    # Deep interlocking foundation; the rear and side courses tie the three depth bands.
    for x in range(-200,201,40):
        for z in [-120,40]:g.put('3034',x,0,z,'black',spin(UP,90))
        g.put('3020',x,0,160,'black',spin(UP,90))
    slab(g,-8,'black')

    front_ports={}
    # Cabinet plinth with a genuine eight-stud-wide, six-stud-deep prize recess.
    for level in range(7):
        y=-32-24*level
        for z in range(-180,181,40):
            # Break the two bricks at the hatch edges into smaller exact courses.
            intervals=[(-220,-180),(-180,-140),(-140,-100),(-100,-80),(-80,0),(0,80),(80,100),(100,140),(140,180),(180,220)] if z<=-100 and 1<=level<=4 else [(x-10*w,x+10*w) for x,w in STRIPS]
            for lo,hi in intervals:
                if z<=-100 and 1<=level<=4 and lo>=-80 and hi<=80:continue
                width=(hi-lo)//20
                x=(lo+hi)/2
                stem={1:'3004',2:'3003',4:'3001'}[width]
                # Width-one courses here have depth two, so turn a 1x2 brick.
                turn=spin(UP,90) if width==1 else ID
                tint='red'
                if level==0:tint='yellow'
                if abs(x)>=180:tint='yellow' if level in [1,5] else 'red'
                if z==-180:
                    front_stem={1:'87087',2:'11211',4:'30414'}[width]
                    front=g.put(front_stem,x,y,-190,tint)
                    g.put({1:'3005',2:'3004',4:'3010'}[width],x,y,-170,tint)
                    for c in front.open:
                        front_ports[(round(c.at[0]),y)]=c
                else:g.put(stem,x,y,z,tint,turn)
    # Black chute floor: no door or pane covers the aperture.
    for x in [-60,-20,20,60]:
        for z in [-180,-140,-100]:g.put('3068b',x,-40,z,'black')
    # Flush tiled facade, including yellow prize surround and a silver coin slot.
    for (x,y),port in front_ports.items():
        tint='red'
        if (abs(x)==90 and -128<=y<=-56) or (abs(x)<=90 and y in [-32,-152]):tint='yellow'
        if x in [-150,-130] and y in [-80,-104,-128]:tint='black'
        # The slot replaces the two top black tiles with a single grille.
        if x in [-150,-130] and y==-128:continue
        m.attach('3070b',to=port,by=('hole',0),color=tint)
    m.attach('2412b',to=front_ports[(-150,-128)],by=('hole',0),color='light bluish gray')
    # Top slab carries both chamber and projecting control deck.
    slab(g,-184,'yellow')
    for x,w in [(-160,6),(-40,6),(80,6),(180,4)]:
        g.put('3032' if w==6 else '3031',x,-192,-220,'red')
    slab(g,-192,'light bluish gray',front=-160,back=160)
    for x,w in STRIPS:g.put('3710' if w==4 else '3023',x,-192,190,'yellow')

    # Flat control deck, with preserved studs for the joystick and large button.
    for x in range(-210,211,20):
        for z in [-250,-230,-210]:
            if ((-110<=x<=-90) or (90<=x<=110)) and z in [-250,-230]:continue
            g.put('3070b',x,-200,z,'yellow' if z==-250 else 'black')
    joy=g.put('18674',-100,-200,-240,'dark bluish gray')
    stick=m.attach('30374',to=joy.clip[0],by=('bar',0),orient=spin(X,180),slide=37,color='black')
    m.attach('32474',to=stick.bar[0],by=('cross',0),orient=ID,slide=-42,color='red')
    button=g.put('18674',100,-200,-240,'dark bluish gray')
    plunger=m.attach('3062b',to=button.open[0],by=('tube',0),orient=ID,color='red')
    m.attach('43898',to=plunger.open[0],by=('tube',0),orient=ID,color='red')

    # Twenty-brick chamber: continuous transparent panels on the front and sides.
    for level in range(20):
        y=-216-24*level
        for x in [-200,200]:
            for z in [-180,180]:g.put('3003',x,y,z,'red' if level not in [0,19] else 'yellow')
        for x in [-120,0,120]:g.put('3009',x,y,190,'dark blue')
    for tier in range(4):
        y=-312-120*tier
        for x in [-120,0,120]:g.put('59349',x,y,-190,'trans clear')
        for x in [-210,210]:
            for z in [-80,80]:g.put('7567',x,y,z,'trans clear',spin(UP,90))

    # Four aliens watch the central prize; the rear pair sit nearer the center.
    audience=[(-100,-80,-35),(100,-80,-35),(-80,80,-28),(80,80,-28)]
    for x,z,tilt in audience:
        unit,foot,_=alien(tilt)
        m.attach(unit,to=g.top[(x-30,-192,z-10)],by=foot,orient=ID)
    # Smooth dark floor, with a bright perimeter and unobstructed alien mounting pads.
    for x in range(-170,171,20):
        for z in range(-150,151,20):
            if any(abs(x-fx)<40 and abs(z-fz)<20 for fx,fz,_ in audience):continue
            tint='dark bluish gray'
            if abs(x)==170 or abs(z)==150:tint='dark blue'
            g.put('3070b',x,-200,z,tint)

    # Studded ceiling and arcade marquee.
    for z in range(-160,161,40):
        for x,w in STRIPS:
            if z==0 and x in [-20,60]:
                for xx in [x-20,x+20]:g.put('4032a' if xx==0 else '3022',xx,-680,z,'yellow')
            else:g.put('3020' if w==4 else '3022',x,-680,z,'yellow')
    for z in [-190,190]:
        for x,w in STRIPS:g.put('3710' if w==4 else '3023',x,-680,z,'yellow')
    for level in range(5):
        y=-704-24*level
        for z in range(-160,181,40):
            for x,w in STRIPS:
                if level==0 and z==0 and x in [-20,60]:
                    for xx in [x-20,x+20]:
                        item=g.put('3941' if xx==0 else '3003',xx,y,z,'light bluish gray' if xx==0 else 'red')
                        if xx==0:anchor=item
                else:g.put('3001' if w==4 else '3003',x,y,z,'red')
        # Front/back one-stud edge courses.
        for x in range(-210,211,20):
            front=g.put('87087',x,y,-190,'dark blue')
            g.put('3005',x,y,190,'red')
            # Pixel marquee: yellow CLAW on a blue field, red/yellow corner border.
            font={'C':['111','100','100','100','111'],
                  'L':['100','100','100','100','111'],
                  'A':['010','101','111','101','101'],
                  'W':['10001','10001','10101','10101','01010']}
            row=4-level
            col=int((x+210)/20)
            if col in [0,21]: tint='yellow'
            elif 2<=col<=18:
                pixels='0'.join(font[letter][row] for letter in 'CLAW')
                tint='yellow' if pixels[col-2]=='1' else 'dark blue'
            else:tint='dark blue'
            m.attach('3070b',to=front.open[0],by=('hole',0),color=tint)
    slab(g,-808,'red')
    # Seam-covering roof tiles and a row of illuminated yellow bulbs.
    for x in range(-200,201,40):
        for z in range(-160,161,40):g.put('3068b',x,-816,z,'red')
    for x in range(-210,211,20):
        for z in [-190,190]:
            if z==-190 and x%40==10:
                lamp=g.put('6141',x,-816,z,'yellow')
                m.attach('98138',to=lamp.stud[0],by=('tube',0),color='trans yellow')
            else:g.put('3070b',x,-816,z,'yellow')

    # Overhead shaft and three hooked steel fingers.
    # A round brick under the ceiling fixes the axle and connects the entire claw.
    axle=m.attach('3706',to=anchor.cross[0],by=('axle',0),orient=spin((0,0,1),90),slide=-49,color='light bluish gray')
    housing=m.attach('3941',to=axle.axle[0],by=('cross',0),orient=spin(X,180),slide=-46,color='light bluish gray')
    hub=m.attach('30033',to=housing.stud[0],by=('hole',0),orient=spin(X,180),color='light bluish gray')
    for bar,orient in [(0,spin(UP,-90)),(7,spin(UP,90)),(4,spin(UP,180))]:
        m.attach('92220',to=hub.bar[bar],by=('clip',0),orient=orient,color='light bluish gray')
    # The transparent internal post fixes the prize between the curved fingers.
    chosen,foot,antenna=alien(0,selected=True)
    hanger=m.attach('78258',to=hub.cross[0],by=('bar',0),orient=ID,slide=6,color='trans clear')
    m.attach(chosen,to=hanger.post[1],by=antenna,orient=ID)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=20,el=12,width=1500,height=1600)

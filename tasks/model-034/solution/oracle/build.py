"""Truck Titan: a 340-piece basketball display set.

The torso leans 12 degrees on an authored hinge, and both arms use
ball joints. Native units are LDU, with -Y up and -Z toward the front.
"""
from brickagent import Assembly, ID, UP, move, spin, check, view, parts

X=(1,0,0); Z=(0,0,1)

def put(a, p, x=0,y=0,z=0,c='blue',r=ID):
    return a.add(p, pose=move(x,y,z) @ r, color=c)

def wheel(a, holder, side=1):
    # A short axle carries a wheel clear of the armour.
    ax=a.attach('32062',to=holder.socket[0],by=('axle',0),orient=ID,slide=side*14,color='black')
    rim=a.attach('55982',to=ax.axle[0],by=('cross',0),orient=spin(UP,side*90),slide=-side*21,color='light bluish gray')
    a.attach('30391',to=rim.fixed[0],by=('fixed',0),color='black')

def leg(name, side):
    a=Assembly(name)
    sole=put(a,'3032',c='black',r=spin(UP,90)) # four by six studs
    # Blue boots, tapered truck-nose toes, and a contrasting sole.
    for x in [-20,20]:
        put(a,'30363',x,-24,10,c='blue')
    put(a,'3001',0,-24,40,c='blue')
    deck=put(a,'3031',0,-32,20,c='blue')
    # Broad shins; modified front bricks expose attachment points for armour.
    fronts=[]
    for i in range(6):
        y=-56-24*i
        
        if i in [2,5]:
            for xx in [-30,30]:
                h=put(a,'3700',xx,y,20,c='dark bluish gray',r=spin(UP,90))
                if xx==side*30: wheel(a,h,side)
            put(a,'3003',0,y,20,c='blue')
        else:
            put(a,'3001',0,y,20,c='blue')
        f=put(a,'30414',0,y,-10,c='blue')
        fronts.append(f)
    for i in [1,3,5]:
        f=fronts[i]
        pad=a.attach('3710',to=f.open[0],by=('hole',0),orient=spin(X,90),color='blue')
        a.attach('87079',to=pad.stud[0],by=('hole',0),orient=spin(X,90),color='flat silver' if i==5 else 'blue')
    for j in [0,2]:
        a.attach('2412b',to=fronts[0].open[j],by=('hole',0),orient=spin(X,90),color='dark bluish gray')
    # Thighs are narrower and show their dark mechanical core.
    top=put(a,'3031',0,-184,20,c='dark bluish gray')
    for i in range(3):

        if i==2:
            t=put(a,'11211',0,-256,10,c='light bluish gray')
            put(a,'3004',0,-256,30,c='light bluish gray')
            a.attach('2412b',to=t.open[0],by=('hole',0),orient=spin(X,90),color='flat silver')
        else: put(a,'3003',0,-208-24*i,20,c='light bluish gray')
    cap=put(a,'3022',0,-264,20,c='dark bluish gray')
    return a,sole.hole[0],cap

def hand(name, spread=-20):
    a=Assembly(name)
    socket=put(a,'14418',c='dark bluish gray')
    put(a,'3031',-40,-8,10,c='dark bluish gray')
    put(a,'3001',-40,-32,10,c='dark bluish gray')
    palm=put(a,'3031',-40,-40,10,c='light bluish gray')
    put(a,'3068bp07',-20,-48,-10,c='light bluish gray')
    put(a,'3069b',-10,-48,30,c='flat silver',r=spin(UP,90))
    for k,z in enumerate([-20,0,20,40]):
        root=put(a,'4275b',-60,-48,z,c='dark bluish gray',r=spin(UP,180))
        put(a,'3069b',-60,-56,z,c='flat silver')
        finger=a.attach('4276b',to=root.hinge[0],by=('hinge',0),orient=spin(Z,spread+(k%2)*7),color='light bluish gray')
        a.attach('3069b',to=finger.open[0],by=('hole',0),orient=spin(Z,spread+(k%2)*7),color='flat silver')
    thumb=put(a,'4275b',-30,-48,30,c='dark bluish gray',r=spin(UP,90))
    put(a,'3069b',-30,-56,30,c='flat silver',r=spin(UP,90))
    tip=a.attach('4276b',to=thumb.hinge[0],by=('hinge',0),orient=spin(X,-35) @ spin(UP,-90),color='light bluish gray')
    a.attach('3069b',to=tip.open[0],by=('hole',0),orient=spin(X,-35) @ spin(UP,-90),color='flat silver')
    return a,socket.ball[0]

def arm(name, rotation, elbow_angle, palm_global):
    a=Assembly(name)
    shoulder=put(a,'14418',c='dark bluish gray')
    put(a,'2456',-40,-24,10,c='red')
    elbow=put(a,'22890',-120,0,0,c='dark bluish gray',r=spin(UP,180))
    put(a,'3003',-120,-24,10,c='dark bluish gray')
    put(a,'3034',-60,-32,10,c='red')
    for x in [-40,0]:
        put(a,'3039',x,-56,20,c='red')
    put(a,'3068b',-120,-40,10,c='dark bluish gray')
    f=Assembly(name+'_blue_forearm')
    socket=put(f,'14418',c='dark bluish gray')
    put(f,'2456',-40,-24,10,c='blue')
    wrist=put(f,'22890',-80,-32,0,c='dark bluish gray',r=spin(UP,180))
    put(f,'3023',-80,-32,20,c='blue')
    for x in [-40,0]:
        put(f,'3022',x,-32,10,c='blue')
    put(f,'3795',-40,-40,10,c='blue')
    put(f,'30363',-30,-64,10,c='blue',r=spin(UP,-90))
    put(f,'3068b',0,-48,10,c='blue')
    palm,pin=hand(name+'_mechanical_hand')
    forearm_rot=spin(UP,elbow_angle) @ (spin(X,90) if elbow_angle>0 else ID)
    hand_rot=(rotation @ forearm_rot).inv @ palm_global
    f.attach(palm,to=wrist.ball[0],by=pin,orient=hand_rot)
    a.attach(f,to=elbow.ball[0],by=socket.ball[0],orient=forearm_rot)
    return a,shoulder.ball[0]

def torso():
    a=Assembly('red_truck_cab_and_helmet')
    waist=put(a,'3938',0,0,-10,c='dark bluish gray')
    # Rising from a narrow mechanical abdomen into the broad cab.
    bottom=a.attach('3001',to=waist.open[0],by=('hole',2),orient=ID,color='dark bluish gray')
    vent=put(a,'30414',0,-48,-10,c='light bluish gray')
    put(a,'3010',0,-48,10,c='light bluish gray')
    for j in [0,2]:
        a.attach('2412b',to=vent.open[j],by=('hole',0),orient=spin(X,90),color='dark bluish gray')
    shelf=put(a,'3035',0,-56,0,c='red')
    # Lower cab: silver grille in a red frame, framed headlights.
    for x in [-40,40]:
        f=put(a,'30414',x,-80,-30,c='red')
        for j in [0,2]:
            a.attach('2412b',to=f.open[j],by=('hole',0),orient=spin(X,90),color='flat silver')
        put(a,'3001',x,-80,0,c='red')
        put(a,'3004',x,-80,30,c='red')
    bumper=put(a,'3035',0,-88,0,c='red')
    for side in [-1,1]:
        clip=put(a,'4085c',side*70,-168,30,c='dark bluish gray',r=spin(UP,180))
        rod=a.attach('30374',to=clip.clip[0],by=('bar',0),orient=ID,slide=40,color='flat silver')
        for y in [-244,-220,-196]:
            put(a,'3062b',side*70,y,50,c='flat silver')
        put(a,'59900',side*70,-268,50,c='flat silver')
    # Pair of unmistakable truck windshields, with red roof and center divider.
    for x in [-40,40]:
        w=put(a,'3823',x,-136,-10,c='trans light blue')
        put(a,'3001',x,-112,20,c='red')
        put(a,'3001',x,-136,20,c='red')
        put(a,'3023',x-20,-144,-10,c='red')
        put(a,'3023',x+20,-144,-10,c='red')
    roof=put(a,'3035',0,-152,0,c='red')
    # Four roof clearance lights.
    for x in [-70,-50,50,70]:
        put(a,'6141',x,-160,-30,c='trans orange')
    neck=put(a,'3003',0,-176,0,c='dark bluish gray')
    # A blue helmet widens at the brow; the pointed fins face the viewer.
    put(a,'3031',0,-184,0,c='blue')
    front=[]
    for y in [-208,-232]:
        f=put(a,'30414',0,y,-30,c='blue'); front.append(f)
        put(a,'3001',0,y,0,c='blue')
        put(a,'3010',0,y,30,c='blue')
    put(a,'3032',0,-240,0,c='blue')
    brows=[]
    for x in [-40,0,40]:
        brows.append(put(a,'11211',x,-264,-30,c='blue'))
    put(a,'2456',0,-264,0,c='blue')
    put(a,'3009',0,-264,30,c='blue')
    # Silver faceplate, centered between blue cheek guards.
    pad=a.attach('3023',to=front[0].open[1],by=('hole',0),orient=spin(X,90),color='blue')
    a.attach('22385',to=pad.stud[0],by=('hole',0),orient=spin(X,90),color='flat silver')
    a.attach('2431',to=front[1].open[0],by=('hole',0),orient=spin(X,90),color='blue')
    for j in [0,3]:
        cheek=a.attach('3024',to=front[0].open[j],by=('hole',0),orient=spin(X,90),color='blue')
        a.attach('3069b',to=cheek.stud[0],by=('hole',1),orient=spin(X,90) @ spin(UP,90),color='blue')
    visor=a.attach('3710',to=brows[0].open[1],by=('hole',0),orient=spin(X,90),color='black')
    for j in [1,2]:
        a.attach('3070b',to=visor.stud[j],by=('hole',0),orient=spin(X,90),color='trans light blue')
    for side in [-1,1]:
        target=brows[0].open[0] if side<0 else brows[2].open[1]
        fin=a.attach('43722' if side<0 else '43723',to=target,by=('hole',0 if side<0 else 3),orient=spin(X,90) @ spin(UP,180),color='blue')
        # The matching wedge provides a clean fin surface.
        a.attach('43722' if side<0 else '43723',to=fin.stud[0],by=('hole',1 if side<0 else 0),orient=spin(X,90) @ spin(UP,180),color='blue')
    put(a,'3032',0,-272,0,c='blue')
    for x in [-40,0,40]:
        put(a,'15068',x,-272,0,c='blue')
    for side in [-1,1]:
        joint=put(a,'22890',side*60,-160,30,c='dark bluish gray',r=ID if side>0 else spin(UP,180))
        if side>0:
            rot=spin(X,-15) @ spin(Z,-102) @ spin(X,180)
            elbow_angle=-22
            palm=spin(UP,90)
        else:
            rot=spin(X,-10) @ spin(Z,-65)
            elbow_angle=70
            palm=rot @ spin(UP,elbow_angle)
        limb,pin=arm('dribbling_arm' if side>0 else 'guard_arm',rot,elbow_angle,palm)
        a.attach(limb,to=joint.ball[0],by=pin,orient=rot)
    return a,waist.hinge[0]

def basketball():
    # The real printed dish supplies the basketball seams. An axle ties
    # it to the round core and the curved rear hemisphere.
    a=Assembly('orange_basketball')
    face=put(a,'3960p0i',0,24,0,c=191)
    a.attach('4519',to=face.cross[0],by=('axle',0),orient=spin(Z,90),slide=-26,color='black')
    put(a,'6222',0,64,0,c=191,r=spin(X,180))
    put(a,'4032a',0,88,0,c=191,r=spin(X,180))
    for angle in [0,90,180,270]:
        rotation=spin(X,180) @ spin(UP,angle)
        pose=move(0,104,0) @ rotation @ move(-10,0,-10)
        a.add('5906',pose=pose,color=191)
    return a

def build():
    """Return the complete display scene without rendering or exporting."""
    scene=Assembly('TRUCK TITAN - first bounce')
    # A compact court: two staggered plate layers tie the plinth together.
    for x in [-160,0,160]:
        for z in [-80,80]:
            put(scene,'41539',x,0,z,c='black')
    for x in [-120,120]:
        for z in [-120,-40,40,120]:
            put(scene,'3029',x,-8,z,c='dark tan')
    # Smooth wood panels and a white court boundary.
    for x in [-200,-120,-40,40,120,200]:
        put(scene,'2431',x,-16,-150,c='white')
        put(scene,'2431',x,-16,-130,c='dark tan')
        for z in [-100,-60,140]:
            
            if x==200 and z==-100:
                # Four surrounding studs cradle the ball and prevent rolling.
                put(scene,'4032a',180,-16,-100,c='dark tan')
                put(scene,'3068b',220,-16,-100,c='dark tan')
            else: put(scene,'87079',x,-16,z,c='dark tan' if (x//80)%2 else 'tan')
    for x in [-220,-180,-140,140,180,220]:
        for z in [0,80]:
            put(scene,'87079',x,-16,z,c='dark tan',r=spin(UP,90))
    # Finish the strips around the boots and the floor between them.
    for x in [-80,0,80]:
        for z in [-30,110]:
            put(scene,'2431',x,-16,z,c='dark tan')
    for z in [0,40,80]:
        put(scene,'87079',0,-16,z,c='dark tan')
    # Feet have a wide athletic stance.
    for side in [-1,1]:
        a,foot,cap=leg('left_drive_leg' if side<0 else 'right_drive_leg',side)
        scene.add(a,pose=move(side*80,-16,40))
    # Hips bridge both thighs and show a red belt over a gray chassis.
    put(scene,'3034',0,-288,60,c='dark bluish gray')
    belt=[]
    for x in [-40,40]:
        f=put(scene,'30414',x,-312,50,c='red')
        put(scene,'3010',x,-312,70,c='red')
        panel=scene.attach('3710',to=f.open[0],by=('hole',0),orient=spin(X,90),color='red')
        belt.append(panel)
        for j in ([0,1,2] if x<0 else [1,2,3]):
            scene.attach('3070b',to=panel.stud[j],by=('hole',0),orient=spin(X,90),color='red')
    buckle=scene.attach('3022',to=belt[0].stud[3],by=('hole',0),orient=spin(X,90),color='blue')
    scene.attach('2412b',to=buckle.stud[0],by=('hole',0),orient=spin(X,90),color='flat silver')
    put(scene,'3034',0,-320,60,c='red')
    hinge=put(scene,'3937',0,-344,50,c='dark bluish gray')
    cab,waist=torso()
    scene.attach(cab,to=hinge.hinge[0],by=waist,orient=spin(X,12))
    ball=basketball()
    scene.add(ball,pose=move(180,-59,-152) @ spin(X,90))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    assert len(parts(model)) <= 400
    model.write('model.mpd')
    view(model,'preview.png',az=25,el=15)

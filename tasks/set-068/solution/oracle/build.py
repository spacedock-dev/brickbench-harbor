"""The Parlour That Grew Wild — a LEGO cutaway adventure diorama."""
from pathlib import Path
from brickagent import Assembly, ID, UP, at, move, spin, check, view


def person(label, boy=False):
    a=Assembly(label)
    hips=a.add('3815b',color='dark blue' if boy else 'dark tan')
    legs=[]
    for stem,i,angle in [('3816c',0,0),('3817c',1,0)]:
        legs.append(a.attach(stem,to=hips.hinge[i],by=('hinge',0),yaw=angle,color='dark blue' if boy else 'dark tan'))
    torso=a.attach('973p9c' if boy else '973p7g',to=hips.fixed[1],by=('fixed',0),color='red' if boy else 'tan')
    hands=[]
    for stem,i,ang in [('3818',0,210 if boy else 245),('3819',1,205 if boy else 230)]:
        arm=a.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=ang,color='red' if boy else 'tan')
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    head=a.attach('3626cp8w' if boy else '3626cpm7',to=torso.pin[0],by=('socket',0),yaw=0,color='yellow')
    a.attach('3901' if boy else '43751',to=head.open[0],color='reddish brown' if boy else 'dark brown')
    if not boy:
        a.attach('2530',to=hands[0].clip[0],by=('bar',0),flip=False,yaw=0,color='flat silver')
    return a,legs


def build():
    m=Assembly('The Parlour That Grew Wild')
    # A 32 x 24 stud plinth, locked across its base seams by the floor plates.
    for x in (-8,8):
        m.add('91405',pose=at(x=x,z=-4),color='black')
        m.add('92438',pose=at(x=x,z=8),color='black')
    deck={}
    for x in range(-14,16,4):
        for z in range(-10,12,4):
            p=m.add('3031',pose=at(x=x,y=-1,z=z),color='reddish brown')
            for s in p.stud: deck[tuple(round(v,3) for v in (s.at[0],s.at[2]))]=s
    def ds(x,z): return deck[(x*20,z*20)]
    def put(stem,x,y,z,c,rot=ID): return m.add(stem,pose=move(x*20,y,z*20)@rot,color=c)
    def floorplate(stem,x,z,c,by=('hole',0),rot=ID):
        return m.attach(stem,to=ds(x,z),by=by,orient=rot,color=c)
    # Planks run horizontally. Exposed studs under furniture and the dragging path.
    def reserve(x,z):
        return (z>=10.5 or x<=-14.5 or
                (x in (-11.5,-3.5) and z in (4.5,8.5)) or
                (x in (-4.5,0.5) and z in (-0.5,2.5)) or
                (8.5<=x<=11.5 and -7.5<=z<=-4.5) or
                ((x==2.5 and z==-6.5) or (3.5<=x<=5.5 and z==-5.5)) or
                (x==-12.5 and z==0.5) or
                (-13.5<=x<=-12.5 and 5.5<=z<=6.5) or
                (8.5<=x<=9.5 and 8.5<=z<=9.5) or
                (-0.5<=x<=0.5 and 8.5<=z<=9.5) or
                (x,z) in ((-6.5,-1.5),(-7.5,-0.5),(-8.5,0.5),(-9.5,1.5),(-10.5,2.5)))
    for zi in range(24):
        z=-11.5+zi
        for xi in range(0,32,4):
            xs=[-15.5+xi+j for j in range(4)]
            rugrow=-2.5<=z<=4.5
            if not any(reserve(x,z) or (rugrow and -6.5<=x<=2.5) for x in xs):
                floorplate('2431p03',xs[0],z,('nougat' if (zi*11+xi)%7==0 else 'tan' if (zi*3+xi)%13==0 else 'dark tan'))
            else:
                for x in xs:
                    if not reserve(x,z):
                        rug=rugrow and -6.5<=x<=2.5
                        c=('tan' if x in (-6.5,2.5) or z in (-2.5,4.5) else 'dark blue') if rug else 'dark tan'
                        if rug and (x,z) in ((-5.5,-1.5),(1.5,-1.5),(-5.5,3.5),(1.5,3.5)):c='dark red'
                        floorplate('3070b',x,z,c)
    # Layered skirting, warm plaster, broken brickwork. Large breach at right.
    for h in range(10):
        y=-8-24*(h+1)
        for ix in range(32):
            x=-15.5+ix
            breach=3.5<=x<=9.5 and 2<=h<=6
            window=-11.5<=x<=-5.5 and 3<=h<=7
            if breach or window: continue
            c='dark brown' if h==0 else ('sand green' if h<=2 else 'tan')
            if (ix*7+h*3)%17==0 and h>2: c='dark tan'
            stem='87087' if (x,h) in ((2.5,3),(10.5,4),(2.5,6),(10.5,6),(-3.5,7)) else '3005'
            wallpart=put(stem,x,y,11.5,c)
            if (x,h)==(-3.5,7):
                mount=m.attach('4032a',to=wallpart.open[0],by=('tube',0),color='dark brown')
                m.attach('4150p03',to=mount.stud[0],by=('hole',0),color='white')
    # Back wall window with a white mullioned frame and blue translucent glazing.
    for ix in range(7):
        x=-11.5+ix
        for h in range(3,8):
            edge=ix in (0,3,6) or h in (3,7)
            put('3005',x,-8-24*(h+1),11.5,'white' if edge else 'trans light blue')
    # Short side return; its height steps down towards the front opening.
    for zi in range(1,23):
        z=-11.5+zi
        height=10 if z>=3.5 else (6 if z>=-1.5 else 3)
        for h in range(height):
            if 4.5<=z<=7.5 and 2<=h<=5:continue
            put('3005',-15.5,-8-24*(h+1),z,'dark brown' if h==0 else ('sand green' if h<3 else 'tan'))
    # A root pushes across the sill of the second broken wall.
    put('3023',-15,-64,6.5,'dark green')
    put('6141',-14.5,-72,6.5,'green')
    # Crown moulding and a two-stud-deep torn ceiling. Deliberate roof hole.
    for x in (-12,-8,-4,0,4,8,12):
        put('3710',x,-256,11.5,'white')
    for x in (-14,-10,-6,-2,2):
        put('3020',x,-264,11,'white')
    for x in (6,12):put('3031',x,-264,10,'white')
    put('3023',9,-264,11.5,'white')
    for z in (4,8):put('3710',-15.5,-256,z,'white',spin(UP,90))
    # Sofa: feet, frame, three rounded red cushions, back and rolled arms.
    for x in (-11.5,-3.5):
        for z in (4.5,8.5):floorplate('3062b',x,z,'dark brown',('tube',0))
    sofa=put('3033',-7,-40,6,'dark red')
    for x in (-11.5,-3.5):put('3710',x,-48,6,'dark red',spin(UP,90))
    for x in (-10.5,-7.5,-4.5):put('3623',x,-48,8.5,'dark red')
    for xi in range(7):
        for z in (5.5,6.5):put('3024',-10.5+xi,-48,z,'dark red')
    for x in (-10,-8,-6):
        put('30165',x,-72,5,'red')
    for x in (-11.5,-10.5,-9.5,-8.5,-7.5,-6.5,-5.5,-4.5,-3.5):
        put('3005',x,-72,8.5,'dark red')
        put('50950',x,-96,9.5,'dark red')
    for x in (-11.5,-3.5):
        for z in (4.5,5.5,6.5,7.5):
            put('3005',x,-72,z,'dark red')
            roll=put('3062b',x,-96,z,'green' if z==4.5 else 'red')
            if z==4.5:
                curl=m.attach('1997',to=roll.open[0],by=('post',0),yaw=180,color='green')
    # A brass reading lamp beside the sofa, with a wide cream shade.
    foot=floorplate('4032a',-0.5,8.5,'black')
    pole=m.attach('3062b',to=foot.stud[0],by=('tube',0),orient=ID,color='pearl gold')
    for _ in range(4):pole=m.attach('3062b',to=pole.open[0],by=('tube',0),orient=ID,color='pearl gold')
    shadebase=m.attach('3031',to=pole.open[0],by=('tube',4),orient=ID,color='tan')
    shade=m.attach('272',to=shadebase.stud[1],by=('hole',0),orient=ID,color='tan')
    m.attach('98138',to=shade.stud[0],by=('tube',0),color='pearl gold')
    # Coffee table, solid studded tabletop and framed wooden board game.
    for x in (-4.5,0.5):
        for z in (-0.5,2.5):
            p=floorplate('3062b',x,z,'dark brown',('tube',0))
            if (x,z)==(-4.5,-0.5):
                collar=m.attach('87087',to=p.open[0],by=('hole',0),orient=spin(UP,270),color='green')
                foliage=m.attach('2423',to=collar.open[0],by=('tube',1),yaw=180,color='green')
                m.attach('24866',to=foliage.open[2],by=('tube',0),color='purple')
            else:m.attach('3062b',to=p.open[0],by=('tube',0),orient=ID,color='dark brown')
    table=put('3032',-2,-64,1,'reddish brown')
    # Four-stud square inset game with wooden border, colored tracks and playing pieces.
    board=put('3031',-2,-72,1,'dark brown')
    for xx in range(4):
        for zz in range(4):
            x=-3.5+xx;z=-0.5+zz
            if zz in (0,3):
                if xx==0:put('2431p03',-2,-80,z,'tan')
            elif xx in (0,3):
                put('3070b',x,-80,z,'tan')
            else:
                put('85861',x,-80,z,'dark tan' if (xx+zz)%2 else 'sand green')
    for x,z,c in ((-2.5,0.5,'black'),(-1.5,1.5,'white')):
        put('4589',x,-104,z,c)
    # A teacup at the still-intact edge of the table.
    put('3070b',0.5, -72,0.5,'reddish brown')
    # A huge yellow bud: four quarter domes make a continuously rounded 8-stud bulb.
    pod=Assembly('Golden seed pod')
    for ang in (0,90,180,270):
        r=spin(UP,ang)
        p=pod.add('49612',pose=move(200,-80,-120)@r@move(10,0,-10),color='yellow')
        # Raised three-leaf green calyx at the center of each segment.
        leaf=pod.attach('32607',to=p.stud[0],by=('tube',0),orient=r,color='dark green')
    m.add(pod)
    # Pad under the pod, with studs providing positive attachment to all four shells.
    put('3031',10,-16,-6,'yellow')
    # Thick roots curling up the sofa arm. Cylindrical sections shift on staggered plates.
    root=floorplate('4032a',-13.5,5.5,'dark green')
    for i in range(10):
        stem='3941' if i in (0,3,5,8) else '4032a'
        shift=0
        root=m.attach(stem,to=root.stud[2 if shift else 0],by=('hole',0),orient=ID,color='green' if i%3 else 'dark green')
        if i==9:
            leaf=m.attach('2423',to=root.stud[2],by=('tube',1),yaw=180,color='green')
            flower=m.attach('24866',to=leaf.open[2],by=('tube',0),color='purple')
    # The wall-burst vine anchors to a concealed SNOT brick in the aperture.
    anchor=put('87087',6.5,-152,11.5,'dark green')
    # support from the lower lip of the breach (four bricks high)
    for h in range(2,4):put('3005',6.5,-32-24*h,11.5,'dark green')
    put('3005',6.5,-128,11.5,'dark green')
    vine=m.attach('3941',to=anchor.open[0],by=('tube',0),color='green')
    for _ in range(2):vine=m.attach('3941',to=vine.stud[0],by=('hole',0),color='green')
    wallframe=spin((1,0,0),90)
    axle=m.attach('32062',to=vine.cross[0],by=('axle',0),align=((-1,0,0),vine.cross[0].axis),slide=12,seat='center',color='black')
    bend=m.attach('65473',to=axle.axle[0],by=('cross',1),orient=wallframe@spin(UP,180),slide=12,seat='center',color='green')
    axle=m.attach('32062',to=bend.cross[0],by=('axle',0),align=((-1,0,0),bend.cross[0].axis),slide=10,seat='center',color='black')
    bend=m.attach('65473',to=axle.axle[0],by=('cross',1),orient=wallframe@spin((0,0,1),-45)@spin(UP,180),slide=10,seat='center',color='green')
    axle=m.attach('32062',to=bend.cross[0],by=('axle',0),align=((-1,0,0),bend.cross[0].axis),slide=12,seat='center',color='black')
    tip=m.attach('3941',to=axle.axle[0],by=('cross',0),orient=wallframe@spin((0,0,1),-90),slide=12,seat='center',color='green')
    holder=m.attach('87087',to=tip.stud[1],by=('hole',0),orient=wallframe@spin((0,0,1),-90)@spin(UP,180),color='green')
    shoot=m.attach('2417',to=holder.open[0],by=('tube',3),color='green')
    for i in (0,4,12):m.attach('24866',to=shoot.open[i],by=('tube',0),color='purple')
    # Ceiling vine, climbing through the cutaway's open section.
    trunk=floorplate('3941',8.5,8.5,'dark green')
    for i in range(9):
        if i in (2,5,8):
            front=m.attach('11211',to=trunk.stud[0],by=('hole',0),orient=ID,color='green')
            back=m.attach('3004',to=trunk.stud[1],by=('hole',0),orient=ID,color='green')
            for j in ((1,) if i==5 else (0,1)):
                branch=m.attach('32607',to=front.open[j],by=('tube',0),yaw=180 if j==0 else 0,color='dark green')
                m.attach('24866',to=branch.open[0],by=('tube',0),color='purple' if j else 'lavender')
            # Return a round section seated across both collar bricks.
            trunk=m.attach('4032a',to=front.stud[0],by=('hole',0),orient=ID,color='green')
        else:
            trunk=m.attach('3941' if i%3 else '4032a',to=trunk.stud[0],by=('hole',0),orient=ID,color='green')
    trunk=m.attach('3941',to=trunk.stud[0],by=('hole',0),orient=ID,color='green')
    # Two real curved 45-degree tube pieces form a flowing quarter turn.
    # Axles seat in the labelled cross holes and remain concealed inside the vine.
    bendframe=spin(UP,90)
    axle=m.attach('32062',to=trunk.cross[0],by=('axle',0),align=((-1,0,0),UP),slide=12,seat='center',color='black')
    bend=m.attach('65473',to=axle.axle[0],by=('cross',1),orient=bendframe@spin(UP,180),slide=12,seat='center',color='green')
    axle=m.attach('32062',to=bend.cross[0],by=('axle',0),align=((-1,0,0),bend.cross[0].axis),slide=10,seat='center',color='black')
    bend=m.attach('65473',to=axle.axle[0],by=('cross',1),orient=bendframe@spin((0,0,1),-45)@spin(UP,180),slide=10,seat='center',color='green')
    axle=m.attach('32062',to=bend.cross[0],by=('axle',0),align=((-1,0,0),bend.cross[0].axis),slide=12,seat='center',color='black')
    tip=m.attach('3941',to=axle.axle[0],by=('cross',0),orient=bendframe@spin((0,0,1),-90),slide=12,seat='center',color='green')
    holder=m.attach('87087',to=tip.stud[0],by=('hole',0),orient=bendframe@spin((0,0,1),-90),color='green')
    canopy=m.attach('2417',to=holder.open[0],by=('tube',3),color='dark green')
    for i in (0,4,6,12):m.attach('24866',to=canopy.open[i],by=('tube',0),color='purple')
    # Low snake-like tendril sweeps around the coffee table's left legs.
    for x,z in ((-6.5,-1.5),(-7.5,-0.5),(-8.5,0.5),(-9.5,1.5),(-10.5,2.5)):
        p=floorplate('3062b',x,z,'green',('tube',0))
        if x==-8.5:m.attach('1997',to=p.open[0],by=('post',0),yaw=180,color='green')
        if x in (-6.5,-10.5):
            leaf=m.attach('32607',to=p.open[0],by=('tube',0),yaw=0,color='dark green')
            m.attach('24866',to=leaf.open[0],by=('tube',0),color='purple')
    # Hero, firmly studded by both feet, looking toward the central vine.
    hero,legs=person('The defender')
    support=floorplate('6141',-12.5,0.5,'dark tan',('tube',0))
    m.attach(hero,to=support.stud[0],by=legs[0].hole[2],orient=spin(UP,65))
    # Boy lies on his back; the rear leg stud anchors the sliding pose to the floor.
    boy,legs=person('The dragged boy',True)
    pad=floorplate('85861',2.5,-6.5,'dark tan',('tube',0))
    pad=m.attach('85861',to=pad.open[0],by=('tube',0),orient=ID,color='dark tan')
    boyplaced=m.attach(boy,to=pad.open[0],by=legs[0].hole[1],orient=spin(UP,90)@spin((1,0,0),-90))
    # A green cuff connects to the other ankle, with the tendril running into the pod.
    cuff=m.attach('85861',to=boyplaced.connector(legs[1].hole[1]),by=('open',0),color='green')
    # Tight low root connected to the dragging support and reaching the yellow bulb.
    for x in (3.5,4.5,5.5):
        p=floorplate('3062b',x,-5.5,'green',('tube',0))
        if x==4.5:m.attach('32607',to=p.open[0],by=('tube',0),yaw=0,color='green')
    return m

if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out/'model.mpd')
    view(model,out/'preview.png',az=30,el=32,width=1600,height=1100)

from pathlib import Path
from brickagent import *

# Native axes: X along the street, +Z towards the viewer, -Y up.
class Builder:
    def __init__(self, name):
        self.a = Assembly(name)
        self.grid = {}
    def remember(self, o):
        for kind in ('stud','open'):
            for c in getattr(o,kind):
                self.grid[tuple(round(v,4) for v in c.at)] = c
        return o
    def put(self, stem, x, y, z, col, rot=0, ori=None):
        orientation = ori if ori is not None else spin(UP,rot)
        pose = move(x,y,z) @ orientation
        # Resolve a genuine underside connector onto a known supporting stud.
        probe = Assembly('probe').add(stem,pose=pose)
        for kind in ('hole','tube'):
            for ci,c in enumerate(getattr(probe,kind)):
                k=tuple(round(v,4) for v in c.at)
                if k in self.grid and compatible(self.grid[k],c):
                    o=self.a.attach(stem,to=self.grid[k],by=(kind,ci),orient=orientation,color=col)
                    return self.remember(o)
        return self.remember(self.a.add(stem,pose=pose,color=col))
    def attach(self,stem,**kw):
        return self.remember(self.a.attach(stem,**kw))

def bear():
    a=Assembly('Pink bear enjoying a slice')
    h=a.add('3815b',color='bright pink')
    legs=[a.attach(p,to=h.hinge[i],by=('hinge',0),color='bright pink') for i,p in enumerate(['3816c','3817c'])]
    t=a.attach('973',to=h.fixed[1],by=('fixed',0),color='bright pink')
    hands=[]
    for p,i,angle in [('3818',0,270),('3819',1,170)]:
        arm=a.attach(p,to=t.hinge[i],by=('hinge',0),yaw=angle,color='bright pink')
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='bright pink'))
    head=a.attach('3626bp4h',to=t.pin[0],by=('socket',0),color='yellow')
    a.attach('26045',to=head.open[0],by=('tube',0),color='bright pink')
    tray=a.attach('25893a',to=hands[0].clip[0],by=('bar',0),yaw=100,slide=3,color='tan')
    a.attach('25269p02',to=tray.open[0],by=('hole',0),color='tan')
    return a,legs[0].hole[2]

def chef():
    a=Assembly('Pizza chef')
    h=a.add('3815b',color='black')
    legs=[a.attach(p,to=h.hinge[i],by=('hinge',0),color='black') for i,p in enumerate(('3816c','3817c'))]
    t=a.attach('973p2a',to=h.fixed[1],by=('fixed',0),color='white')
    for p,i,ang in [('3818',0,240),('3819',1,180)]:
        arm=a.attach(p,to=t.hinge[i],by=('hinge',0),yaw=ang,color='white')
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=a.attach('3626bpa3',to=t.pin[0],by=('socket',0),color='yellow')
    a.attach('3898',to=head.open[0],by=('tube',0),color='white')
    return a,legs[0].hole[2]

def bus():
    b=Builder('Blue celebration bus')
    # Wheel assemblies; tyres finish exactly on the street plane at Y=-8.
    for x in (-150,190):
        axle=b.put('2926',x,-38,0,'black',rot=90)
        for i in (0,1):
            rim=b.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='light bluish gray')
            b.attach('6015',to=rim.fixed[0],by=('fixed',0),color='black')
        b.put('3710',x,-46,0,'black',rot=90)
        b.put('3010',x,-70,0,'black',rot=90)
    # Six-stud-wide floor, twenty-two studs long.
    for x,p in [(-140,'3036'),(20,'3036'),(160,'3958')]:
        b.put(p,x,-78,0,'blue')
    for x in (-160,-100,-40,20):
        for z in (-20,20):
            b.put('4079',x,-86,z,'dark blue',rot=90)
    # Lower sides leave the four-stud entrance open, near the front.
    for z in (-50,50):
        for x in range(-210,211,20):
            if z==50 and 110<=x<=170: continue
            for y in (-102,-126): b.put('3005',x,y,z,'blue')
            b.put('3024',x,-134,z,'white')
    # Passenger glazing. Rear bank and forward driver's cab.
    for z in (-50,50):
        for x in (-160,-60,40,140):
            if z==-50 or x!=140:
                w=b.put('4033',x,-206,z,'blue',rot=180 if z==50 else 0)
                b.attach('4034',to=w.hinge[0],by=('hinge',0),color='trans light blue')
        for x in (-210,-110,-10,90,190,210):
            for y in (-158,-182,-206): b.put('3005',x,y,z,'blue')
    # Front and rear wall: blue lower panels, broad clear windscreens.
    for x in (-210,210):
        for z in (-30,-10,10,30):
            for y in (-102,-126): b.put('87087' if y==-126 and z in (-30,30) else '3005',x,y,z,'blue',rot=90 if x>0 else 270)
            b.put('3024',x,-134,z,'white')
        w=b.put('4033',x,-206,0,'blue',rot=90)
        b.attach('4034',to=w.hinge[0],by=('hinge',0),color='trans light blue')
    # Open entry frame continues from floor to roof, steps project towards viewer.
    for x in (110,170):
        for y in (-102,-126,-150,-174,-198):
            # thin black jambs inside the actual doorway
            b.put('3005',x,y,30,'black')
        b.put('3024',x,-206,30,'blue')
    # Door threshold and two grounded boarding steps.
    for x in (130,150):
        b.put('3005',x,-32,130,'dark bluish gray')
        for y in (-32,-56): b.put('3005',x,y,90,'dark bluish gray')
    b.put('3022',140,-40,120,'light bluish gray')
    b.put('3022',140,-64,100,'light bluish gray')
    b.put('3022',140,-86,60,'dark bluish gray')
    # Cream roof, blue perimeter trim, vents, balloons.
    for x,p in [(-140,'3036'),(20,'3036'),(160,'3958')]:
        b.put(p,x,-214,0,'white',rot=0)
    for x in range(-210,211,20):
        for z in (-50,50): b.put('3070b',x,-222,z,'blue')
    for x in (-140,-20,180):
        for z in (-20,20): b.put('3068b',x,-222,z,'white')
    for x in (-100,80): b.put('2412b',x,-222,-10,'light bluish gray')
    for x,z,height,col in [(-170,-30,80,'blue'),(-110,30,110,'white'),(-50,-30,90,'white'),(30,10,120,'blue'),(130,-10,100,'white')]:
        root=b.put('3062b',x,-238,z,'blue')
        string=b.attach('63965a',to=root.clip[0],by=('bar',1),orient=ID,slide=0,color='white')
        neck=b.attach('85861',to=string.bar[0],by=('clip',0),orient=ID,slide=47.5,color='blue' if col=='blue' else 'white')
        b.attach('20953',to=neck.open[0],by=('tube',0),color=col)
    # Headlamps, grille and tail lights, all mounted on side studs.
    for x,rot in [(210,270),(-210,90)]:
        for z in (-30,30):
            s=b.grid[(x+(10 if x>0 else -10),-116,z)]
            b.attach('98138',to=s,by=('tube',0),color='trans yellow' if x>0 else 'trans red')
    # A bear stands on the broad middle step, looking out onto the street.
    fig,foot=bear()
    b.a.attach(fig,to=b.grid[(150.0,-64.0,110.0)],by=foot,orient=spin(UP,180))
    return b.a

def restaurant(b):
    # Twenty by ten studs; an accessible furnished interior under the roof.
    for x in range(-350,31,20):
        for z in range(-250,-49,20):
            structural = x in (-350,30) or z in (-250,-70) or (-310<=x<=-170 and z in (-210,-190))
            b.put('3024' if structural else '3070b',x,-16,z,'white' if ((x+z)//20)%2 else 'black')
    # Studded paving under the perimeter anchors the walls and counter.
    for course in range(9):
        y=-40-24*course
        for x in range(-350,31,40):
            b.put('3004',x+10,y,-250,'tan')
        for z in range(-230,-70,40):
            for x in (-350,30): b.put('3004',x,y,z+10,'tan',rot=90)
    # Front: pilasters, low window sills and a four-stud green entrance.
    for x in (-350,-250,-150,-50):
        for k in range(8): b.put('3005',x,-40-24*k,-70,'tan')
    for x in (-300,-200,0):
        b.put('3010',x,-40,-70,'dark red')
        b.put('3010',x,-64,-70,'tan')
        for y in (-136,-208):
            w=b.put('4033',x,y,-70,'white',rot=180)
            b.attach('4034',to=w.hinge[0],by=('hinge',0),color='trans clear')
    d=b.put('60596',-100,-160,-70,'dark green',rot=180)
    door=b.attach('60616a',to=d.hinge[0],by=('hinge',0),yaw=0,color='trans clear')
    b.attach('6141',to=door.open[0],by=('tube',0),color='pearl gold')
    for y in (-184,-208): b.put('3010',-100,y,-70,'tan')
    # Cornice and flat roof tie all four walls together.
    for x in range(-350,31,20): b.put('87087',x,-232,-70,'dark green',rot=180)
    for x in (-280,-120):
        for z in (-220,-140): b.put('3035',x,-240,z,'dark bluish gray')
        b.put('3034',x,-240,-80,'dark bluish gray')
    for z in (-220,-140): b.put('3031',0,-240,z,'dark bluish gray')
    b.put('3020',0,-240,-80,'dark bluish gray')
    for x in range(-350,31,20):
        b.put('3070b',x,-248,-250,'dark green')
    for z in range(-230,-89,20):
        for x in (-350,30): b.put('3070b',x,-248,z,'dark green')
    # Alternating two-stud stripes, anchored to the roof's front stud row.
    for x in (-320,-280,-240,-200,0):
        b.put('3298',x,-264,-70,'red' if (x//40)%2 else 'white',rot=180)
    # PIZZA letter plaque and pizza medallions at the lintel.
    for x,ch in zip(range(-130,-211,-20),'pizza'):
        s=b.grid[(x,-222.0,-60.0)]
        b.attach('3070bpt'+ch,to=s,by=('hole',0),orient=spin((1,0,0),-90) @ spin(UP,180),color='dark green')
    for x in (-290,-50):
        s=b.grid[(x,-222.0,-60.0)]
        spacer=b.attach('3024',to=s,by=('hole',0),color='dark green')
        b.attach('4150p02',to=spacer.stud[0],by=('hole',3),orient=spin((1,0,0),-90),color='tan')
    # Interior counter with two freshly baked pizzas.
    for x in (-280,-200):
        b.put('3001',x,-40,-200,'dark red')
        b.put('3001',x,-64,-200,'dark red')
        p=b.put('3020',x,-72,-200,'white')
        b.attach('4150p02',to=p.stud[3],by=('hole',0),color='tan')
    for x in range(-250,-109,20):
        for z in range(-230,-89,20):
            # one genuine underside hole per quadrant
            supports={(-170,-210),(-230,-170),(-190,-110),(-130,-150)}
            b.put('3024' if (x,z) in supports else '3070b',x,-248,z,'dark bluish gray')
    for x,z in supports: b.put('3024',x,-256,z,'red')
    tomato(b,-180,-160,-256)

def tomato(b,cx,cz,roof):
    # Broad red body with sculpted four-quarter dome, inset cartoon face.
    for r in (0,90,180,270): b.put('2577',cx,roof-24,cz,'red',rot=r)
    # Two center courses have a smooth front panel surrounded by curved shoulders.
    for y in (roof-48,roof-72):
        for r in (0,270): b.put('2577',cx,y,cz,'red',rot=r)
        # front quadrant rounded corners; 3x3 corners leave the face centre clear
        b.put('5152',cx-20,y,cz+20,'red',rot=180)
        b.put('5152',cx+20,y,cz+20,'red',rot=90)
        for x in (-10,10):
            for z in (10,30,50): b.put('3005',cx+x,y,cz+z,'red')
        for x in (-10,10): b.put('87087',cx+x,y,cz+70,'red',rot=180)
        for x in (-50,-70,50,70): b.put('3005',cx+x,y,cz+10,'red')
    # Smooth white dishes and centred pupils give the mascot a readable face.
    eyeplate=b.attach('3020',to=b.grid[(cx-10,roof-62,cz+80)],by=('hole',3),orient=spin((1,0,0),-90),color='red')
    for i in (0,6):
        sp=b.attach('6141',to=eyeplate.stud[i],by=('tube',0),color='red')
        eye=b.attach('4740',to=sp.stud[0],by=('tube',0),color='white')
        b.attach('98138',to=eye.open[0],by=('tube',0),color='black')
    # Two curved banana elements form a broad, tapered handlebar moustache.
    for dx,right in [(-10,False),(10,True)]:
        nose=b.attach('3062b',to=b.grid[(cx+dx,roof-38,cz+80)],by=('tube',0),color='red')
        disc=b.attach('6141',to=nose.open[0],by=('tube',0),color='red')
        clip=b.attach('15712',to=disc.stud[0],by=('hole',0),orient=spin((1,0,0),-90) @ spin(UP,90),color='black')
        orientation=spin((0,0,1),180) @ spin((1,0,0),90) if right else spin((1,0,0),-90)
        b.attach('33085',to=clip.clip[0],by=('bar',0),orient=orientation,color='black')
    for r in (0,90,180,270):
        off=spin(UP,r)
        # dome origins offset one half stud into each quadrant
        p=move(cx,roof-136,cz) @ off @ move(10,0,-10)
        b.put('49612',p.t[0],p.t[1],p.t[2],'red',rot=r)
    # Tomato's leafy crown and upright stem grow from the dome's center studs.
    for dx,dz,r in [(-10,-10,270),(10,-10,0),(-10,10,180),(10,10,90)]:
        b.put('32607',cx+dx,roof-144,cz+dz,'green',rot=r)
    stem=b.put('3062b',cx+10,roof-168,cz+10,'green')
    b.attach('32607',to=stem.open[0],by=('tube',0),yaw=45,color='green')

def build():
    b=Builder('Tomato Express — pizza party on the street')
    # Raised pavement and continuous dark asphalt, framed like a display set.
    for x in range(-320,321,160):
        for z in range(-240,241,80): b.put('3035',x,0,z,'dark bluish gray')
    for x in range(-380,381,40):
        for z in range(-260,261,40):
            sidewalk=z<0
            b.put('3022',x,-8,z,'light bluish gray' if sidewalk else 'dark bluish gray')
            # Keep studs below restaurant walls and bus step bases available.
            if sidewalk:
                inside=-360<=x<=40 and -260<=z<=-60
                if inside: continue
                b.put('3022' if (x,z) in {(-260,-20),(-180,-20),(-380,-20)} else '3068b',x,-16,z,'light bluish gray' if ((x//40+z//40)%4) else 'very light bluish gray')
            else:
                if x==280 and z in (180,220):
                    b.put('3022',x,-16,z,'dark bluish gray')
                    continue
                b.put('3068b',x,-16,z,'dark bluish gray')
    # Restaurant is seated on the sidewalk plates (Y=-8), not atop decorative tiles.
    restaurant(b)
    # Road marking tiles on the road surface, dashed center line.
    for x in range(-320,321,120):
        if x==280: continue
        b.put('2431',x,-24,260,'white')
    # Outdoor pizza table and cook occupy the pavement beside the shop.
    for y in (-40,-64): b.put('3941',-180,y,-20,'dark green')
    table=b.put('60474',-180,-72,-20,'white')
    b.put('4150p02',-180,-80,-20,'tan')
    b.put('33054',-210,-96,-10,'red',rot=90)
    cook,foot=chef()
    b.a.attach(cook,to=b.grid[(-250.0,-16.0,-10.0)],by=foot,orient=spin(UP,180))
    # Leaf-filled terracotta planter softens the corner of the pavement.
    pot=b.put('3941',-380,-40,-20,'dark orange')
    for i in (0,3):
        leaf=b.attach('32607',to=pot.stud[i],by=('tube',0),yaw=180 if i==0 else 0,color='green')
        flower=b.attach('99249',to=leaf.clip[0],by=('bar',0),orient=ID,slide=9,color='green')
    vehicle=bus()
    b.a.add(vehicle,pose=move(140,-8,100))
    return b.a

if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=205,el=25,width=1600,height=1100)

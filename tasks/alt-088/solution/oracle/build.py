from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

# All coordinates use native LDraw units; the small helpers keep the stud lattice explicit.
def brick(a, stem, col, x=0, y=0, z=0, rot=0):
    return a.add(stem, color=col, pose=move(x,y,z) @ spin(UP,rot))

def ocean():
    a=Assembly('Tidal lagoon')
    foundation=brick(a,'91405','bright green')
    for z in [-150,150]:
        for x in range(-140,141,40):
            a.attach('3004',color='dark blue',to=foundation.stud.near((x-10,0,z)),by=('hole',0),orient=ID)
    # Rectangular mosaic, intentionally alternating deep blue and turquoise.
    rows=[ [('3001','blue',4,2),('3001','dark azure',4,2),('3001','medium azure',4,2),('3001','blue',4,2)],
           [('3002','blue',3,2),('3003','medium azure',2,2),('3001','dark azure',4,2),('3002','blue',3,2),('3001','blue',4,2)],
           [('3001','medium azure',4,2),('3003','blue',2,2),('3001','blue',4,2),('3003','medium azure',2,2),('3001','dark azure',4,2)],
           [('3001','blue',4,2),('3002','blue',3,2),('3003','blue',2,2),('3002','blue',3,2),('3001','medium azure',4,2)],
           [('3001','dark azure',4,2),('3003','blue',2,2),('3001','medium azure',4,2),('3003','medium azure',2,2),('3003','blue',2,2),('3045','medium azure',2,2)],
           [('3010','medium azure',4,1),('3010','medium azure',4,1),('3004','dark azure',2,1),('3004','dark azure',2,1),('3003','medium azure',2,2),('3045','medium azure',2,2)],
           [('3004','dark azure',2,1),('3004','dark azure',2,1),('3004','medium azure',2,1),('3004','medium azure',2,1),('3045','medium azure',2,2),('3045','medium azure',2,2)] ]
    for row, blocks in enumerate(rows):
        x=-150; z=-130+row*40
        for stem,col,w,d in blocks:
            for dz in ([0,20] if d==1 else [0]):
                a.attach(stem,color=col,to=foundation.stud.near((x,0,z+dz)),by=('hole',0),orient=ID)
            x+=20*w
        if x < 170:
            for xx in range(x,151,40):
                a.attach('3039',color='blue',to=foundation.stud.near((xx,0,z)),by=('hole',0),orient=ID)
    return a

def rock():
    a=Assembly('Weathered mermaid rock')
    root=brick(a,'3029','dark bluish gray',rot=90)
    for x in [-20,20]: brick(a,'3001','dark bluish gray',x,-24,20,90)
    brick(a,'3001','dark bluish gray',0,-48,20)
    brick(a,'3001','light bluish gray',0,-72,20)
    brick(a,'3001','light bluish gray',0,-48,60)
    for x in [-30,30]: brick(a,'3245c','light bluish gray',x,-48,100,90)
    brick(a,'3001','light bluish gray',0,-72,80)
    brick(a,'90195','light bluish gray',0,-48,110)
    for x in [-30,10]:
        a.attach('3676',color='dark bluish gray',to=root.stud.near((x,0,-110)),by=('hole',0),orient=ID)
    top=brick(a,'11212','dark bluish gray',-10,-80,10)
    brick(a,'11212','dark bluish gray',10,-80,70)
    brick(a,'14769','dark bluish gray',0,-88,80)
    return a,root.hole[0],top

def face(a, lower_y, pirate=False):
    brick(a,'3001','tan',0,lower_y,0)
    front=brick(a,'30414','tan',0,lower_y-24,-10)
    for x in [-20,20]: brick(a,'3004','tan',x,lower_y-24,10)
    for idx in [1,2]:
        if pirate and idx==1:
            a.attach('47905',color='black',to=front.open[idx],by=('hole',0))
        else:
            a.attach('98138p07',color='white',to=front.open[idx],by=('tube',0))
    if pirate:
        brick(a,'3001','red',0,lower_y-48,0)
        brim=brick(a,'2456','black',0,lower_y-72,0)
        # Three-stud crown centred on a stud, with complementary sloping ends.
        brick(a,'3002','black',10,lower_y-96,0)
        for z in [-10,10]:
            a.attach('3040b',color='black',to=brim.stud.near((-30,lower_y-72,z)),by=('hole',1),orient=spin(UP,270))
        # Right tip is a narrow separate slope.
        a.attach('3040b',color='black',to=brim.stud.near((50,lower_y-72,-10)),by=('hole',1),orient=spin(UP,90))
    else:
        for z in [-20,20]: brick(a,'3001','orange',0,lower_y-48,z)
        for x in [-30,-10,10,30]:
            for dy in [24,0,-24]: brick(a,'3004','orange',x,lower_y+dy,60 if dy==24 else 40,90)
        for x in [-20,20]:
            brick(a,'3039','bright light orange',x,lower_y-72,-10)
            brick(a,'3039','bright light orange',x,lower_y-72,10,180)
    return front

def posed_head(a, neck, angle, pirate=False):
    h=Assembly('Pirate bicorne and face' if pirate else 'Mermaid face and flowing hair')
    face(h,0,pirate=pirate)
    base=a.attach('3680',color='blue',to=neck.stud[0],by=('hole',0),orient=ID)
    top=a.attach('3679',color='light bluish gray',to=base.hinge[0],by=('hinge',0),yaw=angle)
    return a.attach(h,to=top.stud[0],by=h.children[0].hole[2],orient=spin(UP,angle))

def mermaid():
    a=Assembly('Mermaid offering a golden chalice')
    root=brick(a,'3003','green',0,0,-60)
    brick(a,'3003','green',0,-24,-40)
    for x in [-20,20]: brick(a,'3039','green',x,-48,-30)
    seat=brick(a,'3001','green',0,-72,-20)

    for x,rot in [(-10,270),(10,90)]:
        fin=brick(a,'4287c','green',x,-24,-70,rot)
        a.attach('85984',color='green',to=fin.open[0] if x<0 else fin.open[1],by=('hole',0),orient=ID)
    brick(a,'3001','dark purple',0,-96,0)
    for x in [-20,20]: brick(a,'3003','medium nougat',x,-120,0)
    for x in [-30,30]:
        mount=brick(a,'4070','green',x,-96,-30)
        a.attach('33291',color='dark pink',to=mount.open[0],by=('tube',0),yaw=45)
    neck=brick(a,'3003','medium nougat',0,-144,0)
    brick(a,'3622','tan',50,-144,-10)
    brick(a,'3622','tan',-30,-144,-30,270)
    brick(a,'3004','medium nougat',-30,-120,-60,90)
    brick(a,'3005','medium nougat',-30,-96,-70)
    posed_head(a,neck,20)
    hand=brick(a,'3005','yellow',70,-168,-10)
    a.attach('98262',color='yellow',to=hand.stud[0],by=('tube',0),orient=ID)
    return a,seat.hole[1]

def rowboat():
    a=Assembly('Pirate wooden rowing skiff')
    root=brick(a,'3795','reddish brown',0,0,0,90)
    brick(a,'3795','reddish brown',0,0,120,90)
    for x,rot in [(-10,270),(10,90)]:
        for z in [-20,140]: brick(a,'3660b','reddish brown',x,-24,z,rot)
    for z in [30,90]: brick(a,'3002','reddish brown',0,-24,z,90)
    for x in [-30,30]:
        for z in [20,60,100]: brick(a,'30136','dark orange',x,-24,z,90)
        for z in [0,120]: brick(a,'3010','reddish brown',x,-48,z,90)
        brick(a,'3040b','reddish brown',x,-48,70)
        brick(a,'15207','reddish brown',x,-72,60,90)
    for x in [-30,30]: brick(a,'3004','light bluish gray',x,-72,120,90)
    seat=brick(a,'3710','tan',0,-80,110)
    brick(a,'3710','tan',0,-56,-10)
    # The spare oar's shaft passes across the far transom.
    brick(a,'3023b','tan',20,-56,150)
    for i in [1,2,3]: brick(a,'3023b','tan',20+20*i,-56-8*i,150)
    brick(a,'3022','tan',100,-88,160)
    return a,root.hole[0],seat

def pirate():
    a=Assembly('Pirate reaching for the treasure')
    root=brick(a,'3002','black',-20,0,-10,90)
    brick(a,'3002','black',20,0,-10,90)
    brick(a,'3001','red',0,-24,0)
    brick(a,'3001','red',0,-48,0)
    brick(a,'3003','yellow',0,-72,0)
    for x in [-30,30]: brick(a,'3004','white',x,-72,0,90)
    neck=brick(a,'3003','medium nougat',0,-96,0)
    brick(a,'3622','tan',-50,-96,-10)
    brick(a,'3005','yellow',-70,-120,-10)
    brick(a,'3622','tan',30,-96,-10,270)
    brick(a,'3005','medium nougat',30,-72,-30)
    brick(a,'3005','medium nougat',30,-48,-30)
    posed_head(a,neck,-20,pirate=True)
    return a,root.hole[-1]

def sea_details(scene, placed, sea):
    refs=[c for child in sea.children for c in child.stud if abs(c.at[1]+24)<1e-6]
    def target(x,z):
        ref=min(refs,key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)
        if abs(ref.at[0]-x)>1e-6 or abs(ref.at[2]-z)>1e-6:
            raise ValueError(f'No ocean stud at {(x,z)}')
        return placed.connector(ref)
    for x,z in [(-130,-80),(-10,-100),(30,80)]:
        scene.attach('93273',color='medium azure',to=target(x,z-30),by=('hole',2),orient=ID)
    for x,z in [(150,-50),(150,10)]:
        scene.attach('50950',color='medium azure',to=target(x,z-20),by=('hole',1),orient=ID)
    for x,z,index in [(-110,-150,0),(30,-150,0),(150,-110,0)]:
        scene.attach('3069b',color='white',to=target(x,z),by=('hole',index),orient=spin(UP,90))
    for x,z in [(-150,90),(-150,150)]:
        scene.attach('4727',color='bright green',to=target(x,z),by=('tube',0),orient=ID)
    coral=scene.attach('3941',color='dark purple',to=target(-150,-150),by=('hole',0),orient=ID)
    stalk=scene.attach('3005',color='magenta',to=coral.stud[3],by=('hole',0),orient=ID)
    scene.attach('33291',color='bright light orange',to=stalk.stud[0],by=('tube',0),orient=ID)

def build():
    scene=Assembly("The Mermaid's Bargain")
    sea_model=ocean()
    sea=scene.add(sea_model)
    sea_details(scene,sea,sea_model)
    refs=[c for child in sea_model.children for c in child.stud if abs(c.at[1]+24)<1e-6]
    def water_stud(x,z):
        ref=next(c for c in refs if abs(c.at[0]-x)<1e-6 and abs(c.at[2]-z)<1e-6)
        return sea.connector(ref)
    r,r_anchor,rock_top=rock()
    placed_rock=scene.attach(r,to=water_stud(-50,-70),by=r_anchor,orient=ID)
    m,m_anchor=mermaid()
    scene.attach(m,to=placed_rock.connector(rock_top.stud[0]),by=m_anchor,orient=ID)
    b,b_anchor,seat=rowboat()
    placed_boat=scene.attach(b,to=water_stud(110,-110),by=b_anchor,orient=ID)
    p,p_anchor=pirate()
    scene.attach(p,to=placed_boat.connector(seat.stud[0]),by=p_anchor,orient=ID)
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=20,el=25)
    view(model,output / 'back.png',az=210,el=25)

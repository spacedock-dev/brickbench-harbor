from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view


def leaf(name='leaf'):
    a=Assembly(name)
    p=a.add('3021',color='green')
    # Broad blade, tapering to a smooth sloping tip.
    a.attach('3039',to=p.stud[0],by=('hole',0),orient=spin(UP,90),color='green')
    a.attach('85984',to=p.stud[4],by=('hole',0),orient=spin(UP,90),color='green')
    return a,p.hole[4]


def flower_large():
    a=Assembly('Rose cosmos')
    p=a.add('3031',color='bright green')
    # Four interlocking arms support an eight-stud pinwheel corolla.
    configs=[(-20,-40,0),(40,-20,90),(20,40,180),(-40,20,270)]
    for x,z,angle in configs:
        r=spin(UP,angle)
        # All coordinates here are exact half-stud grid placements.
        a.add('3001',pose=move(x,-24,z)@r,color='bright pink')
        # Align the high edge with the inner edge of its petal.
        off={0:(-20,-50),90:(50,-20),180:(20,50),270:(-50,20)}[angle]
        a.add('3037',pose=move(off[0],-48,off[1])@r,color='magenta')
    c=a.attach('3003',to=p.stud[5],by=('hole',0),orient=ID,color='yellow')
    c=a.attach('3003',to=c.stud[0],by=('hole',0),orient=ID,color='yellow')
    return a,p.hole[5],c.stud[0]


def small_flower(name,shade):
    a=Assembly(name)
    p=a.add('15397',color='medium lavender')
    # Separate petals surround a centered, scalloped yellow disk.
    for idx,angle in ((1,0),(4,90),(3,180),(0,270)):
        if shade=='white':
            a.attach('6215',to=p.stud[idx],by=('hole',0),orient=spin(UP,angle+270),color='white')
        else:
            a.attach('3039',to=p.stud[idx],by=('hole',3),orient=spin(UP,angle),color='medium lavender')
    seat=a.attach('3005',to=p.stud[2],by=('hole',0),color='yellow')
    c=a.attach('98262',to=seat.stud[0],by=('tube',0),color='yellow')
    a.attach('33291',to=c.stud[0],by=('tube',0),color='bright light orange')
    return a,p.hole[3],p


def butterfly_wing():
    a=Assembly('Golden wing')
    root=a.add('92582',color='black')
    front=a.attach('3002',to=root.stud[0],by=('hole',5),orient=ID,color='black')
    gold=a.attach('3037',to=front.stud[5],by=('hole',7),orient=ID,color='yellow')
    a.attach('3023b',to=gold.stud[0],by=('hole',0),orient=ID,color='orange')
    rear=a.attach('3002',to=root.stud[1],by=('hole',0),orient=spin(UP,90),color='black')
    a.add('3039',pose=move(-20,-48,30)@spin(UP,180),color='bright light orange')
    a.add('3004',pose=move(-20,-48,10),color='orange')
    return a,root.hinge[0]


def butterfly():
    a=Assembly('Amber butterfly')
    p=a.add('3020',pose=spin(UP,90),color='tan')
    left=a.attach('60471',to=p.stud.near((-10,0,-10)),by=('hole',1),orient=spin(UP,270),color='black')
    right=a.attach('60471',to=p.stud.near((10,0,-10)),by=('hole',0),orient=spin(UP,90),color='black')
    wing,joint=butterfly_wing()
    a.attach(wing,to=left.hinge[0],by=joint,orient=spin((0,0,1),22.5))
    other=wing.mirror('x',name='Golden wing right')
    a.attach(other,to=right.hinge[0],by=other.connector(joint),orient=spin((0,0,1),-22.5))
    for z in (-10,10):
        body=a.add('3004',pose=move(0,-32,z),color='black')
        a.attach('85984',to=body.stud[0],by=('hole',0),orient=ID,color='black')
    head=a.attach('3004',to=p.stud.near((-10,0,-30)),by=('hole',0),orient=ID,color='black')
    for i in (0,1):
        feeler=a.attach('4081b',to=head.stud[i],by=('hole',0),orient=ID,color='blue')
        a.attach('98138p07',to=feeler.stud[0],by=('tube',0),color='white')
    a.attach('30136',to=p.stud.near((-10,0,30)),by=('hole',0),orient=ID,color='black')
    return a,p.hole.near((-10,8,-10))


def build():
    """Return the complete, connected butterfly garden display."""
    m=Assembly('Butterfly garden')
    ground=m.add('3028',color='bright green')
    soil=[]
    for x in (-40,40):
        for z in (-20,20):
            soil.append(m.attach('3001',to=ground.stud.near((x-30,0,z-10)),by=('hole',0),orient=ID,color='dark tan'))
    edge_soil={}
    for x in (-100,100):
        for z in (-20,20):
            edge_soil[x,z]=m.attach('3003',to=ground.stud.near((x-10,0,z-10)),by=('hole',0),orient=ID,color='dark tan')
    def soilstud(x,z):
        return min((c for b in soil for c in b.stud),key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)
    # Tall central stem at the rear.
    t=m.attach('3004',to=soilstud(-10,30),by=('hole',0),color='dark green')
    holders=[]
    for i,ang in ((0,0),(1,180)):
        holders.append(m.attach('4070',to=t.stud[i],by=('hole',1),orient=spin(UP,ang),color='green'))
    t=m.attach('3004',to=holders[0].stud[0],by=('hole',0),orient=ID,color='dark green')
    for _ in range(6): t=m.attach('3004',to=t.stud[0],by=('hole',0),orient=ID,color='dark green')
    blossom,base,center=flower_large()
    bloom=m.attach(blossom,to=t.stud[0],by=base,orient=ID)
    fly,mount=butterfly()
    m.attach(fly,to=bloom.connector(center),by=mount,orient=ID)
    # Two lower blooms flank the central stem.
    side_holders=[]
    for x,levels,col in ((-70,3,'bright green'),(70,4,'yellowish green')):
        foot=m.attach('3004',to=ground.stud.near((x,0,-50)),by=('hole',0),color='lime')
        st=m.attach('3004',to=foot.stud[0],by=('hole',0),color=col)
        h=m.attach('4070',to=st.stud[0],by=('hole',1),color='green')
        side_holders.append(h)
        m.attach('3005',to=st.stud[1],by=('hole',0),color='lime')
        st=m.attach('3004',to=h.stud[0],by=('hole',0),orient=ID,color=col)
        for _ in range(levels-2): st=m.attach('3004',to=st.stud[0],by=('hole',0),orient=ID,color=col)
        # Plate-shaped lavender flower and white daisy.
        f,base,_=small_flower('Ivory daisy' if x<0 else 'Lavender bloom','white' if x<0 else 'lavender')
        m.attach(f,to=st.stud[0],by=base,orient=ID)
    for idx,h in enumerate(holders):
        blade,root=leaf('Broad leaf '+str(idx+1))
        orientation=spin((0,0,1),30 if idx==0 else -30)@spin((1,0,0),90 if idx==0 else -90)
        if idx==1: orientation=orientation@spin(UP,180)
        spacer=m.attach('33291',to=h.open[0],by=('tube',0),color='bright green')
        m.attach(blade,to=spacer.open[0],by=root,orient=orientation)
    # Smaller upright leaves around the two outer stems.
    for idx,h in enumerate(side_holders):
        spacer=m.attach('33291' if idx==0 else '6141',to=h.open[0],by=('tube',0),color='bright green' if idx==0 else 'reddish brown')
        m.attach('60481a',to=spacer.open[0] if idx==0 else spacer.stud[0],by=('hole',0),orient=spin((1,0,0),90)@spin(UP,90 if idx==0 else 270),color='dark green')
    # A pair of broad basal leaves fills the space between the three stalks.
    m.attach('3039',to=soilstud(-30,-30),by=('hole',0),orient=spin(UP,270),color='green')
    m.attach('3039',to=soilstud(30,-30),by=('hole',2),orient=spin(UP,90),color='green')
    # Small molded leaf sprays soften the edge of the display mound.
    for x in (-90,90):
        edge=edge_soil[-100 if x<0 else 100,20]
        m.attach('4727',to=edge.stud.near((x,-24,30)),by=('tube',0),color='bright green')
    return m


if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=20,el=40)

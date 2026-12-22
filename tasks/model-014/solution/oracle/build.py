from brickagent import Assembly, ID, UP, move, spin, check, view

X=(1,0,0)

def boy():
    m=Assembly('The young conductor')
    hips=m.add('3815b',color='dark tan')
    right=m.attach('3816c',to=hips.hinge[0],by=('hinge',0),color='tan')
    m.attach('3817c',to=hips.hinge[1],by=('hinge',0),color='tan')
    torso=m.attach('973p50',to=hips.fixed[1],by=('fixed',0),color='green')
    hands=[]
    for stem,index,angle in [('3818',0,225),('3819',1,230)]:
        arm=m.attach(stem,to=torso.hinge[index],by=('hinge',0),yaw=angle,color='green')
        hands.append(m.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    head=m.attach('3626bp01',to=torso.pin[0],by=('socket',0),color='yellow')
    m.attach('4506',to=head.open[0],by=('tube',0),color='green')
    m.attach('87994',to=hands[0].clip[0],by=('bar',0),slide=18,color='white')
    return m,right.hole[2]

def lion():
    m=Assembly('Horned lion figurehead')
    backing=m.add('11213',color='white')
    # Locks curl away from the cheek and form a rounded, ruffled silhouette.
    for x in [-50,50]:
        for z in [-10,10]:
            m.attach('11477',to=backing.stud.near((x,0,z)),by=('hole',1),orient=spin(UP,90 if x<0 else -90),color='white')
    for z in [-50,50]:
        for x in [-10,10]:
            m.attach('11477',to=backing.stud.near((x,0,z)),by=('hole',1),orient=spin(UP,180 if z<0 else 0),color='white')
    core=m.attach('3020',to=backing.stud.near((-30,0,-10)),by=('hole',0),orient=ID,color='white')
    for x in [-30,30]:
        for z in [-30,30]:
            lock=m.attach('3023b',to=backing.stud.near((x,0,z)),by=('hole',1 if x<0 else 0),orient=ID,color='white')
            m.attach('11477',to=lock.stud[0 if x<0 else 1],by=('hole',1),orient=spin(UP,90 if x<0 else -90),color='white')
    face=m.attach('3031',to=core.stud[0],by=('hole',1),orient=ID,color='red')
    face=m.attach('3031',to=face.stud[0],by=('hole',0),orient=ID,color='red')
    for x in [-30,30]:
        eye=m.attach('6141',to=face.stud.near((x,-16,10)),by=('tube',0),color='yellow')
        m.attach('98138p07',to=eye.stud[0],by=('tube',0),color='white')
        horn_holder=m.attach('87087',to=face.stud.near((x,-16,30)),by=('hole',0),orient=spin(UP,180),color='red')
        socket=m.attach('4589',to=horn_holder.open[0],by=('tube',0),orient=spin(X,-90),color='yellow')
        m.attach('13564',to=socket.clip[0],by=('bar',0),align=((-1,0,0),(0,0,1)),yaw=90 if x<0 else -90,slide=8,color='yellow')
    for x in [-10,10]:
        muzzle=m.attach('3062b',to=face.stud.near((x,-16,-10)),by=('tube',0),color='white')
        m.attach('98138',to=muzzle.open[0],by=('tube',0),color='white')
    nose=m.attach('15573',to=face.stud.near((-10,-16,10)),by=('hole',0),orient=ID,color='red')
    m.attach('98138',to=nose.open[0],by=('tube',0),color='black')
    mouth=m.attach('3023b',to=face.stud.near((-10,-16,-30)),by=('hole',0),orient=ID,color='black')
    m.attach('3069b',to=mouth.stud[0],by=('hole',0),orient=ID,color='black')
    for x in [-30,30]:
        m.attach('54200',to=face.stud.near((x,-16,-30)),by=('hole',0),orient=ID,color='white')
    return m,backing.hole.near((-10,8,-30))

def white_sail():
    m=Assembly('White sail')
    center=m.add('3035',pose=spin(UP,90),color='white')
    left=m.add('3545',pose=move(-70,0,0),color='white')
    right=m.add('3544',pose=move(70,0,0),color='white')
    lower=m.attach('4477',to=left.stud.near((-90,0,70)),by=('hole',0),orient=ID,color='white')
    middle=m.attach('3666',to=left.stud.near((-50,0,-10)),by=('hole',0),orient=ID,color='white')
    covered={(round(c.at[0]),round(c.at[2])) for p in [lower,middle] for c in p.stud}
    # Smooth the sheet, preserving the diagonal outlines of the wing plates.
    for panel in [center,left,right]:
        for c in panel.stud:
            point=(round(c.at[0]),round(c.at[2]))
            if point not in covered:
                m.attach('3070b',to=c,by=('hole',0),orient=ID,color='white')
    m.attach('6636',to=middle.stud[0],by=('hole',0),orient=ID,color='white')
    m.attach('6636',to=lower.stud[0],by=('hole',0),orient=ID,color='white')
    m.attach('2431',to=lower.stud[6],by=('hole',0),orient=ID,color='white')
    return m,center.hole.near((-30,8,70))

def build():
    m=Assembly('The Red Lion and the Wind Conductor')
    hull=m.add('28925',pose=spin(UP,90),color='red')
    # Golden gunwale and warm timber floor.
    for x in range(-150,11,20):
        for z in [-70,70]:
            m.attach('3070b',to=hull.stud.near((x,0,z)),by=('hole',0),orient=ID,color='yellow')
    m.attach('6636',to=hull.stud.near((-150,0,-50)),by=('hole',0),orient=spin(UP,90),color='yellow')
    for stud in hull.stud:
        x,y,z=stud.at
        if abs(y)<0.01 and x>10.01 and not (x>=109.99 and abs(z)<20):
            m.attach('3070b',to=stud,by=('hole',0),orient=ID,color='red')
    for z in [-50,-30,-10,10,30,50]:
        for x in [-100,-20]:
            if z==-30 and x==-100: continue
            if z==-30 and x==-20: continue
            if z==30 and x==-20: continue
            m.attach('2431',to=hull.stud.near((x-30,48,z)),by=('hole',0),orient=ID,color='tan')
    for x,z,stem in [(-130,-30,'63864'),(-30,-30,'63864'),(-50,30,'63864')]:
        m.attach(stem,to=hull.stud.near((x,48,z)),by=('hole',0),orient=ID,color='tan')
    # Boy has a dedicated studded footing amid the tiled deck.
    foot=m.attach('3023b',to=hull.stud.near((-70,48,-30)),by=('hole',0),orient=ID,color='reddish brown')
    fig,sole=boy()
    m.attach(fig,to=foot.stud[0],by=sole,orient=ID)
    # Bow rises through a swept red neck, supporting the oversized head.
    neck=m.attach('3002',to=hull.stud.near((110,0,-10)),by=('hole',0),orient=ID,color='red')
    neck=m.attach('3002',to=neck.stud[0],by=('hole',0),orient=ID,color='red')
    cap=m.attach('3020',to=neck.stud[0],by=('hole',0),orient=ID,color='red')
    # SNOT mount facing +X.
    mount=m.attach('87087',to=cap.stud.near((170,-56,-10)),by=('hole',0),orient=spin(UP,90),color='red')
    head,back=lion()
    # native face x runs across the boat, native z is vertical; -Y points forwards
    face_rot=spin(UP,90)@spin(X,90)
    m.attach(head,to=mount.open[0],by=back,orient=face_rot)
    # Slim mast. A SNOT brick at the lower corner seats the white triangular sail.
    mast=m.attach('3062b',to=hull.stud.near((10,48,30)),by=('tube',0),color='reddish brown')
    for i in range(12):
        if i==5:
            mast=m.attach('87087',to=mast.open[0],by=('hole',0),orient=ID,color='reddish brown')
            sail_anchor=mast
        else:
            target=mast.stud[0] if len(mast.stud) else mast.open[0]
            mast=m.attach('3062b',to=target,by=('tube',0),color='reddish brown')
    sail_rot=spin(X,90)@spin(UP,180)
    sail,corner=white_sail()
    m.attach(sail,to=sail_anchor.open[0],by=corner,orient=sail_rot)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=55,el=22)
    view(model,'/work/back.png',az=230,el=22)

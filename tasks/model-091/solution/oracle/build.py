"""The Last Ride: a 120-piece display sculpture with a posed airman."""

from pathlib import Path
from brickagent import Assembly, ID, move, spin, check, view
X=(1,0,0); Y=(0,1,0); Z=(0,0,1)
GRAY='light bluish gray'; DARK='dark bluish gray'
UPPER_X=-15; FORE_Y=35; FORE_Z=220; PALM_Z=15; PALM_Y=210

def bomb_unit():
    b=Assembly('bomb')
    hub=b.add('4733',color=DARK)
    # Four radial tail vanes, with brackets converting the side studs.
    for n,idx in enumerate((4,2,1,3)):
        rot=spin(Y,n*90)
        bracket=b.attach('99207',to=hub.open[idx],by=('hole',0),orient=rot@spin(Z,90),color=DARK)
        fin=b.attach('3020',to=bracket.open[0],by=('hole',0),orient=rot@spin(X,90)@spin(Y,90),color=GRAY)
        for i in (0,4):
            b.attach('3068b',to=fin.stud[i],by=('hole',0),orient=rot@spin(X,90)@spin(Y,90),color=GRAY)
    taper=b.attach('49309',to=hub.open[0],by=('tube',0),orient=ID,color=GRAY)
    ring=b.attach('60474',to=taper.open[0],by=('hole',3),orient=ID,color=DARK)
    cyl=[]
    casing_top=ring.stud[0]
    for i in range(8):
        stem='6222' if i==3 else '87081'
        ring=b.attach(stem,to=casing_top,by=('hole',0),orient=ID,color=GRAY)
        cyl.append(ring)
        casing_top=ring.open[0] if i==3 else ring.stud[0]
    nose=b.attach('3943b',to=casing_top,by=('hole',0),orient=ID,color=GRAY)
    b.attach('30367a',to=nose.stud[0],by=('hole',0),orient=ID,color=GRAY)
    # Underside mount: pin and brick make a real connector path to the stand.
    p=b.attach('2780',to=cyl[3].socket[1],by=('pin',0),orient=spin(Y,90),color='black')
    adapter=b.attach('6541',to=p.pin[1],by=('socket',0),orient=ID,color=DARK)
    socket=b.attach('14418',to=adapter.open[0],by=('hole',0),orient=ID,color=DARK)
    # The saddle is carried by a side pin and an upright hidden post.
    p=b.attach('2780',to=cyl[3].socket[0],by=('pin',0),orient=spin(Y,180),color='black')
    upright=spin(X,-115)
    adapter=b.attach('6541',to=p.pin[1],by=('socket',0),orient=upright@spin(Y,90),color=GRAY)
    saddle=b.attach('3005',to=adapter.open[0],by=('hole',0),orient=upright,color=GRAY)
    saddle=b.attach('3005',to=saddle.stud[0],by=('hole',0),orient=upright,color=GRAY)
    bridge=b.attach('3710',to=saddle.stud[0],by=('hole',0),orient=upright,color=GRAY)
    rider=b.attach('22890',to=bridge.hole[3],by=('open',0),orient=upright@spin(Y,90),color='dark tan')
    return b,socket.ball[0],rider.ball[0]

def airman():
    f=Assembly('airman')
    hips=f.add('3020',pose=move(10,-16,20),color='dark brown')
    # Widely separated hips and dangling boots.
    for side,idx in ((-1,0),(1,6)):
        r=ID if side==1 else spin(Y,180)
        h=f.attach('22890',to=hips.stud[idx],by=('hole',0 if side==1 else 1),orient=r,color='dark tan')
        lr=spin(Z,-90) if side==-1 else spin(Z,90)@spin(Y,180)
        leg=f.attach('14418',to=h.ball[0],by=('ball',0),orient=lr,color='dark tan')
        panel=f.attach('3623',to=leg.open[0],by=('hole',2),orient=lr,color='dark tan')
        thigh=f.attach('3622',to=panel.stud[0],by=('hole',0),orient=lr,color='dark tan')
        # A chunky dark boot, its toe turned forward.
        br=lr@spin(Y,90 if side==-1 else -90)
        boot=f.attach('3004',to=thigh.stud[0],by=('hole',0),orient=br,color='black')
        f.attach('3069b',to=boot.stud[0],by=('hole',0),orient=br,color='black')
        f.attach('3069b',to=thigh.stud[1],by=('hole',0),orient=lr,color='dark tan')
    cover=f.attach('3020',to=h.open[0],by=('hole',6),orient=ID,color='dark tan')
    belt=f.attach('3004',to=cover.stud[0],by=('hole',0),orient=ID,color='dark tan')
    rightbelt=f.attach('3004',to=cover.stud[4],by=('hole',0),orient=ID,color='dark tan')
    rear=f.attach('11211',to=cover.stud[1],by=('hole',1),orient=spin(Y,180),color='dark tan')
    f.attach('3004',to=cover.stud[5],by=('hole',0),orient=ID,color='dark tan')
    spacer=f.attach('6141',to=rear.open[1],by=('tube',0),orient=spin(X,-90),color='dark tan')
    spacer=f.attach('6141',to=spacer.stud[0],by=('tube',0),orient=spin(X,-90),color='dark tan')
    seat=f.attach('14418',to=spacer.stud[0],by=('hole',0),orient=spin(X,-90),color='dark tan')
    jacket=f.attach('11211',to=belt.stud[0],by=('hole',0),orient=ID,color='olive green')
    rightjacket=f.attach('11211',to=rightbelt.stud[0],by=('hole',0),orient=ID,color='olive green')
    f.attach('3010',to=rear.stud[1],by=('hole',0),orient=ID,color='olive green')
    for pocket,idx in ((jacket,0),(rightjacket,1)):
        f.attach('3069b',to=pocket.open[idx],by=('hole',0),orient=spin(X,90)@spin(Y,90),color='tan')
    f.attach('2412b',to=jacket.open[1],by=('hole',0),orient=spin(X,90)@spin(Y,90),color='dark brown')
    shoulders=f.attach('3020',to=jacket.stud[0],by=('hole',0),orient=ID,color='olive green')
    for side,idx in ((-1,0),(1,6)):
        r=ID if side==1 else spin(Y,180)
        sh=f.attach('22890',to=shoulders.stud[idx],by=('hole',0 if side==1 else 1),orient=r,color='olive green')
        ar=spin(X,UPPER_X)@spin(Z,-90) if side==-1 else spin(Z,90)
        arm=f.attach('14418',to=sh.ball[0],by=('ball',0),orient=ar,color='olive green')
        sleeve=f.attach('3622' if side==1 else '3004',to=arm.open[0],by=('hole',1 if side==1 else 0),orient=ar,color='olive green')
        if side==-1:
            elbow=f.attach('22890',to=sleeve.stud[0],by=('hole',1),orient=ar@spin(Y,180),color='olive green')
            ar=spin(Y,FORE_Y)@spin(Z,FORE_Z)
            forearm=f.attach('14418',to=elbow.ball[0],by=('ball',0),orient=ar,color='olive green')
            sleeve=f.attach('3623',to=forearm.open[0],by=('hole',1),orient=ar,color='olive green')
        end=f.attach('22890',to=sleeve.stud[0],by=('hole',1),orient=ar@spin(Y,180),color='olive green')
        f.attach('3070b',to=sleeve.stud[2],by=('hole',0),orient=ar,color='olive green')
        pr=spin(Y,180) if side==1 else spin(Z,PALM_Z)@spin(Y,PALM_Y)
        palm=f.attach('14418',to=end.ball[0],by=('ball',0),orient=pr,color='light nougat')
        hand=f.attach('3023b',to=palm.hole[0],by=('stud',0),orient=pr,color='light nougat')
        if side==-1:
            f.attach('3069b',to=palm.open[0],by=('hole',0),orient=pr,color='light nougat')
        if side==1:
            lift=f.attach('6141',to=palm.open[0],by=('tube',0),orient=ID,color='light nougat')
            f.attach('3629',to=lift.stud[0],by=('tube',0),orient=ID,color='reddish brown')

    # Flight jacket front: pockets, pale collar, and a central harness buckle.
    collar=f.attach('3020',to=sh.open[0],by=('hole',6),orient=ID,color='olive green')
    front=f.attach('11211',to=collar.stud[2],by=('hole',0),orient=ID,color='olive green')
    for idx in (0,1):
        f.attach('98138',to=front.open[idx],by=('tube',0),color='tan')
    f.attach('3004',to=collar.stud[3],by=('hole',0),orient=ID,color='olive green')
    neck=f.attach('3022',to=front.stud[0],by=('hole',0),orient=ID,color='tan')
    jaw=f.attach('11211',to=neck.stud[0],by=('hole',0),orient=ID,color='light nougat')
    backjaw=f.attach('3004',to=neck.stud[1],by=('hole',0),orient=ID,color='light nougat')
    f.attach('3069bp69',to=jaw.open[0],by=('hole',0),orient=spin(X,90),color='light nougat')
    # Two SNOT face bricks carry dark goggles.
    face=f.attach('11211',to=jaw.stud[0],by=('hole',0),orient=ID,color='light nougat')
    back=f.attach('3004',to=backjaw.stud[0],by=('hole',0),orient=ID,color='light nougat')
    for i in (0,1):
        rim=f.attach('6141',to=face.open[i],by=('tube',0),color='dark brown')
        f.attach('98138',to=rim.stud[0],by=('tube',0),color='trans light blue')
    cap=f.attach('3022',to=face.stud[0],by=('hole',0),orient=ID,color='dark brown')
    f.attach('15068',to=cap.stud[0],by=('hole',0),orient=ID,color='dark brown')
    return f,seat.ball[0]

def build() -> Assembly:
    """Return the complete, connected display model without exporting or rendering."""
    m=Assembly('The Last Ride')
    base=m.add('3036',color='black')
    # Reinforced display plinth.
    top=m.attach('3036',to=base.stud[0],by=('hole',0),orient=ID,color=DARK)
    for idx in (0,2,4,24,28):
        m.attach('87079',to=top.stud[idx],by=('hole',0),orient=ID,color='black')
    m.attach('3068b',to=top.stud[26],by=('hole',0),orient=ID,color='black')
    pillar=m.attach('3003',to=top.stud[38],by=('hole',0),orient=ID,color='black')
    for _ in range(5): pillar=m.attach('3003',to=pillar.stud[0],by=('hole',0),orient=ID,color='black')
    mount=m.attach('22890',to=pillar.stud[0],by=('hole',0),orient=spin(Y,180),color=DARK)
    bomb,under,rider=bomb_unit()
    placed=m.attach(bomb,to=mount.ball[0],by=under,orient=spin(X,115))
    fig,hip=airman()
    m.attach(fig,to=placed.connector(rider),by=hip,orient=ID)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(str(output / 'model.mpd'))
    view(model, str(output / 'preview.png'), az=35, el=20)
    view(model, str(output / 'back.png'), az=210, el=25)

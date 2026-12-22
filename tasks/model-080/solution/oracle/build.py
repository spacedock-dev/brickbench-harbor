"""SHARK STRIKE — a brick-built armored boy on a compact display plinth."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

X, Y, Z = (1,0,0), (0,1,0), (0,0,1)
FRONT = spin(X,90)
BACK = spin(X,-90)
SILVER = 'flat silver'
STEEL = 'light bluish gray'
DARK = 'dark bluish gray'
SKIN = 'light nougat'
HAIR = 'reddish brown'


def put(a, stem, x=0, y=0, z=0, c=STEEL, r=ID):
    """Place on the authored stud lattice; stacked bricks use their bottom-face height."""
    return a.add(stem, pose=move(x,y,z) @ r, color=c)


def boot_leg(label):
    a = Assembly(label)
    sole = put(a,'3020',c='black',r=spin(UP,90)) # 2 wide, 4 deep
    put(a,'3020',y=-8,c=DARK,r=spin(UP,90))
    # Long rounded armored toe, heel, and a narrower shin.
    for x in (-10,10):
        put(a,'3040b',x,-32,-10,SILVER)
    put(a,'3003',0,-32,20,SILVER)
    for x in (-10,10):
        put(a,'3070b',x,-40,-10,SILVER)
    put(a,'3022',0,-40,20,DARK)
    for level in (-64,-88):
        put(a,'11211',0,level,10,SILVER)
        put(a,'3004',0,level,30,SILVER)
        # Silver grille on the shin.
        put(a,'2412b',0,level+10,-8,SILVER,FRONT)
    put(a,'3022',0,-96,20,DARK)
    put(a,'3003',0,-120,20,DARK)
    put(a,'3022',0,-128,20,SILVER)
    return a, sole.hole[0]


def chest():
    a=Assembly('twisted shark cuirass')
    floor=put(a,'3032',c=DARK)
    side_mounts={}
    back_mount=None
    for level in (-24,-64,-104):
        for z in (-30,30):
            mid=put(a,'30414',0,level,z,SILVER,r=ID if z<0 else spin(UP,180))
            if level==-64 and z==30: back_mount=mid
            for x in (-50,50):
                turn = {(False,False):-90,(True,False):0,(False,True):180,(True,True):90}[(x>0,z>0)]
                b=put(a,'26604',x,level,z,SILVER,spin(UP,turn))
                if level==-104 and z==-30: side_mounts[x]=b
        put(a,'2456',0,level,0,DARK)
        if level != -104:
            put(a,'3032',0,level-8,0,SILVER)
            put(a,'3032',0,level-16,0,DARK)
    # Vertical silver chest shield. The dark inset mouth has opposing tooth rows.
    shield=put(a,'3032',0,-44,-48,'black',FRONT)
    for yy in (-74,-14):
        put(a,'3710',0,yy,-56,'black',FRONT)
    for x in (-20,20):
        p=put(a,'15208',x,-74,-64,'white',FRONT)
        a.attach('3069b',to=p.stud[0],by=('hole',0),orient=FRONT,color='black')
        p=put(a,'15208',x,-14,-64,'white',FRONT @ spin(UP,180))
        a.attach('3069b',to=p.stud[0],by=('hole',2),orient=FRONT,color='black')
        put(a,'3068b',x,-44,-56,'black',FRONT)
    for x in (-50,50):
        put(a,'93273',x,-44,-48,SILVER,FRONT)
    # Rounded silver shoulder corners and collar, belt-like lower edge.
    for x in (-50,50):
        put(a,'54200',x,-94,-40,SILVER,FRONT)
    put(a,'2431',0,-94,-48,SILVER,FRONT)
    put(a,'2431',0,-112,-30,SILVER)
    put(a,'2431',0,-112,30,SILVER)
    # The tall swept triangular tail part makes the dorsal fin.
    a.attach('2340',to=back_mount.open[1],by=('hole',2),orient=BACK,color=SILVER)
    for x in (-50,-30,30,50):
        put(a,'2431',x,-44,48,SILVER,BACK @ spin(UP,90))
        put(a,'3070b',x,-94,48,SILVER,BACK)
    for yy in (-94,-54,-14):
        put(a,'98138',-10,yy,48,DARK,BACK)
    neck=put(a,'3003',0,-128,0,SKIN)
    nbase=a.attach('3680',to=neck.stud[0],by=('hole',0),orient=ID,color=DARK)
    ntop=a.attach('3679',to=nbase.hinge[0],by=('hinge',0),orient=spin(UP,-8),color=SKIN)
    return a, floor.hole[9], side_mounts, ntop


def head():
    a=Assembly('boy with a toothy grin')
    floor=put(a,'3031',c=SKIN)
    for level in (-24,-64):
        put(a,'30414',0,level,-30,SKIN)
        put(a,'3010',0,level,30,SKIN)
        put(a,'3010',0,level,-10,SKIN)
        if level == -64:
            put(a,'3004',0,level,10,SKIN)
            for x in (-30,30):
                ear=put(a,'87087',x,level,10,SKIN,spin(UP,-90 if x<0 else 90))
                a.attach('98138',to=ear.open[0],by=('tube',0),orient=spin(Z,-90 if x<0 else 90),color=SKIN)
        else:
            put(a,'3010',0,level,10,SKIN)
        put(a,'3031',0,level-8,0,SKIN)
        put(a,'3031',0,level-16,0,SKIN)
    face=put(a,'3031',0,-44,-48,SKIN,FRONT)
    for x in (-30,30):
        put(a,'54200',x,-74,-48,'dark brown',FRONT @ spin(UP,90 if x<0 else -90))
    for x in (-10,10):
        put(a,'3070b',x,-74,-56,SKIN,FRONT)
    for x in (-30,30):
        put(a,'98138p8f',x,-54,-56,'white',FRONT)
    # A broad black smile with bright square teeth and rounded corners.
    smile=put(a,'3710',0,-34,-56,'black',FRONT)
    for x in (-10,10):
        put(a,'3070b',x,-34,-64,'white',FRONT)
    for x in (-30,30):
        put(a,'25269',x,-34,-64,'black',FRONT @ spin(UP,90 if x<0 else 180))
    put(a,'3069b',0,-14,-56,'black',FRONT)
    for x in (-30,30):
        put(a,'25269',x,-14,-56,SKIN,FRONT)
    # Tiny protruding nose at the center of the face.
    nose=put(a,'3794b',0,-54,-56,SKIN,FRONT)
    a.attach('98138',to=nose.open[0],by=('tube',0),orient=FRONT,color=SKIN)
    return a, floor.hole[5]


def haircap(a):
    put(a,'3032',0,-88,0,HAIR)
    for x in (-50,-30,-10,10,30,50):
        tall=x in (-30,-10,10,30)
        extra=16 if x==-10 else 8 if x==10 else 0
        for step in range(extra//8):
            put(a,'3023',x,-96-step*8,-20,HAIR,spin(UP,90))
        spike=put(a,'60481b' if tall else '3040b',x,(-136 if tall else -112)-extra,-10,HAIR)
        a.attach('54200',to=spike.stud[0],by=('hole',0),orient=spin(UP,90 if x<0 else -90),color=HAIR)
        spike=put(a,'3040b',x,-112,10,'dark brown' if x in (-50,50) else HAIR,spin(UP,180))
        a.attach('54200',to=spike.stud[0],by=('hole',0),orient=spin(UP,-90 if x<0 else 90),color=HAIR)


def forearm():
    """Native vertical gauntlet; its stud axis becomes the punch direction."""
    a=Assembly('ridged punch gauntlet and clenched glove')
    root=put(a,'3022',c=DARK)
    for level in (-24,-48,-72):
        put(a,'11211',0,level,-10,SILVER)
        put(a,'11211',0,level,10,SILVER,spin(UP,180))
        # Transverse ribs and a central channel, visible on both sides.
        put(a,'2412b',0,level+10,-28,SILVER,FRONT)
        put(a,'2412b',0,level+10,28,SILVER,BACK)
    put(a,'3022',0,-80,0,DARK)
    # Slightly wider fist, two fingers per row, with a side thumb.
    put(a,'3021',10,-88,0,SILVER)
    put(a,'3002',10,-112,0,SILVER)
    for x in (-10,10,30):
        put(a,'11477',x,-112,0,SILVER)
    return a,root.hole[0]


def punch_shoulder():
    a=Assembly('forward arm shoulder')
    root=put(a,'3022',c=DARK)
    put(a,'3003',0,-24,0,DARK)
    end=put(a,'11211',0,-48,-10,SILVER)
    put(a,'3004',0,-48,10,SILVER)
    put(a,'3068b',0,-56,0,SILVER)
    return a,root.hole[0],end.open[0]


def waist_arm():
    a=Assembly('lowered ridged gauntlet')
    root=put(a,'3795',c=DARK)
    put(a,'3003',-40,-24,0,DARK)
    put(a,'3068b',-40,-32,0,SILVER)
    # Long armored sleeve with four conspicuous ribs.
    put(a,'3002',10,-24,0,SILVER)
    for x in (-10,10,30):
        put(a,'2412b',x,-32,0,SILVER,spin(UP,90))
    put(a,'3022',60,-8,0,SILVER)
    put(a,'3003',60,-32,0,SILVER)
    for x in (50,70):
        put(a,'11477',x,-32,0,SILVER)
    return a,root.hole[0]


def build():
    scene=Assembly('SHARK STRIKE')
    # Two foundation plates, locked together by the upper plinth.
    put(scene,'3036',-60,0,0,DARK,spin(UP,90))
    put(scene,'3036',60,0,0,DARK,spin(UP,90))
    put(scene,'3035',0,-8,0,'black')
    for x in (-100,100):
        put(scene,'3020',x,-8,0,'black',spin(UP,90))
    for z in (-70,70):
        for x in (-80,0,80):
            put(scene,'2431',x,-8,z,'dark turquoise')
    # A crisp tiled rim and exposed fixing studs under the armored soles.
    for x in (-100,100):
        for z in (-20,20):
            put(scene,'3068b',x,-16,z,'black')
    for x in (-100,100):
        for z in (-50,50):
            put(scene,'3069b',x,-8,z,'black')
    for x in (-60,-20,20,60):
        put(scene,'3069b',x,-8,50,'black')
    legs=[]
    for x in (-40,40):
        unit,sole=boot_leg('left armored boot' if x<0 else 'right armored boot')
        legs.append(scene.add(unit,pose=move(x,-16,0)))
    hips=put(scene,'3032',0,-152,0,DARK)
    # Lower hips bridge both leg tops at their true stud height.
    put(scene,'3032',0,-160,0,'black')
    pivot=put(scene,'3680',0,-168,0,DARK)
    top=scene.attach('3679',to=pivot.hinge[0],by=('hinge',0),orient=spin(UP,12),color=DARK)
    body,base,shoulders,neck=chest()
    body_occ=scene.attach(body,to=top.stud[0],by=base,orient=spin(UP,12))
    h,hbase=head()
    haircap(h)
    scene.attach(h,to=body_occ.connector(neck.stud[0]),by=hbase,orient=spin(UP,4))
    sh,shbase,wrist=punch_shoulder()
    shocc=scene.attach(sh,to=body_occ.connector(shoulders[-50].open[0]),by=shbase,
                       orient=spin(UP,12) @ spin(Z,-90))
    arm,armbase=forearm()
    scene.attach(arm,to=shocc.connector(wrist),by=armbase,orient=spin(UP,12) @ FRONT)
    down,downbase=waist_arm()
    scene.attach(down,to=body_occ.connector(shoulders[50].open[1]),by=downbase,
                 orient=spin(UP,12) @ spin(Z,90))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=50,el=18,width=1200,height=1200)
    view(model,output / 'back.png',az=135,el=18,width=1200,height=1200)

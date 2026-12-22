"""Midnight Snack: a brick-built raccoon raiding an overturned bin."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

GRAY = 'light bluish gray'
DARK = 'dark bluish gray'

def put(a, part, x=0, y=0, z=0, c=GRAY, rot=ID):
    return a.add(part, pose=move(x,y,z) @ rot, color=c)

def raccoon():
    a = Assembly('Raccoon')
    # Two broad hind paws and a stepped, rounded-looking gray body.
    for x in (-20,20):
        put(a,'3002',x,-24,50,'black',spin(UP,90))
    for y in (-32,-40):
        put(a,'3020',0,y,20,'tan')
    for y in (-64,-88):
        put(a,'3001',0,y,20)
    for x in (-20,20):
        put(a,'3245c',x,-72,50)
    put(a,'3001',0,-96,60,DARK)
    put(a,'2431',0,-104,70)
    # Each black paw rests on the bin; a small top plate bridges to its arm.
    for x in (-30,30):
        put(a,'3004',x,-112,0,GRAY,spin(UP,90))
        put(a,'3040b',x,-112,-30,'black')
        put(a,'60471',x,-120,-20,'black',
            spin(UP,270 if x < 0 else 90))
    belly=put(a,'44728',0,-96,10,'white')
    put(a,'3023b',0,-96,30,'tan')
    for index in (0,2):
        a.attach('3069b',to=belly.open[index],by=('hole',0),orient=spin((1,0,0),90),color='white')
    put(a,'3004',0,-120,10,'white')
    put(a,'3004',0,-120,30)
    for x in (-10,10):
        put(a,'3040b',x,-144,10,'white')
    put(a,'3001',0,-144,40)
    # The black mask wraps around the two expressive printed eyes.
    eyes=[]
    for x in (-30,30):
        eye_mount=put(a,'47905',x,-168,30,'black')
        eyes.append(eye_mount)
        a.attach('98138p07',to=eye_mount.open[0],by=('tube',0),color='white')
        put(a,'85984',x,-168,40,'black',spin(UP,90))
    a.attach('2431',to=eyes[0].open[1],by=('hole',0),
             orient=spin((1,0,0),-90),color=GRAY)
    put(a,'3004',0,-168,30,'black')
    put(a,'3040b',-10,-168,10,'black',spin(UP,90))
    # A side stud anchors the broad, alternating rings of the swept tail.
    tail_anchor=put(a,'47905',30,-48,70,'black',spin(UP,90))
    tail=Assembly('Striped tail')
    root=tail.add('3004',color=GRAY)
    prev=root
    for c in ('black',GRAY,'black',GRAY):
        prev=tail.attach('3004',to=prev.stud[0],by=('hole',0),orient=ID,color=c)
    tail.attach('3040b',to=prev.stud[0],by=('hole',0),orient=spin(UP,90),color='black')
    a.attach(tail,to=tail_anchor.open[0],by=root.hole[0],
             orient=spin((0,0,1),90) @ spin(UP,90))
    return a

def bin_model():
    a=Assembly('Overturned rubbish bin')
    # Build from the closed end toward the open mouth. The studs face
    # outward on the bottom, leaving the hollow side walls uninterrupted.
    inverted=spin((1,0,0),180)
    floors=[]
    for z in (-20,20):
        floors.append(put(a,'3001',0,24,z,DARK,inverted))
    for z in (-30,30):
        for y in (0,-24):
            put(a,'3010',0,y,z,GRAY,inverted)
    for x in (-30,30):
        put(a,'3245c',x,0,0,GRAY,inverted @ spin(UP,90))
    for angle,x,z in [(0,10,-10),(90,10,10),(180,-10,10),(270,-10,-10)]:
        put(a,'85080',x,-48,-z,GRAY,inverted @ spin(UP,angle))
    a.attach('14769',to=floors[1].stud.near((-10,24,10)),
             by=('hole',0),orient=inverted,color=DARK)
    return a

def fish():
    a=Assembly('Spilled fish')
    # Flat blue fish with pointed head, paired tail fins and a white eye.
    base=put(a,'3020',0,-8,0,'medium azure')
    put(a,'3045',-10,-32,-10,'medium azure',spin(UP,90))
    put(a,'3040b',30,-32,10,'medium azure',spin(UP,90))
    put(a,'3040b',-30,-32,-10,'medium azure',spin(UP,-90))
    put(a,'3040b',-30,-32,10,'medium azure',spin(UP,-90))
    a.attach('98138p07',to=base.stud[6],by=('tube',0),color='white')
    return a

def build():
    scene=Assembly('Midnight Snack')
    put(scene,'91405',c='bright green')
    # A strip of pavement and small earthy patches break up the green base.
    for x in (-60,-20):
        put(scene,'3034',x,-8,-80,GRAY,spin(UP,90))
    for z in (-140,-100,-60,-20):
        put(scene,'87079',-40,-16,z)
    for x in (-60,-20):
        put(scene,'3021',x,-8,70,'green',spin(UP,90))
    scene.add(raccoon(),pose=move(-40,-8,20))
    scene.add(bin_model(),pose=move(-40,-56,-80)@spin((1,0,0),-90))
    # The detached circular lid has a raised central grip.
    lid=put(scene,'87081',100,-24,-60,'black')
    scene.attach('14769',to=lid.stud[3],by=('hole',0),orient=ID,color=DARK)
    # Wood fence: log-textured uprights, two rails, and solid caps.
    for x in (-120,0,120):
        for y in (-24,-56,-80):
            put(scene,'30136' if x else '3004',x,y,130,
                'dark orange' if x else 'medium nougat')
    for x in (-60,60):
        put(scene,'3795',x,-32,140,'reddish brown')
        put(scene,'3010',x,-56,130,'reddish brown')
        put(scene,'3009',x,-104,130,'dark orange')
    for x in (-130,130):
        put(scene,'3040b',x,-128,130,'reddish brown',
            spin(UP,90 if x < 0 else 270))
    scene.add(fish(),pose=move(60,0,-120))
    for x,z in [(120,40),(120,-140),(-120,-80),(-120,40)]:
        put(scene,'3068b',x,-8,z,'dark tan')
    for x,z in [(-130,90),(130,90),(-130,-130)]:
        put(scene,'4727',x,-24,z,'bright green')
    return scene

if __name__ == '__main__':
    model=build()
    check(model)
    folder=Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model,folder / 'preview.png',az=30,el=32)

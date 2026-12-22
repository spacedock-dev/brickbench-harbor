from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

GRAY = 'light bluish gray'

def build():
    """Build the circus wagon, its peeking elephant, and the railway display."""
    m = Assembly('The Marigold Circus - elephant wagon')
    def put(stem, c, x, y, z, rot=ID):
        return m.add(stem, color=c, pose=move(x,y,z) @ rot)
    put('3028','bright green',0,0,0)
    # Two axle units carry the wagon's four wheels.
    for x in (-70,70):
        put('3002','black',x,8,0)
        axle=put('2926','black',x,32,0,spin(UP,90))
        for i in range(2):
            rim=m.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='yellow')
            m.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    # Red plinth and sunny yellow corner posts.
    for z in (-50,50):
        put('3001','red',-40,-24,z-10 if z>0 else z+10)
        for x in (20,60,100):
            put('3004','red',x,-24,z)
        for x in (-100,100):
            for y in (-48,-72,-96):
                put('3004','bright light yellow' if x<0 else 'orange',x,y,z)
        put('3004','bright light yellow',-100,-24,z)
        put('60598','red',-40,-96,z-10 if z>0 else z+10)
        # White spindle panels provide airy circus-car sides.
        put('15332','white',40,-72,z)
        for x in (20,60):
            put('2877','white',x,-96,z, ID if z<0 else spin(UP,180))
        for x in (-60,20):
            put('3010','orange',x,-120,z)
        put('3004','orange',80,-120,z)
    # Closed rear; the opposite end is deliberately wide open.
    for y in (-24,-48,-72,-96):
        put('3001','red',-100,y,0,spin(UP,90))
    for x in (-110,110):
        put('3009','red',x,-120,0,spin(UP,90))
    # Removable roof. Wide candy stripes continue across both pitches.
    for x in (-110,110):
        put('3710','orange',x,-128,0,spin(UP,90))
    put('3029','dark bluish gray',0,-136,0)
    for i,x in enumerate((-120,-40,40,120)):
        c='yellow' if i%2==0 else 'magenta'
        put('3037',c,x,-160,-30)
        put('3037',c,x,-160,30,spin(UP,180))
        put('3001','yellow',x,-160,0)
    # The elephant's neck and broad ears are anchored on the deck.
    for y in (-24,-48):
        put('3001','dark bluish gray',120,y,0)
    put('3034',GRAY,140,-56,0,spin(UP,90))
    put('3001',GRAY,180,-80,0)
    put('3001',GRAY,160,-104,0)
    for z in (-40,40):
        put('3004',GRAY,130,-80,z,spin(UP,90))
        ear=put('47905','red',130,-104,-50 if z<0 else 50)
        spacer=m.attach('3005',to=ear.open[0 if z<0 else 1],by=('hole',0),color=GRAY)
        ear_face=m.attach('11212',to=spacer.stud[0],by=('hole',4),yaw=45,color='dark bluish gray')
        m.attach('15397',to=ear_face.stud[4],by=('hole',2),color='medium lavender')
    for z in (-30,30):
        put('3010',GRAY,180,-80,z)
        put('3005',GRAY,190,-104,z)
        eye_mount=put('47905','black',210,-104,z)
        m.attach('98138p07',to=eye_mount.open[0 if z<0 else 1],by=('tube',0),color='white')
    # Four quarter-round bricks form the rounded forehead.
    for x,z,angle in ((190,-10,0),(150,-30,90),(170,10,180),(210,30,270)):
        put('85080',GRAY,x,-128,z,spin(UP,angle))
    face=put('99206',GRAY,230,-96,0,spin(UP,90))
    # A connected SNOT trunk, curling upward at the tip.
    trunkrot=spin(UP,90) @ spin((1,0,0),90)
    root=m.attach('3004',to=face.open[0],by=('hole',0),orient=trunkrot,color=GRAY)
    tips=[]
    for i in range(2):
        elbow=m.attach('47905',to=root.stud[i],by=('hole',0),orient=trunkrot,color='black')
        upstud=max(elbow.open,key=lambda c:c.axis[1])
        tips.append(m.attach('3004',to=upstud,by=('hole',0),orient=ID,color=GRAY))
    m.attach('14769',to=tips[0].stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    # Short length of railway: silver running surfaces on black sleepers.
    for x in (-60,60):
        put('2456','black',x,70,0,spin(UP,90))
    for z in (-40,40):
        for x in (10,110):
            put('3002','black',x,70,z)
        for x in (-40,40):
            put('87079',GRAY,x,62,z)
        put('2431',GRAY,120,62,-50 if z<0 else 50)
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(str(output_dir / 'model.mpd'))
    view(model, str(output_dir / 'preview.png'), az=35, el=22)

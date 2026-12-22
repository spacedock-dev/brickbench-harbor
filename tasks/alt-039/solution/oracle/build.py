"""The Blue-Hat Archivist: a brick-built wizard's study."""
from brickagent import Assembly, ID, UP, move, spin, check, view

FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)

def put(a, stem, color, x, y, z, rot=ID):
    return a.add(stem, color=color, pose=move(x,y,z) @ rot)

def wizard():
    a=Assembly('Blue-hat wizard in wooden chair')
    # The chair's side runners, seat and tall back.
    for x in (-50,50):
        for y in (-24,-48):
            put(a,'3003','medium nougat',x-10 if x>0 else x+10,y,20)
    for x in (-30,30):
        put(a,'3002','reddish brown',x,-72,0)
    put(a,'3001','dark tan',0,-72,40)
    for y in (-96,-120):
        put(a,'3010','reddish brown',0,y,30)
    put(a,'3001','dark tan',0,-144,40)
    # Bent knees and low black slippers make the seated pose explicit.
    for x in (-10,10):
        for y in (-48,-72,-96):
            put(a,'3004','dark blue',x,y,-40,TURN)
        put(a,'3040b','black',x,-24,-30)
    for y in (-96,-120,-144):
        put(a,'3001','blue',0,y,0)
    # Sleeves on either side of the torso, rising from the seat.
    for x in (-50,50):
        for y in (-96,-120):
            put(a,'3004','dark blue',x,y,0,TURN)
        put(a,'3040b','medium azure',x,-144,10)
    # Two-layer face, with real front-facing eye tiles and a long tapered beard.
    for y in (-168,-192):
        face=put(a,'30414','tan',0,y,-10)
        for x in (-20,20):
            put(a,'3004','tan',x,y,10)
        if y==-192:
            for i in (0,3):
                a.attach('98138p07',to=face.open[i],by=('tube',0),orient=FRONT,color='white')
            a.attach('3023b',to=face.open[1],by=('hole',0),orient=FRONT,color='tan')
        else:
            for i in (1,2):
                beard=a.attach('60481a',to=face.open[i],by=('hole',2),orient=FRONT,color='white')
                if i==1:
                    a.attach('3069b',to=beard.stud[0],by=('hole',0),orient=FRONT,color='white')
            for i in (0,3):
                a.attach('3040b',to=face.open[i],by=('hole',1),orient=FRONT,color='white')
    # Two opposing slopes gather into a cone above the broad blue brim.
    put(a,'3031','blue',0,-200,0)
    put(a,'3039','blue',-10,-224,0,spin(UP,-90))
    put(a,'3039','blue',10,-224,0,spin(UP,90))
    put(a,'3942c','blue',0,-272,0)
    return a

def desk():
    a=Assembly('Carved desk and open spellbook')
    for z in (-120,-60):
        put(a,'3034','light bluish gray',0,0,z)
    for x in (-50,50):
        for z in (-110,-50):
            for y in (-24,-48):
                put(a,'3005','medium nougat',x,y,z)
            xx=x-10 if x>0 else x+10
            put(a,'3003','medium nougat',xx,-72,z+10 if z==-110 else z-10)
            if z==-110:
                put(a,'30136','dark orange',xx,-96,z)
            else:
                put(a,'3004','medium nougat',xx,-96,z)
    for z in (-100,-60):
        put(a,'3795','reddish brown',0,-104,z)
    put(a,'6215','white',-40,-128,-100)
    put(a,'6215','white',40,-128,-100,spin(UP,180))
    for x in (-40,40):
        put(a,'3069b','white',x,-136,-110)
    # A small candle lights the manuscript without obscuring its pages.
    candle_base=put(a,'6141','reddish brown',30,-112,-70)
    candle=a.attach('3005',to=candle_base.stud[0],by=('hole',0),orient=ID,color='white')
    a.attach('59900',to=candle.stud[0],by=('tube',0),orient=ID,color='trans orange')
    for x in (-50,50):
        put(a,'3023b','tan',x,-112,-60,TURN)
        put(a,'3004','medium azure',x,-136,-40,TURN)
    return a

def bookcase():
    a=Assembly('Oak bookcase with watchful owl')
    for z in (-10,10):
        put(a,'3009','dark orange',0,-24,z)
    for x in (-50,50):
        for y in (-48,-72,-96):
            put(a,'30136','dark orange',x,y,0,TURN)
        for y in (-120,-144,-168):
            put(a,'3004','medium nougat',x,y,0,TURN)
    for z in (-10,10):
        put(a,'3010','reddish brown',0,-120,z)
    for x in (-30,30):
        put(a,'3002','reddish brown',x,-192,0)
    # Different heights and colors distinguish individual volumes.
    for x,c,h in [(-30,'dark red',3),(-10,'dark green',2),(10,'dark azure',3),(30,'bright light yellow',2)]:
        for j in range(h):
            put(a,'3004',c,x,-48-24*j,0,TURN)
    for x,c in [(-30,'dark green'),(-10,'red'),(10,'dark azure'),(30,'bright light yellow')]:
        for y in ((-144,) if x==30 else (-144,-168)):
            put(a,'3004',c,x,y,0,TURN)
    put(a,'3023b','tan',30,-152,0,TURN)
    put(a,'3023b','orange',30,-160,0,TURN)
    put(a,'3023b','dark azure',-10,-80,0,TURN)
    put(a,'3023b','orange',30,-80,0,TURN)
    # Tawny owl with a small centered beak and widely spaced round eyes.
    ox=10
    for z in (-10,10):
        put(a,'3622','tan',ox,-216,z)
    for x in (-40,40):
        put(a,'3040b','medium nougat',ox+x,-216,10)
    for x in (-20,20):
        put(a,'3005','white',ox+x,-240,-10)
    beak=put(a,'47905','black',ox,-240,-10)
    a.attach('54200',to=beak.open[0],by=('hole',0),orient=FRONT,color='red')
    for x in (-20,0,20):
        face=put(a,'47905','black',ox+x,-264,-10)
        if x:
            a.attach('98138p07',to=face.open[0],by=('tube',0),orient=FRONT,color='white')
    for x in (-20,20):
        put(a,'3040b','tan',ox+x,-288,10)
    return a

def build():
    a=Assembly('The Blue-Hat Archivist')
    put(a,'3029','dark bluish gray',0,0,0)
    a.add(wizard(),pose=move(-60,0,0))
    a.add(desk(),pose=move(-60,0,0))
    a.add(bookcase(),pose=move(60,0,0))
    return a

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=25,el=20)

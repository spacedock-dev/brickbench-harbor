from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

X=(1,0,0)


def barrel():
    b=Assembly('Overturned barrel')
    for y in (0,-72):
        for z in (-10,10):
            b.add('30136', color='black', pose=move(0,y,z))
    for x in (-10,10):
        for z in (-10,10):
            b.add('3062b', color='dark orange', pose=move(x,-24,z))
    for x in (-10,10):
        b.add('3062b', color='reddish brown', pose=move(x,-48,10))
        b.add('3005', color='medium nougat', pose=move(x,-48,-10))
    b.add('3068b', color='dark tan', pose=move(0,-80,0))
    return b


def bucket():
    b=Assembly('Open pail')
    # Four rounded corners leave a genuine, two-stud-wide open interior.
    for a in (0,90,180,270):
        r=spin(UP,a)
        b.add('85080', color='light bluish gray', pose=r @ move(10,0,-10))
    b.add('3031', color='blue', pose=move(0,24,0))
    # Two uprights and a crosspiece form the carrying handle.
    for x in (-30,30):
        for y in (-24,-48):
            b.add('3005', color='light bluish gray', pose=move(x,y,-10))
    b.add('3004', color='light bluish gray', pose=move(0,-48,-10))
    b.add('2431', color='light bluish gray', pose=move(0,-64,-10))
    return b


def pirate():
    p=Assembly('Captain taking on water')
    def put(stem,c,x,y,z=0,r=ID):
        return p.add(stem,color=c,pose=move(x,y,z) @ r)
    for x in (-30,30):
        put('3002','black',x,-24)
        for y in (-48,-72): put('3004','dark blue',x,y,r=spin(UP,90))
    put('2456','black',0,-96)
    put('3001','red',0,-120)
    for x in (-20,20):
        put('3004','white',x,-144,-10)
        put('3004','red',x,-144,10)
    put('3001','red',0,-168)
    mouth=put('30414','tan',0,-192,-10)
    face=put('30414','tan',0,-216,-10)
    for x in (-20,20):
        for y in (-192,-216): put('3004','tan',x,y,10)
    p.attach('3069b',to=mouth.open[1],by=('hole',0),orient=spin(X,90),color='white')
    p.attach('98138p07',to=face.open[0],by=('tube',0),orient=spin(X,90),color='white')
    p.attach('85984',to=face.open[2],by=('hole',0),orient=spin(X,90),color='black')
    p.attach('6141',to=face.open[1],by=('tube',0),orient=spin(X,90),color='reddish brown')
    for i in (0,3):
        p.attach('6141',to=mouth.open[i],by=('tube',0),orient=spin(X,90),color='reddish brown')
    # A black brim and upturned ends make an oversized pirate bicorne.
    put('2456','black',0,-240)
    for z in (-10,10): put('3004','black',0,-264,z)
    put('85984','black',0,-264,-10)
    for x,r in ((-50,spin(UP,-90)),(50,spin(UP,90))):
        for z in (-10,10): put('3040b','black',x,-264,z,r)
    # Arms grow from the striped shirt; the right hand grips the pail handle.
    for x in (-50,50):
        put('3004','red',x,-168,0,r=spin(UP,90))
        put('3004','white',x,-144,0,r=spin(UP,90))
    put('3003','yellow',-60,-120)
    put('3003','yellow',60,-120)
    # The hand and handle are linked by a plate across their stud rows.
    pail=bucket()
    p.add(pail,pose=move(120,-72,0))
    put('3710','tan',100,-128,-10)
    return p


def build():
    m=Assembly('Bail Out!')
    def put(stem,c,x,y,z=0,r=ID):
        return m.add(stem,color=c,pose=move(x,y,z) @ r)
    put('3029','dark bluish gray',0,0)
    for z in (-60,60): put('3034','light bluish gray',0,0,z)
    for x in (-160,160): put('3031','blue',x,0)
    # Four straps beneath the keel lock the three floor strips together.
    for x,c in ((-70,'blue'),(70,'orange')):
        for z in (-40,40): put('3710',c,x,8,z,spin(UP,90))
    # Staggered deck plates bind the long keel to the bow and stern.
    put('3020','tan',-120,-8,20)
    for x in (-20,100): put('3795','reddish brown',x,-8,20)
    put('3020','medium azure',-120,-8,-20)
    put('3022','tan',-60,-8,-20)
    for x in (0,80): put('3020','medium azure',x,-8,-20)
    for x in (130,150): put('3023b','tan',x,-8,-20,spin(UP,90))
    # Outer strakes: the missing near-side plank is the hull breach.
    for z in (-70,70):
        for x in (-60,-20,20,60):
            if z==-70 and x==20: continue
            put('30136','dark orange',x,-24,z)
    for x in (-40,40): put('3010','reddish brown',x,-48,70)
    put('3010','reddish brown',-40,-48,-70)
    put('3004','medium nougat',60,-48,-70)
    put('3009','dark orange',0,-72,-70)
    put('3009','dark orange',0,-72,70)
    for x in (-70,70):
        for z in (-70,70): put('3005','medium nougat',x,-72,z)
    # Step the hull down from eight studs amidships to four at each end.
    for x in (-100,100):
        for z in (-50,50):
            put('3660b','reddish brown',x,-32,30 if z>0 else -30,spin(UP,180) if z>0 else ID)
            put('3004','medium nougat',x,-56,z)
    for x in (-180,180):
        for z in (-20,20): put('3003','dark tan',x,-24,z)
    # Raised end rails leave the little craft open, without adding a mast.
    for x in (-160,160):
        for z in (-30,30): put('3622','tan',170 if x>0 else -170,-48,z)
        transom=put('3004','medium nougat',190 if x>0 else -190,-48,0,spin(UP,90))
        if x<0:
            for stud in transom.stud:
                m.attach('50950',to=stud,by=('hole',3),orient=spin(UP,90),color='tan')
    for x in (-130,130):
        for z in (-10,10): put('3040b','tan',x,-32,z,spin(UP,180) if z>0 else ID)
    # Blue water spreads through the breached side onto the deck.
    put('3068b','dark tan',-60,-16,-20)
    for x in (-40,40): put('3710','blue',x,-8,-50)
    for x in (0,40): put('3023b','dark azure',x,-16,-30)
    # The captain stands on the deck; his barrel has rolled onto its side.
    m.add(pirate(),pose=move(20,-8,0))
    m.add(barrel(),pose=move(-60,-36,28) @ spin(X,90))
    return m


if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=30,el=32)

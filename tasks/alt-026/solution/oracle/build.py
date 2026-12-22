"""Piggy Express — a pink pig leaning out of a gray minecart."""
from pathlib import Path

from brickagent import Assembly, ID, UP, spin, check, view

GRAY = 'light bluish gray'
DARK = 'dark bluish gray'
PINK = 'bright pink'

def build():
    model = Assembly('Piggy Express')
    cart = Assembly('Gray minecart')
    base = cart.add('3029', color=DARK)
    # Two transverse wheel axles beneath the long chassis.
    for x in (-50, 50):
        spacer = cart.attach('3002', to=base.hole.near((x-20,8,-10)), by=('stud',0), orient=ID, color='black')
        mount = cart.attach('2926', to=spacer.hole.near((x,32,-10)), by=('open',1), orient=spin(UP,90), color='black')
        for i in (0,1):
            rim = cart.attach('6014b', to=mount.hinge[i], by=('hinge',0), color='yellow')
            cart.attach('87697', to=rim.fixed[0], by=('fixed',0), color='black')
    floors=[]
    for z in (-40,40):
        floors.append(cart.attach('3034', to=base.stud.near((-70,0,z/abs(z)*30)), by=('hole',0 if z>0 else 1), orient=ID, color=GRAY))
    sides=[]
    for z,floor in zip((-50,50),floors):
        row=[]
        for x in (-60,-20,20,60):
            row.append(cart.attach('3245c', to=floor.stud.near((x-10,-8,z)), by=('hole',0), orient=ID, color=GRAY))
        sides.append(row)
    ends=[]
    for x in (-70,70):
        endfloor=cart.attach('3023b',to=base.stud.near((x,0,-10)),by=('hole',0),orient=spin(UP,90),color='tan')
        lower=cart.attach('3010', to=endfloor.stud[0], by=('hole',1), orient=spin(UP,90), color=GRAY)
        upper=cart.attach('3010', to=lower.stud[0], by=('hole',0), orient=spin(UP,90), color=GRAY)
        ends.append(upper)
    # Cap the side rails, leaving the front studs for the pig's forelegs.
    for z,row in zip((-40,40),sides):
        for j in range(2):
            cart.attach('87079', to=row[2*j].stud[0], by=('hole',1 if z<0 else 0), orient=ID, color=GRAY)
    cart.attach('2431', to=ends[1].stud[0], by=('hole',0), orient=spin(UP,90), color=GRAY)
    # Dark buffers on the exposed front and rear chassis platforms.
    for x in (-100,100):
        cart.attach('3004',to=base.stud.near((x-10,0,-30)),by=('hole',0),orient=ID,color=DARK)
        cart.attach('3004',to=base.stud.near((x-10,0,30)),by=('hole',0),orient=ID,color=DARK)
    placed= model.add(cart)
    legs=[]
    for z in (-30,30):
        leg=model.attach('3010', to=placed.connector(ends[0].stud.near((-70,-48,z))), by=('hole',1), orient=ID, color=PINK)
        legs.append(leg)
    # Hidden seat raises the pig's rump to the upper edge of the cart.
    seat=model.attach('3001',to=placed.connector(base.stud.near((-10,0,-10))),by=('hole',0),orient=ID,color=DARK)
    seat2=model.attach('3001',to=seat.stud[0],by=('hole',0),orient=ID,color=DARK)
    body=[]
    for z in (-20,20):
        body.append(model.attach('3001',to=seat2.stud.near((-10,-48,z/abs(z)*10)),by=('hole',0 if z>0 else 1),orient=ID,color=PINK))
    for b in body:
        model.attach('3001',to=b.stud[0],by=('hole',0),orient=ID,color=PINK)
    # Head supports: a pair of concealed SNOT strips and pink cheek blocks.
    strips=[]
    rear=[]
    for level in range(2):
        if level==0:
            strip=model.attach('30414',to=legs[0].stud.near((-70,-72,-30)),by=('hole',3),orient=spin(UP,-90),color='tan')
        else:
            strip=model.attach('30414',to=strips[-1].stud[0],by=('hole',0),orient=spin(UP,-90),color='tan')
        strips.append(strip)
        row=[]
        for z in (-20,20):
            if level==0:
                p=model.attach('3003',to=legs[0 if z<0 else 1].stud.near((-50,-72,z/abs(z)*30)),by=('hole',0 if z<0 else 1),orient=ID,color=PINK)
            else:
                p=model.attach('3003',to=rear[0 if z<0 else 1].stud[0],by=('hole',0),orient=ID,color=PINK)
            row.append(p)
        rear=row
    # A six-stud-wide crown allows pink cheeks to conceal the SNOT cores.
    caps=[]
    for z in (-40,0,40):
        cap=model.attach('3003',to=rear[0 if z<=0 else 1].stud.near((-50,-128,-30 if z<0 else 10 if z==0 else 30)),by=('hole',3 if z<0 else 2),orient=ID,color=PINK)
        caps.append(cap)
    model.attach('3010',to=rear[0].stud.near((-30,-128,-30)),by=('hole',0),orient=spin(UP,90),color=PINK)
    for cap,z in ((caps[0],-50),(caps[2],50)):
        cover=model.attach('3004',to=cap.hole.near((-70,-128,z)),by=('stud',0),orient=ID,color=PINK)
        model.attach('3004',to=cover.hole[0],by=('stud',0),orient=ID,color=PINK)
        model.attach('54200',to=cap.stud.near((-50,-152,z)),by=('hole',0),orient=spin(UP,0 if z<0 else 180),color='dark pink')
    for leg in legs:
        model.attach('47905',to=leg.hole[0],by=('stud',0),orient=ID,color='black')
    # Forward-facing eyes on pink cheeks.
    for i in (0,3):
        cheek=model.attach('3005',to=strips[1].open[i],by=('hole',0),color=PINK)
        model.attach('98138p07',to=cheek.stud[0],by=('tube',0),yaw=180,color='white')
    model.attach('3004',to=strips[1].open[1],by=('hole',0),color=PINK)
    for i in (0,3):
        model.attach('3005',to=strips[0].open[i],by=('hole',0),color=PINK)
    snout=model.attach('3003',to=strips[0].open[1],by=('hole',1),color='dark pink')
    for i in (1,3):
        nostril=model.attach('33291',to=snout.stud[i],by=('tube',0),yaw=45,color='dark pink')
        model.attach('6141',to=nostril.open[0],by=('tube',0),color=DARK)
    return model

if __name__ == '__main__':
    model = build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=225, el=25)

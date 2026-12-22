"""A display-scale, weather-beaten pirate fox animatronic."""
from brickagent import Assembly, ID, UP, at, move, spin, check, view, parts

RED = 'red'
DARK = 'dark red'
METAL = 'light bluish gray'
IRON = 'dark bluish gray'
FRONT = spin((1,0,0), 90)

def put(a, stem, x=0, h=0, z=0, c=RED, r=ID):
    return a.add(stem, pose=move(x,-h,z) @ r, color=c)

def face(a, holder, stem, c, by=('hole',0), r=FRONT):
    return a.attach(stem, to=holder.open[0], by=by, orient=r, color=c)

def leg(label, side):
    a=Assembly(label)
    # Wide steel sole, a rounded heel and three segmented toes.
    put(a,'3032',h=0,z=-20,c=IRON,r=spin(UP,90))
    put(a,'3001',h=24,z=0,c=METAL,r=spin(UP,90))
    for x in (-20,20):
        put(a,'3039',x=x,h=24,z=-50,c=METAL)

    for x in (-30,-10,10,30):
        put(a,'54200',x=x,h=24,z=-50,c='flat silver')
    put(a,'3003',h=48,z=20,c=IRON)
    put(a,'3003',h=72,z=20,c=RED)
    put(a,'3003',h=96,z=20,c=DARK)
    put(a,'3941',h=120,z=20,c=METAL)
    # Broken knee shell exposes the silver pivot and radiator.
    for x in (-10,10):
        s=put(a,'87087',x=x,h=144,z=10,c=IRON)
        if x==-10: face(a,s,'2412b',METAL)
    put(a,'3004',h=144,z=30,c=METAL)
    put(a,'3003',h=168,z=20,c=RED)
    put(a,'3003',h=192,z=20,c=RED)
    put(a,'3003',h=216,z=20,c=DARK)
    for h in (240,264):
        put(a,'3002',x=-side*10,h=h,z=20,c='reddish brown')
    # Asymmetric dangling scraps below the shorts' hem.
    return a

def arm(label, hook=False):
    a=Assembly(label)
    wrist=None
    for h,c in [(272,IRON),(296,RED),(320,IRON),(344,RED),(368,RED),(392,RED)]:
        put(a,'3004',h=h,z=10,c=c)
        for x in (-10,10):
            s=put(a,'87087',x=x,h=h,z=-10,c=c)
            if x==-10:
                if h==272: wrist=s
                if h in (296,320,368): face(a,s,'2412b',METAL if h==320 else c)
    if hook:
        mount=face(a,wrist,'32064',IRON)
        a.attach('32551',to=mount.cross[0],by=('axle',0),orient=ID,color='flat silver')
    else:
        put(a,'3003',h=248,c=DARK)
        put(a,'3022',h=224,c=IRON)
        for x in (-10,10):
            finger=put(a,'87087',x=x,h=216,z=-10,c=RED)
            face(a,finger,'49668',METAL)
    return a

def head():
    a=Assembly('crooked fox head')
    put(a,'3035',h=432,c=DARK)
    # Cheeks widen above an inset lower face.
    for x in (-60,60):
        put(a,'3660',x=x,h=456,z=-10,c=RED)
        put(a,'3003',x=x,h=456,z=20,c=RED)
    put(a,'3001',h=456,z=20,c=RED)
    # Long lower jaw, separated visibly from the upper jaw.
    put(a,'3020',h=440,z=-60,c='dark tan',r=spin(UP,90))
    put(a,'3020',h=448,z=-60,c='dark tan',r=spin(UP,90))
    for x in (-10,10):
        for z in (-70,-50):
            put(a,'54200',x=x,h=448,z=z,c='white')
    # Black mouth depth, far behind the teeth.
    put(a,'3001',h=480,z=0,c='black')
    put(a,'3010',h=480,z=30,c=RED)
    put(a,'3710',h=488,z=30,c=RED)
    for x in (-60,60):
        put(a,'3003',x=x,h=480,z=20,c=RED)
        put(a,'3004',x=x,h=480,z=-10,c=RED)
        for col in (x-10,x+10):
            fur=put(a,'87087',x=col,h=480,z=-30,c=RED)
            face(a,fur,'49668',RED if col!=70 else DARK)
    # Upper muzzle uses an extended tan deck and red bridge.
    put(a,'3020',h=488,c=RED)
    put(a,'3022',h=488,z=-40,c='dark tan')
    for x in (-60,60): put(a,'3022',x=x,h=488,z=-20,c=RED)
    put(a,'3021',h=488,z=-90,c='dark tan',r=spin(UP,90))
    for x in (-10,10):
        r=spin(UP,-90 if x<0 else 90)
        for z in (-50,-70):
            tooth=put(a,'87087',x=x,h=512,z=z,c='dark tan',r=r)
            a.attach('49668',to=tooth.open[0],by=('hole',0),orient=r @ FRONT,color='white')

    put(a,'3022',h=520,z=-60,c='dark tan')
    put(a,'15068',h=520,z=-60,c='dark tan')
    # A rounded black nose crowns the end of the long muzzle.
    put(a,'3003',h=512,z=-100,c='black')
    put(a,'15068',h=512,z=-100,c='black')
    # The brow and rear skull.
    for x in (-60,60):
        put(a,'3001',x=x,h=512,z=0,c=RED,r=spin(UP,90))
    put(a,'3001',h=512,z=20,c=RED)
    put(a,'3001',h=512,z=-20,c=RED)
    put(a,'3010',h=536,z=10,c=RED)
    put(a,'3010',h=536,z=30,c='black')
    for x in (-60,60):
        for z in (-10,10,30):
            put(a,'3004',x=x,h=536,z=z,c='black' if (x==60 or z==30) else RED)
    # Eye fixtures: a bright amber eye, and a broad round pirate patch.
    for x in (-70,-50,-30,-10,10,30,50,70):
        holder=put(a,'87087' if abs(x)==50 else '3005',x=x,h=536,z=-30,c=RED)
        if x==-50:
            socket=face(a,holder,'4032a',IRON,by=('tube',0))
            eye=a.attach('18674',to=socket.stud[0],by=('hole',0),orient=FRONT,color='yellow')
            a.attach('98138',to=eye.open[0],by=('tube',0),orient=FRONT,color='black')
        if x==50: face(a,holder,'14769','black',by=('tube',0))
    put(a,'3010',h=536,z=-10,c=RED)
    # Angular forehead and brow ridges.
    put(a,'3035',h=544,c=RED)
    for x in (-60,-20,20,60):
        put(a,'3039',x=x,h=568,z=10,c=DARK if x==60 else RED)
    # Asymmetrical ears: pointed intact ear and a snapped-off metal stump.
    put(a,'3003',x=-60,h=592,z=20,c=RED)
    put(a,'3004',x=-60,h=616,z=30,c=RED)
    put(a,'3043',x=-60,h=640,z=20,c=RED,r=spin(UP,90))
    for x in (-70,-50):
        s=put(a,'87087',x=x,h=616,z=10,c=RED)
        face(a,s,'49668','dark tan',r=FRONT @ spin(UP,180))
    put(a,'3003',x=60,h=592,z=20,c=IRON)
    put(a,'3004',x=60,h=616,z=30,c=IRON)
    put(a,'54200',x=50,h=592,z=10,c=RED)
    put(a,'54200',x=70,h=592,z=10,c=DARK)
    return a

def build():
    a=Assembly('The Rusty Corsair - fox animatronic')
    a.add(leg('left leg and steel foot',-1),pose=move(-60,0,0))
    a.add(leg('right leg and steel foot',1),pose=move(60,0,0))
    # Shorts and a continuous hip deck join the two separated legs.
    put(a,'3035',h=272,z=0,c='reddish brown')
    for x in (-40,40):
        put(a,'3001',x=x,h=296,z=20,c='reddish brown')
        put(a,'3010',x=x,h=296,z=-10,c='reddish brown')
    for x in (-70,-50,-30,-10,10,30,50,70):
        hem=put(a,'87087',x=x,h=296,z=-30,c='reddish brown')
        face(a,hem,'49668' if x in (-70,-30,10,70) else '54200','reddish brown')
    # Irregular torn fur frames three rows of exposed mechanical ribs.
    for h in (320,344,368):
        for x in (-60,60):
            put(a,'3004',x=x,h=h,z=-10,c=RED)
            for col in (x-10,x+10):
                armor=put(a,'87087',x=col,h=h,z=-30,c=RED)
                face(a,armor,'54200',DARK if (col==70 and h==344) else RED, r=FRONT @ spin(UP,180 if col<0 else 0))
        for x in (-40,40):
            put(a,'3001',x=x,h=h,z=20,c=RED)
        put(a,'3010',h=h,z=-10,c=IRON)
        for x in (-30,-10,10,30):
            s=put(a,'87087',x=x,h=h,z=-30,c=IRON)
            if h==368 and x in (-30,-10):
                face(a,s,'54200',RED)
            elif h==320 and x in (10,30):
                face(a,s,'54200',DARK if x==30 else RED,r=FRONT @ spin(UP,180))
            elif x in (-30,10):
                face(a,s,'2412b',METAL)
    for x in (-40,40):
        for z in (-20,20):
            put(a,'3001',x=x,h=392,z=z,c=RED)
    # Arms hang from a continuous, overlapped shoulder bridge.
    a.add(arm('right arm with pirate hook',True),pose=move(120,0,0))
    a.add(arm('left arm and claw',False),pose=move(-120,0,0))
    put(a,'2445',h=400,z=-20,c=DARK)
    put(a,'2445',h=400,z=20,c=DARK)
    # Fill the half-stud offset at each shoulder with strong caps.
    for x in (-120,120):
        put(a,'15068',x=x,h=400,c=RED)
    for x in (-80,-40,40,80): put(a,'15068',x=x,h=400,c=RED)
    for x in (-40,40):
        for z in (-30,30): put(a,'2431',x=x,h=408,z=z,c=DARK)
    put(a,'3941',h=424,c=IRON)
    a.add(head())
    return a

if __name__ == '__main__':
    model=build()
    check(model)
    from pathlib import Path
    out=Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model,out / 'preview.png',az=25,el=15)
    view(model,out / 'front.png',az=0,el=8)
    view(model,out / 'back.png',az=205,el=18)

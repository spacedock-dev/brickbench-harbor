"""Hacienda: The Midnight Challenge — a modular LEGO courtyard diorama."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view
from pathlib import Path
import random

class Builder:
    """Seat horizontal elements on the exact connector grid, including spanning plates."""
    def __init__(self, model):
        self.model=model
        self.seats={}
    def put(self, part, x, y, z, color, turn=0):
        orient=spin(UP,turn) if turn else ID
        pose=move(x,y,z) @ orient
        match=None
        for kind in ('hole','tube'):
            for c in connectors(part,kind):
                pos=pose(c.at)
                axis=orient.dir(c.axis)
                key=tuple(round(v,5) for v in pos)
                if abs(axis[1]-1)<1e-7 and key in self.seats:
                    match=(self.seats[key],(kind,c.index))
                    break
            if match: break
        if match:
            o=self.model.attach(part,to=match[0],by=match[1],orient=orient,color=color)
        else:
            o=self.model.add(part,pose=pose,color=color)
        for kind in ('stud','open'):
            for c in getattr(o,kind):
                if abs(c.axis[1]-1)<1e-7:
                    self.seats[tuple(round(v,5) for v in c.at)]=c
        return o

def minifig(label, role):
    f=Assembly(label)
    seated=role=='rider'
    hips=f.add('36036' if role=='woman' else '3815b',color='bright pink' if role=='woman' else ('black' if seated else 'white'))
    legs=[]
    if role!='woman':
        for stem,side,yaw in [('3816c',0,270 if seated else 0),('3817c',1,90 if seated else 0)]:
            legs.append(f.attach(stem,to=hips.hinge[side],by=('hinge',0),yaw=yaw,color='black' if seated else 'white'))
    torso=f.attach('973' if seated else ('973p4z' if role=='woman' else '973p3u'),to=hips.fixed[1],by=('fixed',0),color='black' if seated else ('bright pink' if role=='woman' else 'blue'))
    hands=[]
    for stem,side,yaw in [('3818',0,220 if seated else (270 if role=='woman' else 210)),('3819',1,240 if seated else (180 if role=='woman' else 220))]:
        a=f.attach(stem,to=torso.hinge[side],by=('hinge',0),yaw=yaw,color='black' if seated else ('bright pink' if role=='woman' else 'blue'))
        hands.append(f.attach('3820',to=a.hinge[1],by=('hinge',0),color='black' if seated else 'yellow'))
    head=f.attach('3626cpd8k' if seated else ('3626cpd66' if role=='woman' else '3626bpa3'),to=torso.pin[0],by=('socket',0),yaw=-65 if seated else 0,slide=8 if seated else 0,color='light nougat' if seated else 'yellow')
    f.attach('90538' if seated else ('13251' if role=='woman' else '2545'),to=head.open[0],by=('tube',0),color='black' if role!='woman' else 'reddish brown')
    if seated:
        f.attach('93550',to=hands[0].clip[0],by=('bar',0),color='flat silver')
        # The cloth drapes from the shoulder plane around the neck, below the head.
        f.attach('50231c02',to=torso.stud[0],by=('hole',0),orient=ID,color='black')
        return f, legs[0].hole[1]
    if role=='soldier':
        f.attach('2561',to=hands[0].clip[0],by=('bar',0),flip=True,color='reddish brown')
    return f, hips.hole[0] if role=='woman' else legs[0].hole[2]

def build():
    m=Assembly('Hacienda — The Midnight Challenge')
    b=Builder(m)
    rng=random.Random(19)
    # Bonded plate courses form a 40-stud display plinth with a narrow rim.
    for x in range(-320,321,160):
        for z in range(-240,241,80):
            b.put('3035',x,0,z,'dark brown')
    for x in range(-320,321,160):
        for z in range(-240,241,80):
            b.put('3035',x,-8,z,'tan')
    # Seam-straddling plates at the building floor and paved courtyard link the base panels.
    for x in range(-360,361,80):
        for z in range(-280,281,40):
            b.put('3020',x,-16,z,'tan')
    # Courtyard paving, an ochre border, and scattered stone wear.
    for x in range(-380,381,40):
        for z in range(-260,81,40):
            if (-230<x<-10 and -200<z<0) or (abs(x)<90 and 20<z<100) or (280<abs(x)<370 and -240<z<60) or (120<=x<=280 and -180<=z<=-20):
                continue
            col='dark tan' if abs(x)==380 or z==-260 else rng.choice(['tan','tan','tan','dark tan','light bluish gray'])
            b.put('3068b',x,-24,z,col)
    ground=-16
    # Whitewashed first storey; the central gateway remains open.
    # Facade windows occupy x +/-180, courses 2..4.
    for level in range(6):
        y=ground-24*(level+1)
        for side in (-1,1):
            for x in range(90,271,20):
                xx=x*side
                if level in (1,2,3,4) and 140<=x<=220: continue
                wall=b.put('87087' if level==4 and x==90 else '3005',xx,y,110,'white' if level else 'tan')
                if level==4 and x==90:
                    turned=spin((1,0,0),90)
                    spacer=m.attach('6141',to=wall.open[0],by=('tube',0),orient=turned,color='black')
                    hook=m.attach('4081b',to=spacer.stud[0],by=('hole',0),orient=turned,color='black')
                    m.attach('37776',to=hook.clip[0],by=('bar',0),orient=ID,color='pearl gold')
        # Side returns and rear walls enclose a shallow, playable interior.
        for x in (-270,270):
            for z in range(130,231,20):
                b.put('3005',x,y,z,'white' if level else 'tan')
        for x in range(-250,251,40):
            b.put('3004',x+10,y,230,'white' if level else 'tan')
        if level<4:
            for x in (-70,70):
                b.put('3005',x,y,110,'tan')
    # Gateway arch seated on both piers, with an inset second arch giving real depth.
    b.put('3308a',0,ground-144,110,'tan')
    for x in (-70,70):
        for level in range(4): b.put('3005',x,ground-24*(level+1),130,'white')
    b.put('3308a',0,ground-144,130,'white')
    # Window frames and hinged wooden shutters.
    for x in (-180,180):
        win=b.put('3853',x,ground-120,110,'reddish brown')
        for slot,ang in [(0,20),(5,340)]:
            m.attach('3856',to=win.hinge[slot],by=('hinge',0),yaw=ang,color='dark green')
        b.put('3001',x,ground-48,100,'tan')
        
    # Bonded floor plates tie the projecting balcony into the entire hacienda.
    for x in range(-240,241,80):
        for z in (140,220): b.put('3031',x,ground-152,z,'tan')
    for x in (-40,40):
        for z in (40,80): b.put('3020',x,ground-152,z,'tan')
    for x in range(-240,241,80):
        b.put('3031',x,ground-160,220,'white')
    for x in (-120,120): b.put('3031',x,ground-160,140,'white')
    for x in (-220,220): b.put('3032',x,ground-160,140,'white')
    for x in (-40,40):
        b.put('3032',x,ground-160,80,'tan',90)
        b.put('3020',x,ground-160,160,'tan')
    upper=ground-160
    for level in range(5):
        y=upper-24*(level+1)
        for x in range(-270,271,20):
            if abs(x)<60 and (level>=3 or abs(x)<50): continue
            if level in (0,1,2,3) and (140<=abs(x)<=220):continue
            b.put('3005',x,y,110,'white')
        for x in (-270,270):
            for z in range(130,231,20): b.put('3005',x,y,z,'white')
        for x in range(-250,251,40): b.put('3004',x+10,y,230,'white')
    b.put('3307',0,upper-120,110,'white')
    for x in (-180,180):
        win=b.put('3853',x,upper-96,110,'reddish brown')
        for slot,ang in [(0,30),(5,330)]:
            m.attach('3856',to=win.hinge[slot],by=('hinge',0),yaw=ang,color='dark green')
        b.put('3001',x,upper-24,100,'tan')
        
    # Iron lattice balcony, timber top rail, and return rails.
    for x in (-40,40):
        b.put('32932',x,upper-48,30,'black')
        b.put('2431',x,upper-56,30,'black')
    for x in (-70,70):
        for z in (50,90):
            b.put('3062b',x,upper-24,z,'black')
            b.put('3062b',x,upper-48,z,'black')
        b.put('63864',x,upper-56,70,'black',90)
    # Cornice and a tiled pitched roof, individually ribbed terracotta channels.
    roof=upper-120
    for x in range(-280,281,40):
        for z in (100,140,180,220,260): b.put('3022',x,roof-8,z,'tan')
    roof-=8
    for x in range(-290,291,20):
        # Three-stud eave slopes, followed by raised courses toward the ridge.
        b.put('4286',x,roof-24,130,'dark red')
        b.put('4286',x,roof-24,230,'dark red',180)
        for z in (150,170,190,210): b.put('3005',x,roof-24,z,'dark red')
        b.put('3040b',x,roof-48,170,'red' if (x//20)%7==0 else 'dark red')
        b.put('3040b',x,roof-48,190,'dark red',180)
        # Rounded ridge cap uses two curved tiles per channel.
        b.put('3023',x,roof-56,180,'dark red',90)
        b.put('3069b',x,roof-64,180,'dark red',90)
    # Balcony spectator; bright pink skirt and gold-trimmed bodice.
    woman,foot=minifig('Isabella on the balcony','woman')
    m.attach(woman,to=b.seats[(-10.0,upper,70.0)],by=foot,orient=ID)
    # Two uniformed gate guards, separated enough to read their silhouettes.
    for x,label in [(-40,'Gate guard left'),(40,'Gate guard right')]:
        f,foot=minifig(label,'soldier')
        m.attach(f,to=b.seats[(float(x-10),ground,50.0)],by=foot,orient=ID)
    # Mounted masked rider; the horse itself is a complete LDraw animal.
    mounted=Assembly('The masked horseman')
    horse=mounted.add('4493c00',color='black')
    saddle=mounted.attach('3004',to=horse.open[0],by=('hole',0),orient=ID,color='black')
    saddle=mounted.attach('3023',to=saddle.stud[0],by=('hole',0),orient=ID,color='black')
    hero,seat=minifig('Masked rider with rapier','rider')
    mounted.attach(hero,to=saddle.stud[0],by=seat,orient=ID)
    # Free-standing hooves sit precisely on a tiled patch; the angle tells the story.
    # A tiled pad avoids burying diagonally posed hooves in base studs.
    for x in (-200,-160,-120,-80,-40):
        for z in (-180,-140,-100,-60,-20):
            b.put('3068b',x,ground-8,z,'tan' if rng.random()<.8 else 'dark tan')
    m.add(mounted,pose=move(-120,ground-8-57,-100) @ spin(UP,125))
    # Planting beds, terracotta urns and a low mission-style courtyard wall.
    for x in (-330,330):
        for z in (-170,-130,-90):
            b.put('3004',x+10,ground-24,z,'tan')
        for xx in (x,x+20): b.put('6636',xx,ground-32,-120,'reddish brown',90)
        for z in (-210,10):
            pot=b.put('3062b',x,ground-24,z,'dark orange')
            m.attach('3741ac04',to=pot.open[0],by=('tube',0),color='green')
    # A tiled stone fountain balances the foreground without covering the gate.
    b.put('3958',200,ground-8,-100,'dark tan')
    for z in (-150,-50):
        b.put('3009',200,ground-32,z,'tan')
        b.put('6636',200,ground-40,z,'dark tan')
    for x in (150,250):
        b.put('3010',x,ground-32,-100,'tan',90)
        b.put('2431',x,ground-40,-100,'dark tan',90)
    for x in (170,190,210,230):
        for z in (-130,-110,-90,-70):
            if x in (190,210) and z in (-110,-90):continue
            b.put('3070b',x,ground-16,z,'medium azure')
    pedestal=b.put('3941',200,ground-32,-100,'tan')
    hub=b.put('18674',200,ground-40,-100,'tan')
    bowl=m.attach('6942',to=hub.open[0],by=('tube',0),orient=ID,color='dark tan')
    jet=m.attach('3062b',to=bowl.open[0],by=('tube',0),orient=ID,color='trans light blue')
    m.attach('98138',to=jet.open[0],by=('tube',0),orient=ID,color='trans light blue')
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=25,el=24,width=1800,height=1300)

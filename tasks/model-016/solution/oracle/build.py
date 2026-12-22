"""The Gilded Gravedigger: a coffin-bodied vampire dragster."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

GOLD = 'pearl gold'
SILVER = 'flat silver'

def build():
    m = Assembly('Gilded Gravedigger')
    placed = []

    def put(stem, x, y, z, color, rot=0):
        """Seat a horizontal part at an explicitly chosen stud-grid origin."""
        pose = move(x,y,z) @ spin(UP,rot)
        # Use exact stud seating whenever a supporting connector exists.
        for c in connectors(stem, 'hole'):
            if abs(c.axis[1]-1)>1e-6: continue
            q = pose(c.at)
            for p in reversed(placed):
                for typ in ('stud','open'):
                    for s in getattr(p,typ):
                        if sum((q[i]-s.at[i])**2 for i in (0,2))<1e-8 and abs(q[1]-s.at[1])<1e-8 and abs(s.axis[1]-1)<1e-6:
                            pnew=m.attach(stem,to=s,by=(c.type,c.index),orient=spin(UP,rot),color=color)
                            placed.append(pnew)
                            return pnew
        p=m.add(stem,pose=pose,color=color)
        placed.append(p)
        return p

    # Three overlapping layers tie the elongated four-stud chassis together.
    for z in (-160,0,160): put('3035',0,0,z,'black',90)
    for z in (-80,80): put('3035',0,-8,z,'black',90)
    put('3020',0,-8,-200,'black')
    put('3020',0,-8,200,'black')

    # The original gold coffin forms the pointed nose, with an inset gold deck.
    put('30163',0,-16,-160,GOLD)
    put('3001',0,-40,-160,GOLD,90)
    put('3020',0,-48,-160,GOLD,90)
    put('3069b',0,-56,-190,GOLD)
    put('3069b',0,-56,-130,GOLD)
    badge_base=put('87580',0,-56,-160,GOLD)
    badge=m.attach('37720a',to=badge_base.open[0],by=('tube',0),orient=ID,color='black')
    m.attach('98138',to=badge.open[0],by=('tube',0),orient=ID,color=GOLD)

    # Engine and cockpit platforms widen behind the coffin toe.
    for z in (-40,40): put('3032',0,-16,z,GOLD)
    put('3032',0,-16,120,'dark red')
    put('3795',0,-16,180,GOLD)
    put('3020',0,-16,220,GOLD)

    # Gold sidewalls, pierced bearings, and a fine black lip.
    bearings=[]
    for x in (-50,50):
        for z in (-40,40):
            if z == -40:
                for hz in (-60,-20): put('30236',x,-40,hz,GOLD,90 if x>0 else -90)
            else:
                put('30236',x,-40,20,GOLD,90 if x>0 else -90)
                put('3004',x,-40,60,GOLD,90)
            put('3710',x,-48,z,'black',90)
        for z in (90,110,170): put('3005',x,-40,z,GOLD)
        bearings.append(put('3700',x,-40,140,GOLD,90))
        put('3710',x,-48,120,'black',90)
        put('3024',x,-48,170,'black')
        put('3666',x,-56,120,GOLD,90)
        put('6636',x,-64,120,GOLD,90)
    put('3009',0,-40,190,GOLD)
    put('3666',0,-48,190,'black')
    put('6565',-20,-40,230,GOLD,180)
    put('6564',20,-40,230,GOLD,180)
    for x in (-10,10): put('3069b',x,-48,220,GOLD,90)
    tail_lights=put('99781',0,-48,250,'black',180)
    for s in tail_lights.open:
        m.attach('6141',to=s,by=('tube',0),color='trans red')

    # Tiny front wheels, suspended on a lowered narrow axle.
    put('3023',0,8,-210,'black')
    front=put('2926',0,16,-210,'black')
    for h in front.hinge:
        rim=m.attach('4624',to=h,by=('hinge',0),color=SILVER)
        m.attach('3641',to=rim.fixed[0],by=('fixed',0),color='black')

    # A wide Technic axle carries the massive road slicks beside the cockpit.
    axle=m.attach('3708',to=bearings[0].socket[0],by=('axle',0),orient=ID,slide=50,color='black')
    for side in (-1,1):
        rim=m.attach('56908',to=axle.axle[0],by=('cross',0),orient=spin(UP,90*side),slide=side*100,color=SILVER)
        m.attach('41897',to=rim.fixed[0],by=('fixed',0),color='black')

    # Exposed V8: black crankcase, silver valve covers and supercharger.
    for z in (-40,0): put('3001',0,-40,z,'black')
    for x in (-30,30):
        for z in (-40,0):
            put('3023',x,-48,z,SILVER,90)
            put('2412b',x,-56,z,SILVER,90)
    put('3001',0,-64,-20,'dark bluish gray',90)
    put('3020',0,-72,-20,SILVER,90)
    put('50943',0,-104,-20,SILVER)

    # Two ranks of hollow organ pipes, graduated toward the driver.
    for x in (-50,50):
        for z,height in [(-70,1),(-50,2),(-30,3),(-10,4)]:
            # A manifold is seated on the engine-side rim, the pipes on its studs.
            base=put('6141',x,-56,z,'dark bluish gray')
            p=base
            for _ in range(height):
                p=m.attach('3062b',to=(p.stud[0] if _==0 else p.open[0]),by=('tube',0),orient=ID,color=SILVER)
            m.attach('85861',to=p.open[0],by=('tube',0),orient=ID,color=SILVER)

    # Oxblood leather seat and instrument binnacle.
    seat=put('3020',0,-24,100,'dark red')
    put('3004',0,-40,170,'dark red')
    put('3069b',0,-48,170,'dark red')
    steering=put('30640',0,-40,40,'black')
    m.attach('30663',to=steering.bar[0],by=('clip',0),color='black')

    # Seated vampire, facing the narrow coffin nose (-Z).
    fig=Assembly('Count Octane')
    hips=fig.add('3815b',color='black')
    right=fig.attach('3816',to=hips.hinge[0],by=('hinge',0),orient=spin((1,0,0),-90),color='black')
    fig.attach('3817',to=hips.hinge[1],by=('hinge',0),orient=spin((1,0,0),-90),color='black')
    torso=fig.attach('973pdf',to=hips.fixed[1],by=('fixed',0),color='black')
    for arm,i,angle in [('3818',0,225),('3819',1,135)]:
        a=fig.attach(arm,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='black')
        fig.attach('3820',to=a.hinge[1],by=('hinge',0),color='white')
    fig.attach('4524',to=torso.fixed[2],by=('fixed',0),color='black')
    head=fig.attach('3626bpc25',to=torso.pin[0],by=('socket',0),slide=2,color='white')
    fig.attach('21268',to=head.open[0],by=('hole',0),color='black')
    # Leg rear holes become seat sockets when the legs are folded forward.
    m.attach(fig,to=seat.stud.near((-10,-24,110)),by=right.hole[0],orient=ID)

    # Clear hemispherical bubble; its hinge is integral to the gold rear wall.
    put('3710',0,-56,190,GOLD)
    put('3710',0,-64,190,GOLD)
    holder=put('4315',0,-72,190,GOLD)
    m.attach('30083',to=holder.hinge[0],by=('hinge',0),orient=spin(UP,180) @ spin((1,0,0),-90),flip=True,color='trans clear')
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=300, el=27)
    view(model, output / 'rear.png', az=145, el=24)

"""Cosmic Comet: a four-legged, inclined LEGO pinball machine."""
from math import asin, degrees
from pathlib import Path
from brickagent import Assembly, ID, UP, at, move, spin, connectors, parts, check, view

X = (1, 0, 0)


def seated(m, stem, xyz, supports, color, orient=ID, kind='hole', index=0):
    """Seat a known grid placement by its actual connector, never by bounds."""
    source = connectors(stem, kind)[index]
    point = (move(*xyz) @ orient)(source.at)
    candidates = [c for p in supports for t in ('stud', 'open') for c in getattr(p, t)]
    target = min(candidates, key=lambda c: sum((a-b)**2 for a,b in zip(c.at, point)))
    assert max(abs(a-b) for a,b in zip(target.at, point)) < 1e-6, (stem, xyz, point, target.at)
    return m.attach(stem, to=target, by=(kind,index), orient=orient, color=color)


def tiled(m, supports, cells, y):
    """Pack the authored tile mosaic into ordinary rectangular LEGO tiles."""
    choices = [(4,2,'87079'), (2,4,'87079'), (2,2,'3068b'),
               (4,1,'2431'), (1,4,'2431'), (2,1,'3069b'),
               (1,2,'3069b'), (1,1,'3070b')]
    pending = dict(cells)
    while pending:
        c,r = min(pending, key=lambda cr:(cr[1],cr[0]))
        tint = pending[(c,r)]
        for w,h,stem in choices:
            footprint = [(c+i,r+j) for i in range(w) for j in range(h)]
            if all(pending.get(p)==tint for p in footprint):
                orient = spin(UP,90) if h>w else ID
                # Both coordinate systems use odd-indexed stud grids.
                x = -110+20*c+10*(w-1)
                z = -190+20*r+10*(h-1)
                seated(m,stem,(x,y,z),supports,tint,orient)
                for p in footprint: del pending[p]
                break


def leg(extra):
    unit = Assembly('rear_leg' if extra else 'front_leg')
    top = unit.add('3004', color='light bluish gray')
    last = top
    for _ in range(4):
        last = unit.attach('3004',to=last.hole[0],by=('stud',0),orient=ID,color='light bluish gray')
    for _ in range(extra):
        last = unit.attach('3023b',to=last.hole[0],by=('stud',0),orient=ID,color='light bluish gray')
    foot = unit.attach('3021',to=last.hole[0],by=('stud',3),orient=spin(UP,90),color='black')
    # Broad rubber-look levelling shoes, with a clean tiled shoulder.
    for z in (-20,20):
        seated(unit,'3069b',(0,foot.pose.t[1]-8,z),[foot],'dark bluish gray')
    return unit, top.stud[0]


def backbox():
    panel = Assembly('Cosmic_Comet_backbox')
    upper = panel.add('3028',pose=move(0,0,-40),color='black')
    lower = panel.add('3029',pose=move(0,0,60),color='black')
    backing = panel.add('3028',pose=move(0,8,0),color='black')
    # Brackets and rear reinforcement stay above the mounting bricks.
    panel.add('2445',pose=move(0,8,-80),color='black')
    supports = [upper,lower]
    # Work in the same mosaic coordinates as the playfield, shifted to panel height.
    occupied = set()
    decorations = []
    def piece(stem,x,z,w,h,tint,kind='hole',index=0,orient=ID):
        p = seated(panel,stem,(x,-8,z),supports,tint,orient,kind=kind,index=index)
        decorations.append(p)
        for cc in range(12):
            for rr in range(10):
                sx,sz=-110+20*cc,-90+20*rr
                if x-w*10 < sx < x+w*10 and z-h*10 < sz < z+h*10:
                    occupied.add((cc,rr))
        return p
    # Classic space badge, a glowing planet and two electronic score readouts.
    piece('87079p50',0,-60,4,2,'dark blue')
    planet = piece('18674',-20,0,2,2,'dark blue')
    panel.attach('3960',to=planet.open[0],by=('tube',0),orient=ID,color='medium azure')
    occupied.update((c,r) for c in range(3,7) for r in range(3,7))
    piece('3068bp80',-40,60,2,2,'black',orient=spin(UP,180))
    piece('3068bp80',40,60,2,2,'black',orient=spin(UP,180))
    # Small stars and the gold orbital track are a deliberate stud mosaic.
    accents={(1,2):'white',(9,2):'white',(10,5):'white',(2,6):'white',
             (2,4):'yellow',(3,3):'yellow',(6,6):'yellow',(7,5):'yellow',
             (8,4):'orange',(9,3):'orange'}
    for c in range(12):
        for r in range(10):
            if (c,r) in occupied: continue
            x,z=-110+20*c,-90+20*r
            border = c in (0,11) or r in (0,9)
            tint='orange' if border else accents.get((c,r),'dark blue')
            seated(panel,'3070b',(x,-8,z),supports,tint)
    return panel, lower.hole.near((-30,8,90))


def cabinet():
    cab=Assembly('inclined_pinball_cabinet')
    base=[cab.add('3028',pose=move(0,0,z),color='black') for z in (-140,-20,100)]
    base.append(cab.add('2445',pose=move(0,0,180),color='black'))
    # Two bonded courses give the body its substantial arcade-cabinet profile.
    walls=[]
    for x in (-110,110):
        for stem,z in [('3008',-120),('3008',40),('3010',160)]:
            walls.append(seated(cab,stem,(x,-24,z),base,'dark blue',spin(UP,90)))
    for z in (-190,190):
        if z<0:
            for stem,x in [('3009',-40),('3010',60)]:
                walls.append(seated(cab,stem,(x,-24,z),base,'dark blue'))
        else:
            for x in (-60,60):
                walls.append(seated(cab,'3010',(x,-24,z),base,'dark blue'))
            for x in (-10,10):
                p=seated(cab,'87087',(x,-24,z),base,'dark blue',spin(UP,180))
                walls.append(p)
                if x==-10: coin=p
    cab.attach('2412b',to=coin.open[0],by=('hole',0),orient=spin(X,-90),color='black')
    second=[]
    for x in (-110,110):
        for stem,z in [('3008',-120),('3010',0),('3008',120)]:
            second.append(seated(cab,stem,(x,-48,z),walls,'orange',spin(UP,90)))
    for z in (-190,190):
        for stem,x in [('3010',-60),('3009',40)]:
            second.append(seated(cab,stem,(x,-48,z),walls,'orange'))
    deck=[seated(cab,'3028',(0,-56,z),second,'dark blue') for z in (-140,-20,100)]
    deck.append(seated(cab,'2445',(0,-56,180),second,'dark blue'))
    # Raised silver rail and the solid front apron.
    rim=[]
    for x in (-110,110):
        for stem,z in [('3008',-100),('3009',40),('3010',140)]:
            if stem=='3009':
                p=seated(cab,'3010',(x,-80,20),deck,'dark blue',spin(UP,90))
                for button_z in (70,90):
                    holder=seated(cab,'87087',(x,-80,button_z),deck,'dark blue',spin(UP,-90 if x<0 else 90))
                    rim.append(holder)
                    if button_z==70:
                        button=cab.attach('6141',to=holder.open[0],by=('tube',0),color='black')
                        cab.attach('98138',to=button.stud[0],by=('tube',0),color='red')
            else:
                p=seated(cab,stem,(x,-80,z),deck,'dark blue',spin(UP,90))
            rim.append(p)
            n={'3008':8,'3009':6,'3010':4}[stem]
            tile={'3008':'4162','3009':'6636','3010':'2431'}[stem]
            seated(cab,tile,(x,-88,z),[p],'light bluish gray',spin(UP,90))
    for z in (-190,190):
        for x in (-60,60):
            if z>0 and x<0:
                p=seated(cab,'3010',(-40,-80,z),deck,'dark blue')
                knob_holder=seated(cab,'87087',(-90,-80,z),deck,'dark blue',spin(UP,180))
                rim.append(knob_holder)
                rim.append(seated(cab,'3005',(-110,-80,z),deck,'dark blue'))
                knob=cab.attach('6141',to=knob_holder.open[0],by=('tube',0),color='light bluish gray')
                cab.attach('98138',to=knob.stud[0],by=('tube',0),color='black')
            else:
                p=seated(cab,'3009',(x,-80,z),deck,'dark blue')
            rim.append(p)
            
            if z>0:
                seated(cab,'6636',(x,-88,z),rim,'light bluish gray')
        if z<0:
            for x in (-80,80):
                seated(cab,'2431',(x,-88,z),rim,'light bluish gray')
    # Smooth patterned field. Two wide guide lanes converge on the flippers.
    cells={(c,r):'dark blue' for c in range(1,11) for r in range(1,19)}
    for r in range(3,15):
        cells[(1,r)]='medium azure'
        cells[(10,r)]='medium azure'
    for c,r in [(2,13),(3,14),(4,15),(9,13),(8,14),(7,15)]: cells[(c,r)]='orange'
    for c,r in [(4,2),(7,2),(2,8),(9,8),(4,10),(7,10)]: cells[(c,r)]='white'
    for c,r in [(4,11),(5,10),(6,10),(7,11)]: cells[(c,r)]='medium azure'
    def reserve(cx,cz,w,h):
        for c,r in list(cells):
            if cx-w*10 < -110+20*c < cx+w*10 and cz-h*10 < -190+20*r < cz+h*10:
                del cells[(c,r)]
    # Three unmistakable mushroom bumpers in a triangle above the paddles.
    for x,z in [(-40,-100),(40,-100),(0,-40)]:
        reserve(x,z,2,2)
        p=seated(cab,'3941',(x,-80,z),deck,'white')
        q=cab.attach('18674',to=p.stud[0],by=('hole',0),orient=ID,color='orange')
        cap=cab.attach('43898',to=q.open[0],by=('tube',0),orient=ID,color='red')
        cab.attach('98138',to=cap.open[0],by=('tube',0),orient=ID,color='yellow')
    # Single-stud pivots allow the flippers their characteristic mirrored angle.
    for x,angle in [(-70,20),(70,160)]:
        reserve(x,110,1,1)
        pivot=seated(cab,'6141',(x,-64,110),deck,'orange',kind='tube')
        cab.attach('63864',to=pivot.stud[0],by=('hole',0),orient=spin(UP,angle),color='yellow')
    reserve(10,130,1,1)
    ballbase=seated(cab,'6141',(10,-64,130),deck,'dark blue',kind='tube')
    cab.attach('20401',to=ballbase.stud[0],by=('tube',0),orient=ID,color='light bluish gray')
    # Triangular rubber slingshots frame the approach to the paddles.
    for x,turn in [(-40,ID),(60,spin(UP,90))]:
        reserve(x,60,2,2)
        pedestal=seated(cab,'26601',(x,-64,60),deck,'black',turn @ spin(UP,90))
        seated(cab,'35787',(x,-72,60),[pedestal],'red',turn)
    # The separate shooter channel runs down the player's right edge.
    for z,stem,tile in [(-60,'3460','4162'),(50,'3623','63864')]:
        reserve(-70,z,1,8 if stem=='3460' else 3)
        guide=seated(cab,stem,(-70,-64,z),deck,'black',spin(UP,90))
        seated(cab,tile,(-70,-72,z),[guide],'light bluish gray',spin(UP,90))
    reserve(0,160,4,2)
    seated(cab,'87079p50',(0,-64,160),deck,'dark blue',spin(UP,180))
    for x in (-60,60): reserve(x,-170,2,1)
    tiled(cab,deck,cells,-64)
    # Bounded shooter lane, launch indicator and return/drain apron.
    for x in (-60,60):
        seated(cab,'3069bp25',(x,-64,-170),deck,'black')
    # Tall backbox, seated on four side studs just above the rear rail.
    holders=[]
    for x in (-30,-10,10,30):
        pad=seated(cab,'3024',(x,-88,-190),rim,'black')
        holders.append(seated(cab,'87087',(x,-112,-190),[pad],'black',spin(UP,180)))
    box,port=backbox()
    cab.attach(box,to=holders[0].open[0],by=port,orient=spin(X,-90))
    # The underside hinges join the inclined cabinet to vertical legs.
    mounts=[]
    for x in (-90,90):
        for z in (-100,100):
            orient=spin(UP,90 if z>0 else -90)
            src=connectors('4275b','open')[0]
            wanted=(move(x,8,z)@orient)(src.at)
            target=min((c for p in base for c in p.hole),key=lambda c:sum((a-b)**2 for a,b in zip(c.at,wanted)))
            spacer=cab.attach('3023b',to=target,by=('stud',0),orient=orient,color='black')
            mounts.append((cab.attach('4275b',to=spacer.hole[0],by=('open',0),orient=orient,color='black'),z>0))
    return cab,mounts


def build():
    model=Assembly('COSMIC_COMET_pinball_machine')
    cab,mounts=cabinet()
    # A 32 LDU height difference at the two hinge lines is exactly four plates.
    angle=degrees(asin(32/260))
    body=model.add(cab,pose=spin(X,-angle))
    front,frontport=leg(0)
    rear,rearport=leg(4)
    for mount,is_front in mounts:
        turn=spin(UP,-90 if is_front else 90)
        hinge=model.attach('4276b',to=body.connector(mount.hinge[0]),by=('hinge',0),orient=turn,color='black')
        model.attach(front if is_front else rear,to=hinge.hole[0],by=frontport if is_front else rearport,orient=turn)
    assert len(parts(model))<=400
    return model


if __name__=='__main__':
    destination=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(destination/'model.mpd')
    view(model,str(destination/'preview.png'),az=210,el=32)

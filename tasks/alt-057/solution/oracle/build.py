from brickagent import Assembly, ID, UP, at, move, spin, check, view, measure


def rotor():
    r = Assembly('four_broad_sails')
    swivel = r.add('3679', pose=move(0, 8, 0), color='light bluish gray')
    a = r.attach('3460', to=swivel.stud[1], by=('hole', 3), orient=ID, color='medium azure')
    b = r.attach('3460', to=a.stud[4], by=('hole', 4), orient=spin(UP,90), color='medium azure')
    for x in [-60,60]:
        r.add('3023b', pose=move(x,-8,10), color='dark azure')
    hub = r.add('3031', pose=move(0,-16,0), color='blue')
    r.add('14769',pose=move(0,-24,0),color='dark bluish gray')
    for x,z,angle in [(80,0,0),(-80,0,0),(0,80,90),(0,-80,90)]:
        blade = r.add('3020', pose=move(x,-16,z) @ spin(UP,angle), color='medium azure')
        r.attach('87079', to=blade.stud[0], by=('hole',0), orient=spin(UP,angle), color='light bluish gray')
    return r, swivel.hinge[0]


def tower():
    t = Assembly('mill_tower_and_gallery')
    # Six-stud square masonry, with a full-height entrance.
    door = t.add('60596', pose=move(0,-144,-50), color='black')
    t.attach('60623', to=door.hinge[0], by=('hinge',0), orient=ID, color='yellow')
    for x in [-50,50]:
        for z in [-20,20]:
            t.add('3245c', pose=move(x,-48,z) @ spin(UP,90), color='light bluish gray')
        for layer in range(2,6):
            t.add('3010', pose=move(x,-24*(layer+1),0) @ spin(UP,90), color='bright light yellow')
        for layer in range(6):
            t.add('3005', pose=move(x,-24*(layer+1),-50), color='light bluish gray' if layer<2 else 'medium nougat')
    for layer in range(6):
        y=-24*(layer+1)
        if layer<2:
            t.add('3010', pose=move(-20,y,50), color='light bluish gray')
            t.add('3004', pose=move(40,y,50), color='light bluish gray')
        elif layer<4:
            for x in [-30,30]: t.add('3622',pose=move(x,y,50),color='tan')
        else:
            for x in [-40,0,40]: t.add('3004',pose=move(x,y,50),color='white' if x==0 else 'medium nougat')
    # The gallery wraps around every side; its broad side wings are supported on the masonry.
    deck=t.add('3031',pose=move(0,-152,0),color='blue')
    for x in [-60,60]:
        t.add('3020',pose=move(x,-152,0) @ spin(UP,90),color='tan')
    for x in [-70,70]:
        for z in [-60,60]:
            t.add('3023b',pose=move(x,-152,z) @ spin(UP,90),color='orange' if z<0 else 'dark azure')
    for x in [-60,60]:
        for z in [-50,50]:
            for y in [-176,-200]:
                t.add('30136',pose=move(x,y,z),color='dark orange')
    for z in [-60,60]:
        p=t.add('3795',pose=move(0,-152,z),color='reddish brown')
        f=t.add('15332',pose=move(0,-200,z + (-10 if z<0 else 10)),color='white')
        for x in [-50,50]:
            post=t.add('3005',pose=move(x,-176,z + (-10 if z<0 else 10)),color='white')
            t.attach('3062b',to=post.stud[0],by=('tube',0),color='dark orange')
    for x in [-70,70]:
        rail=t.add('3666',pose=move(x,-208,0) @ spin(UP,90),color='medium azure')
        t.attach('2431',to=rail.stud[1],by=('hole',0),orient=spin(UP,90),color='light bluish gray')
    # Upper tower: latticed windows on both sides.
    for x in [-30,30]:
        t.add('3069b',pose=move(x,-160,0) @ spin(UP,90),color='white')
        w=t.add('30044',pose=move(x,-224,0) @ spin(UP,90),color='reddish brown')
        t.attach('30046',to=w.hinge[0],by=('hinge',0),orient=spin(UP,90),color='black')
        for layer in range(3,6):
            t.add('3004',pose=move(x,-152-24*(layer+1),0) @ spin(UP,90),color='medium nougat' if layer<5 else 'light bluish gray')
    for layer in range(6):
        y=-152-24*(layer+1)
        if layer<4:
            for x in [-20,20]: t.add('3004',pose=move(x,y,-30),color='bright light yellow')
        elif layer==4:
            mount=t.add('30414',pose=move(0,y,-30),color='tan')
        else:
            for x in [-20,20]: t.add('3004',pose=move(x,y,-30),color='white')
        if layer<2:
            t.add('3010',pose=move(0,y,30),color='light bluish gray')
        elif layer<4:
            for x in [-20,20]: t.add('3004',pose=move(x,y,30),color='tan')
        else:
            for x in [-20,20]: t.add('3004',pose=move(x,y,30),color='dark blue')
    # Green pitched cap, with a smooth ridge.
    for x in [-20,20]:
        for z in [-10,10]:
            t.add('3039',pose=move(x,-320,z) @ spin(UP,180 if z>0 else 0),color='green')
    for z in [-10,10]: t.add('2431',pose=move(0,-328,z),color='green')
    # Project the rotor clear of the balcony rails.
    forward=spin((1,0,0),90)
    nose=t.attach('3003',to=mount.open[1],by=('hole',0),orient=forward,color='medium nougat')
    nose2=t.attach('3003',to=nose.stud[0],by=('hole',0),orient=forward,color='medium nougat')
    bearing=t.attach('3680',to=nose2.stud[0],by=('hole',0),orient=forward,color='blue')
    r, joint=rotor()
    t.attach(r,to=bearing.hinge[0],by=joint,orient=forward)
    return t


def cart():
    c=Assembly('grain_cart_with_two_sacks')
    floor=c.add('3031',color='blue')
    for z in [-30,30]:
        axle=c.add('2926',pose=move(0,8,z),color='black')
        for i in [0,1]:
            wheel=c.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='yellow')
            c.attach('87697',to=wheel.fixed[0],by=('fixed',0),color='black')
    for x in [-30,30]:
        c.add('15207',pose=move(x,-24,0) @ spin(UP,90 if x<0 else -90),color='reddish brown')
    for z in [-20,20]:
        sack=c.add('3003',pose=move(0,-24,z),color='medium nougat')
        for x in [-10,10]:
            cap=c.add('6091',pose=move(x,-56,z+10),color='tan')
        c.add('3023b',pose=move(0,-32,z+10),color='tan')
        c.add('3023b',pose=move(0,-40,z+10),color='tan')
        c.add('6141',pose=move(-10,-56,z+10),color='reddish brown')
    for x in [-30,30]:
        c.add('3710',pose=move(x,16,-60) @ spin(UP,90),color='tan')
    return c


def build():
    m=Assembly('The_Green_Ridge_Windmill')
    lawn=m.add('91405',color='bright green')
    m.add(tower(),pose=move(-20,0,20))
    yard=m.add('3028',pose=move(280,0,-60),color='bright green')
    # A paved parking pad keeps the four cart wheels clear of the lawn's studs.
    for x in [200,280]:
        for z in [-100,-60]:
            m.add('3068b',pose=move(x,-8,z),color='dark tan')
    c=cart()
    # Cart tyre bottoms rest on the pad's top, y=-8.
    bottom=measure(c)[1][1]
    m.add(c,pose=move(240,-8-bottom,-80))
    # A short stone path leads from the yellow door into the yard.
    for x,z in [(-20,-60),(-20,-100)]:
        m.add('3022',pose=move(x,-8,z),color='tan')
    for x,z in [(110,-90),(110,-30)]:
        m.add('11212',pose=move(x,-8,z),color='dark bluish gray')
    for i,(x,z) in enumerate([(-110,110),(90,110),(-110,-110)]):
        leaves=m.add('4727',pose=move(x,-24,z),color='bright green')
        if i<2: m.attach('98262',to=leaves.open[0],by=('tube',0),color='yellow')
        else: m.attach('33291',to=leaves.open[0],by=('tube',0),color='dark pink')
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=25,el=20)

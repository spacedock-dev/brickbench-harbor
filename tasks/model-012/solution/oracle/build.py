"""Quackabout: a giant duck roadster with a gentleman driver."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    m = Assembly('Quackabout — Duck Roadster')
    studs = {}

    def register(p):
        for typ in ('stud', 'open'):
            for c in getattr(p, typ):
                studs[tuple(round(v, 6) for v in c.at)] = c
        return p

    def put(stem, x, y, z, c='yellow', r=0, free=False):
        orient = spin(UP, r)
        pose = move(x, y, z) @ orient
        for h in connectors(stem):
            if h.kind != 'hole':
                continue
            key = tuple(round(v, 6) for v in pose(h.at))
            target = studs.get(key)
            if target and all(abs(a-b)<1e-6 for a,b in zip(pose.dir(h.axis),target.axis)):
                p = m.attach(stem, to=target, by=(h.type,h.index), orient=orient, color=c)
                if any(abs(a-b)>1e-6 for a,b in zip(p.pose.t,pose.t)):
                    raise ValueError(('pose mismatch', stem, p.pose.t, pose.t))
                return register(p)
        if free:
            return register(m.add(stem, pose=pose, color=c))
        raise ValueError(('no stud at intended pose',stem,(x,y,z),r))

    # Four small, mechanically mounted wheels, deeply inset under the duck.
    for x in (-90,90):
        axle = put('2926',x,16,0,'black',90,True)
        for i in (0,1):
            rim = m.attach('4624',to=axle.hinge[i],by=('hinge',0),color='light bluish gray')
            m.attach('3641',to=rim.fixed[0],by=('fixed',0),color='black')
    for x in (-90,90):
        for z in (-20,20):
            put('3023',x,8,z,'black',90)
            put('3023',x,0,z,'black',90)
    for x in (-60,60):
        put('3795',x,-8,0,'yellow')
    for x in (-40,40):
        for z in (-40,40):
            put('3020',x,-8,z,'yellow',free=True)

    # Smooth oval wings, built as reusable four-plate-thick side panels.
    wing_unit = Assembly('Rounded Duck Wing')
    wing_studs = {}
    def wp(stem,x,y,z,a=0,free=False):
        r=spin(UP,a)
        pose=move(x,y,z) @ r
        placed=None
        for h in connectors(stem):
            if h.kind == 'hole':
                key=tuple(round(v,6) for v in pose(h.at))
                if key in wing_studs:
                    placed=wing_unit.attach(stem,to=wing_studs[key],by=(h.type,h.index),orient=r,color='yellow')
                    break
        if placed is None:
            if wing_studs and not free:
                raise ValueError(('unsupported wing element',stem,pose.t))
            placed=wing_unit.add(stem,pose=pose,color='yellow')
        for c in placed.stud:
            wing_studs[tuple(round(v,6) for v in c.at)]=c
        return placed
    wing_base=wp('3020',0,0,0)
    wp('3022',0,-8,0)
    for x in (-40,40):
        wp('4032a',x,-8,0)
    corners=((-30,-10,270),(-30,10,180),(30,-10,0),(30,10,90))
    for x,z,a in corners:
        wp('3024',x,-16,z)
        for v in ((0,0,-20),(20,0,0)):
            dx,_,dz=spin(UP,a)(v)
            wp('6141',x+dx,-16,z+dz,free=True)
    wp('3020',0,-16,0,90)
    for x,z,a in corners:
        wp('27925',x,-24,z,a)
        wp('25269',x,-24,z,a)
    for z in (-20,20):
        wp('3068b',0,-24,z)

    # A capsule hull: circular ends and staggered, load-bearing centre bricks.
    def quarter(stem,cx,cz,y,angle):
        # 2577 and 5651 have their inner corner at the native origin.
        return put(stem,cx,y,cz,r=angle)
    for y in (-32,-56):
        for cx,angles in ((80,(0,90)),(-80,(180,270))):
            for a in angles:
                quarter('2577',cx,0,y,a)
        for x in (-40,40):
            for z in (-60,-20,20,60):
                if y == -56 and x == 40 and abs(z)==60:
                    put('3010',x,y,50 if z>0 else -50)
                    side=put('30414',x,y,70 if z>0 else -70,r=180 if z>0 else 0)
                    wing_orient=spin((1,0,0),-90 if z>0 else 90)
                    m.attach(wing_unit,to=side.open.near((10,-46,80 if z>0 else -80)),by=wing_base.hole[0 if z>0 else 1],orient=wing_orient,color='yellow')
                else:
                    put('3001',x,y,z)

    # Curved cockpit coaming and rounded stern.
    for a in (0,90):
        quarter('5651',80,0,-80,a)
    for x in (-20,20,60):
        for z in (-60,60):
            put('15068',x,-56,z,r=180 if z<0 else 0)

    # The 6x6 raised head has soft corners and a four-piece domed crown.
    # Round corner pieces have native bounds (-10,-30)..(30,10) in X/Z.
    def head_layer(y, eyes=False):
        for x,z,a in ((-70,-30,0),(-70,30,90),(-130,30,180),(-130,-30,270)):
            put('3063b',x,y,z,r=a)
        put('3003',-100,y,0)
        for x in (-140,-60):
            put('3003',x,y,0)
        for z in (-50,50):
            if eyes:
                eye = put('87087',-110,y,z,r=0 if z<0 else 180)
                white = register(m.attach('18674',to=eye.open[0],by=('tube',0),color='white'))
                register(m.attach('98138',to=white.open[0],by=('tube',0),color='black'))
                put('3005',-90,y,z)
                put('3004',-100,y,z-20 if z>0 else z+20)
            else:
                put('3003',-100,y,z-10 if z>0 else z+10)
    head_layer(-80)

    # Broad orange bill, with a smoothly rolled front edge.
    put('3032',-180,-88,0,'orange',90)
    # The back half of the head is levelled to the bill's top plate.
    for key in list(studs):
        x,y,z = key
        if y == -80 and -140 < x < -40 and abs(z)<60:
            put('3024',x,-88,z)
    for z in (-40,0,40):
        put('15068',-200,-88,z,'orange',270)
    put('3069b',-170,-96,0,'orange',90)
    for z in (-50,50):
        put('3070b',-170,-96,z,'orange')
    for z in (-30,30):
        put('98138',-170,-96,z,'black')
    head_layer(-112, True)
    # Dome pieces meet at a central 2x2 square of studs.
    for a in (0,90,180,270):
        dx,_,dz = spin(UP,a)((10,0,-10))
        put('88293',-100+dx,-160,dz,r=a)

    # Low, open cockpit. The short driver stands in a studded bucket seat.
    put('3032',20,-64,0,'dark bluish gray')
    seat = put('4079',40,-72,0,'reddish brown',270)
    driver = Assembly('The Top-Hatted Gentleman')
    legs = driver.add('41879b',color='black')
    torso = driver.attach('973p18',to=legs.fixed[0],by=('fixed',0),color='black')
    for arm,side,swing in (('3818',0,235),('3819',1,235)):
        limb = driver.attach(arm,to=torso.hinge[side],by=('hinge',0),yaw=swing,color='black')
        driver.attach('3820',to=limb.hinge[1],by=('hinge',0),color='yellow')
    head = driver.attach('3626bpa3',to=torso.pin[0],by=('socket',0),color='yellow')
    driver.attach('3878',to=head.open[0],by=('tube',0),color='black')
    m.attach(driver,to=seat.stud[0],by=legs.hole[0],orient=spin(UP,270))
    put('3829c01',-10,-72,0,'black',270)

    # Umbrella socket just aft of the seat; the canopy is a real ribbed umbrella.
    put('3005',70,-88,30,'yellow')
    mount = put('4085c',70,-96,30,'black',90)
    shaft = m.attach('4095',to=mount.clip[0],by=('bar',1),orient=ID,color='black')
    m.attach('4094b',to=shaft.bar[0],by=('cross',0),orient=ID,slide=53,color='black')
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=235, el=25)

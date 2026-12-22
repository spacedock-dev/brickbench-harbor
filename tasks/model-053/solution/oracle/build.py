"""Dry Creek Farm — a solitary weathered farmhouse and farm wind pump."""
import math
import numpy as np
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, parts


def build():
    m = Assembly('Dry Creek Farm')
    studs = {}

    def register(p):
        for kind in ('stud', 'open'):
            for c in getattr(p, kind):
                if np.allclose(c.axis, (0, 1, 0)):
                    studs[tuple(round(a, 4) for a in c.at)] = c
        return p

    def put(stem, x, y, z, color='tan', rot=ID):
        desired = move(x, y, z) @ rot
        for c in connectors(stem, 'hole'):
            if not np.allclose(c.axis, (0, 1, 0)):
                continue
            point = desired.matrix @ np.array((*c.at, 1))
            key = tuple(round(a, 4) for a in point[:3])
            if key in studs:
                p = m.attach(stem, to=studs[key], by=('hole', c.index), orient=rot, color=color)
                if not np.allclose(p.pose.matrix, desired.matrix, atol=1e-4):
                    raise ValueError((stem, 'placement mismatch', p.pose.matrix, desired.matrix))
                return register(p)
        return register(m.add(stem, pose=desired, color=color))

    # A broad, shallow earth plinth. The offset upper plates tie all seams.
    for x in (-240, 80):
        put('91405', x, 8, 0, 'dark tan')
    for z in (-240, 240):
        for x in (-240, 80):
            put('92438', x, 8, z, 'dark tan')
    # Narrow right-hand strip makes a 40 x 32 stud footprint.
    for z in (-160,160):
        put('92438',320,8,z,'dark tan',spin(UP,90))
    # Structural patches, in subdued shades of dry soil.
    for x,z in ((-180,40),(180,60)):
        put('3033', x, 0, z, 'dark tan')
    for x,z in ((-80,-120),(80,-120),(-80,200),(80,200)):
        put('3035', x, 0, z, 'dark tan')

    # House foundation and a recessed plank porch.
    hx=-180
    for x in (hx-60,hx+60):
        put('3033',x,-8,40,'dark bluish gray',spin(UP,90))
    # The porch floor remains studded under the two posts.
    porch=put('3035',hx,-8,-120,'reddish brown')
    # Plank tiles set along the porch, with worn boards interspersed.
    for x in (-250,-230,-210,-190,-170,-150,-130,-110):
        if x in (-250,-110):
            put('3069b',x,-16,-100,'dark tan',spin(UP,90))
        else:
            put('2431',x,-16,-120,'dark tan' if x in (-210,-150) else 'reddish brown',spin(UP,90))
    for z in (-170,-190):
        put('3460',hx,0,z,'dark tan')
    for x in (-240,-200,-160,-120):
        put('3069b',x,-8,-190,'dark tan')

    # Seven courses of cream siding, with short broken-looking timber repairs.
    # Front/back are ten studs across, side walls eight studs between them.
    for r in range(7):
        y=-32-24*r
        for z in (-50,130):
            front=z==-50
            for dx in (-90,-30,30,90):
                stem='87087' if front else '3005'
                pier=put(stem,hx+dx,y,z,'tan' if r!=0 else 'dark tan')
                if front:
                    m.attach('3070b',to=pier.open[0],by=('hole',0),orient=spin((1,0,0),90),
                             color='dark tan' if r==0 or (r==4 and dx==-90) else 'tan')
            for dx in (-60,60):
                if 2<=r<5:
                    if r==4:
                        put('4035c01',hx+dx,y,z,'white')
                else:
                    turn=ID if front else spin(UP,180)
                    board=put('11211',hx+dx,y,z,'tan',turn)
                    m.attach('3069b',to=board.open[0],by=('hole',0),orient=turn @ spin((1,0,0),90),
                             color='dark tan' if (r,dx)==(0,60) else 'tan')
            if front:
                if r<6:
                    if r==3:
                        p=put('87087',hx-10,y,z,'reddish brown')
                        put('3005',hx+10,y,z,'reddish brown')
                        m.attach('6141',to=p.open[0],by=('tube',0),color='black')
                    else:
                        put('30136',hx,y,z,'reddish brown' if r!=4 else 'dark brown')
                else:
                    put('30136',hx,y,z,'tan')
            else:
                board=put('11211',hx,y,z,'tan',spin(UP,180))
                m.attach('3069b',to=board.open[0],by=('hole',0),orient=spin(UP,180) @ spin((1,0,0),90),
                         color='dark tan' if r==1 else 'tan')
        # Individually seated siding boards project beyond the wall structure.
        for dx in (-90,90):
            x=hx+dx
            turn=spin(UP,90 if dx>0 else -90)
            face=turn @ spin((1,0,0),90)
            if 2<=r<5:
                if r==4:
                    put('4035c01',x,y,40,'white',spin(UP,90))
                for z in (-10,90):
                    support=put('11211',x,y,z-10,'tan',turn)
                    put('3005',x,y,z+20,'tan')
                    # A shorter three-stud plank meets the window opening.
                    index=0 if dx>0 else 1
                    m.attach('63864',to=support.open[index],by=('hole',1),orient=face,
                             color='dark tan' if r==3 and z==90 else 'tan')
            else:
                for z in (0,80):
                    support=put('30414',x,y,z,'tan',turn)
                    # Different lengths and exposed timber give the boards a patched surface.
                    if r==1 and z==80 and dx>0:
                        m.attach('3069b',to=support.open[0],by=('hole',0),orient=face,color='dark tan')
                        m.attach('3069b',to=support.open[2],by=('hole',0),orient=face,color='reddish brown')
                    else:
                        m.attach('2431',to=support.open[0],by=('hole',0),orient=face,
                                 color='dark tan' if r==0 or (r==5 and z==0) else 'tan')

    # Roof tie plates with one-stud overhang around the siding.
    for x in (hx-60,hx+60):
        put('3028',x,-184,40,'dark brown',spin(UP,90))
    # A steep, uninterrupted 55-degree roof. Fine ribs give a worn standing-seam appearance.
    for z in range(-70,151,20):
        for side in (-1,1):
            put('30249',hx+20*side,-304,z,'tan' if z in (-70,150) else ('black' if z not in (30,110) else 'dark bluish gray'),spin(UP,90*side))
    for z in range(-60,141,40):
        for side in (-1,1):
            if not (z in (-60,100) and side==-1):
                put('3039',hx+10*side,-328,z,'black',spin(UP,90*side))

    # A circular attic louver on a narrow board hung from the ridge.
    vent_mount=put('11211',hx-20,-328,-70,'black')
    put('3022',hx-20,-336,-60,'black')
    put('3068b',hx-20,-344,-60,'black')
    down=spin((1,0,0),90) @ spin(UP,-90)
    backing=m.attach('3710',to=vent_mount.open[1],by=('hole',0),orient=down,color='tan')
    m.attach('3069b',to=backing.stud[0],by=('hole',0),orient=down,color='tan')
    rim=m.attach('4032a',to=backing.stud[3],by=('hole',0),orient=spin((1,0,0),90),color='dark tan')
    m.attach('4150p01',to=rim.stud[0],by=('hole',0),orient=spin((1,0,0),90),color='tan')

    # Small exposed brick chimney, rooted in the roof's rear stud row.
    for y in (-328,-352,-376):
        for z in (90,110):
            put('98283',hx-20,y,z,'dark tan' if y!=-352 else 'tan')
    put('3022',hx-20,-384,100,'dark bluish gray')
    put('3068b',hx-20,-392,100,'dark bluish gray')

    # Porch posts and a low, pitched shelter with a dark, thin fascia.
    for x in (hx-70,hx+70):
        put('2453b',x,-136,-150,'tan')
        put('3005',x,-160,-150,'tan')
    put('3460',hx,-168,-150,'dark brown')
    for x in range(hx-60,hx+61,40):
        put('30363',x,-192,-90,'dark bluish gray')

    # Farm windmill: two tapered open frames and a narrow lattice upper stage.
    wx,wz=180,60
    put('3031',wx,-8,wz,'light bluish gray')
    for z in (wz-30,wz+30):
        put('64449',wx,-248,z,'light bluish gray')
    put('3020',wx,-256,wz,'dark bluish gray',spin(UP,90))
    put('2580c01',wx,-376,wz,'light bluish gray')
    put('3022',wx,-384,wz,'dark bluish gray')
    head=put('3700',wx,-408,wz-10,'dark bluish gray')
    put('3700',wx,-408,wz+10,'dark bluish gray')
    put('3022',wx,-416,wz,'dark bluish gray')
    axle=m.attach('3705',to=head.socket[0],by=('axle',0),orient=spin(UP,90),color='black')
    rotor=m.attach('75937',to=axle.axle[0],by=('cross',0),orient=spin((1,0,0),90),slide=27,color='dark bluish gray')
    # Eight broad galvanized vanes, each hinged to the octagonal rim.
    # Their orientation follows the radial vector rather than approximating a stud grid.
    frame=spin((1,0,0),90)
    for i,c in enumerate(connectors('75937','bar')):
        xx,_,zz=c.at
        theta=math.degrees(math.atan2(-xx,zz))
        orient=frame @ spin(UP,theta)
        clip=m.attach('61252',to=rotor.bar[i],by=('clip',0),orient=orient,color='light bluish gray')
        blade=m.attach('3623',to=clip.stud[0],by=('hole',0),orient=orient @ spin(UP,90),color='light bluish gray')
        m.attach('63864',to=blade.stud[0],by=('hole',0),orient=orient @ spin(UP,90),color='light bluish gray')
    cap=m.attach('4032a',to=rotor.stud[0],by=('hole',0),orient=frame,color='dark bluish gray')
    m.attach('14769',to=cap.stud[0],by=('hole',0),orient=frame,color='light bluish gray')

    # A long tail boom and galvanized vane keep the rotor turned into the wind.
    put('3460',wx-10,-424,wz+80,'dark bluish gray',spin(UP,90))
    tail=put('11211',wx-10,-448,wz+140,'dark bluish gray',spin(UP,90))
    m.attach('87079',to=tail.open[0],by=('hole',2),
             orient=spin(UP,90) @ spin((1,0,0),90),color='light bluish gray')

    # Sparse wind-dried tufts and small stones, preserving a large empty foreground.
    for x,z in ((-350,-230),(-310,210),(10,190),(290,-210),(310,210),(70,-250)):
        p=put('6141',x,-8 if (x,z)==(10,190) else 0,z,'dark tan')
        m.attach('15279',to=p.stud[0],by=('tube',0),color='dark tan')
    for x,z in ((-290,-210),(-50,-190),(90,230),(330,110),(230,-150),(-370,70)):
        put('6141',x,-8 if (x,z)==(90,230) else 0,z,'tan')
    for x,z in ((-330,-130),(10,-230),(290,150)):
        put('54200',x,8,z,'dark tan')
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=25,el=22)

"""Pizza Rat: a brick-built subway vignette in native LDraw units."""
import math
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, parts, check, view

GRAY = 'light bluish gray'
FUR = 'dark tan'
DARK = 'dark bluish gray'


def box(m, stem, x, y, z, color, rot=ID):
    return m.add(stem, pose=move(x,y,z) @ rot, color=color)


def rect(m,x0,x1,z0,z1,y,kind,col):
    """Rectangular tessellation; all origins seat on the common odd stud grid."""
    stems={'brick':'3001','plate':'3020','tile':'87079'}
    for x in range(x0,x1,80):
        for z in range(z0,z1,40):
            box(m,stems[kind],x+40,y,z+20,col)


def make_pizza():
    p=Assembly('enormous pepperoni slice')
    layers=[]
    for y,col in [(0,'tan'),(-8,'dark red'),(-16,'yellow')]:
        layer=[]
        for stem,x in [('3544',-30),('3545',30)]:
            layer.append(box(p,stem,x,y,40,col,spin(UP,180)))
        layer.append(box(p,'3032',0,y,-80,col))
        layer.append(box(p,'41770',-80,y,-80,col,spin(UP,180)))
        layer.append(box(p,'41769',80,y,-80,col,spin(UP,180)))
        layers.append(layer)
    box(p,'4477',0,8,-90,'tan')
    box(p,'3020',0,8,-60,'tan')
    box(p,'3020',0,8,0,'tan')
    box(p,'3022',0,8,80,'tan')
    joint=box(p,'14704',0,16,-90,'tan')
    for x in range(-80,81,40):
        box(p,'15068',x,-16,-100,'medium nougat',spin(UP,180))
    studs={(round(c.at[0]),round(c.at[2])) for a in layers[-1] for c in a.stud}
    discs={(-40,-40),(40,-40),(0,0),(0,40),(0,80)}
    tiled=set()
    for z in range(-40,101,40):
        for x in range(-80,81,40):
            cells={(x+dx,z+dz) for dx in (-10,10) for dz in (-10,10)}
            if cells<=studs:
                box(p,'14769' if (x,z) in discs else '3068b',x,-24,z,'red' if (x,z) in discs else 'yellow')
                tiled |= cells
    for x,z in studs-tiled:
        if z>=-60:
            box(p,'98138' if (x,z) in {(-50,-50),(50,-50),(-30,-10),(30,-10)} else '3070b',x,-24,z,'red' if (x,z) in {(-50,-50),(50,-50),(-30,-10),(30,-10)} else 'yellow')
    return p,joint.ball[0]


def fill2(m,x0,x1,z0,z1,y,col):
    for x in range(x0,x1,40):
        for z in range(z0,z1,40):
            box(m,'3003',x+20,y,z+20,col)


def make_rat():
    r=Assembly('gray brown subway rat')
    for x,z in [(-60,-210),(60,-210),(-40,-30),(40,-30)]:
        box(r,'3021',x,-8,z,FUR,spin(UP,90))
        for dx in (-10,10):
            box(r,'2412b',x+dx,-16,z+30,'light nougat',spin(UP,90))
        box(r,'3004',x+(10 if x<0 else -10),-32,z-10,FUR,spin(UP,90))
    box(r,'3028',0,-40,-160,FUR,spin(UP,90))
    fill2(r,-60,60,-280,-40,-64,FUR)
    fill2(r,-40,40,-280,-120,-88,FUR)
    fill2(r,-40,40,-280,-120,-112,FUR)
    box(r,'3020',0,-120,-200,FUR)
    box(r,'3020',0,-128,-200,FUR)
    for z in [-230,-170]: box(r,'3710',0,-120,z,FUR)
    for x in [-20,20]:
        box(r,'93606',x,-136,-240,DARK)
        box(r,'93606',x,-136,-160,DARK,spin(UP,180))
    # Curved side panels soften the haunches and introduce gray fur.
    for sign in [-1,1]:
        h=box(r,'87087',sign*50,-96,-210,FUR,spin(UP,-90 if sign<0 else 90))
        # An outrigger plate below ties the side-stud brick into the belly.
        box(r,'3023b',sign*50,-72,-200,FUR,spin(UP,90))
        r.attach('93606',to=h.open[0],by=('hole',4),orient=spin((0,0,1),-90 if sign<0 else 90),color='dark bluish gray')
    # Square studs inside the head are replaced with side-stud bricks.
    box(r,'3832',0,-72,-20,FUR,spin(UP,90))
    for x in [-30,30]: box(r,'3710',x,-72,-60,FUR,spin(UP,90))
    eyes=[]
    for x in [-30,-10,10,30]:
        for z in [-90,-70,-50,-30]:
            if abs(x)==30 and z==-30:
                eyes.append(box(r,'87087',x,-96,z,FUR,spin(UP,-90 if x<0 else 90)))
            else:
                box(r,'3005',x,-96,z,FUR)
    for x in [-30,-10,10,30]:
        box(r,'50950',x,-120,-50,FUR)
    box(r,'3710',0,-104,-30,FUR)
    for h in eyes:
        rim=r.attach('6141',to=h.open[0],by=('tube',0),color='dark bluish gray')
        r.attach('98138p07',to=rim.stud[0],by=('tube',0),color='white')
    for sgn in [-1,1]:
        h=box(r,'87087',sgn*30,-120,-90,FUR,spin(UP,-90 if sgn<0 else 90))
        spacer=r.attach('6141',to=h.open[0],by=('tube',0),color=FUR)
        ear=r.attach('43898',to=spacer.stud[0],by=('tube',0),color=FUR)
        r.attach('14769',to=ear.open[0],by=('tube',0),color='light nougat')
    # A tapering two-stud muzzle projects over the crust.
    for z in [-10,10,30,50]:
        for x in [-10,10]:
            if z==50:
                h=box(r,'87087',x,-96,z,FUR,spin(UP,-90 if x<0 else 90))
                base=r.attach('4592',to=h.open[0],by=('tube',0),orient=spin((0,0,1),-90 if x<0 else 90),color=FUR)
                r.attach('4593',to=base.hinge[0],by=('hinge',0),yaw=25 if x<0 else -25,color='light bluish gray')
            else: box(r,'3005',x,-96,z,FUR)
    for x in [-10,10]:
        box(r,'50950',x,-120,10,FUR)
    box(r,'3023b',0,-104,30,FUR)
    box(r,'15573',0,-104,50,FUR)
    box(r,'15573',0,-80,70,FUR)
    nose=box(r,'87087',0,-104,70,FUR,spin(UP,180))
    r.attach('98138',to=nose.open[0],by=('tube',0),color='light nougat')
    box(r,'3070b',0,-112,70,FUR)
    # Jaw block on the underside of the muzzle, with a ball concealed in the bite.
    mouth=box(r,'14417',0,-64,70,'black',spin(UP,180))
    # Thin curved whip element becomes the trailing, tapering tail.
    base=box(r,'3024',-10,-8,-270,'reddish brown')
    clip=r.attach('15712',to=base.stud[0],by=('hole',0),color='reddish brown')
    r.attach('88704-f2',to=clip.clip[0],by=('bar',1),orient=spin((1,0,0),90),color='reddish brown')
    return r,mouth.ball[0]


def build():
    scene=Assembly('PIZZA RAT - the midnight commute')
    steps=Assembly('three concrete subway steps')
    # Broad black foundation plates bind the stair columns.
    for x in [-160,0,160]:
        for z in range(-360,401,80):
            box(steps,'3035',x,0,z,'black')
    # Six concrete courses form three stair levels.
    for level in range(6):
        front=400 if level<2 else 280 if level<4 else 0
        y=-24*(level+1)
        if level % 2 == 0:
            rect(steps,-240,240,-400,front,y,'brick',GRAY)
        else:
            # Half-brick offsets in both axes bond all foundation sections.
            columns=[(-220,40)]+[(x,80) for x in range(-160,161,80)]+[(220,40)]
            for x,width in columns:
                for z in range(-380,front-20,40):
                    box(steps,'3001' if width==80 else '3003',x,y,z+20,GRAY)
                for z in [-390,front-10]:
                    box(steps,'3010' if width==80 else '3004',x,y,z,GRAY)
    # Tread plates bind courses; weathered concrete tiles form large slabs.
    for back,front,y in [(-400,0,-152),(0,280,-104),(280,400,-56)]:
        rect(steps,-240,240,back,front,y,'plate',GRAY)
        for x in range(-220,221,40):
            for z in range(back+20,front,40):
                def bare(sx,sz):
                    if sx==-210 and sz in [-330,-150,30,210]: return True
                    if back>=0: return False
                    for px,pz in [(-60,-250),(60,-250),(-40,-70),(40,-70)]:
                        if abs(sx-px)<20 and abs(sz-pz)<30: return True
                    return (sx==-10 and sz==-310) or (sx==-210 and sz in [-330,-150,30,210])
                cells=[(x+dx,z+dz) for dx in [-10,10] for dz in [-10,10]]
                if any(bare(*c) for c in cells):
                    for sx,sz in cells:
                        if not bare(sx,sz): box(steps,'3070b',sx,y-8,sz,GRAY)
                else:
                    col=DARK if (x*13+z*7)%131==0 else GRAY
                    if z==front-20:
                        box(steps,'3069b',x,y-8,z-10,col)
                        box(steps,'3069b',x,y-8,z+10,'yellow')
                    else: box(steps,'3068b',x,y-8,z,col)
    # Black tubular guardrails identify the municipal stairway.
    for floor,z0,z1 in [(-152,-330,-150),(-104,30,210)]:
        clips=[]
        for z in [z0,z1]:
            for n in range(1,5):
                box(steps,'3062b',-210,floor-24*n,z,'black')
            clips.append(box(steps,'15712',-210,floor-104,z,'black'))
        steps.attach('27328',to=clips[0].clip[0],by=('bar',0),orient=spin(UP,90),color='black')
    scene.add(steps)
    rat,jaw=make_rat()
    placed_rat=scene.add(rat,pose=move(0,-152,-40))
    pizza,bite=make_pizza()
    # Aim the tip down toward the second tread, while the joint stays in the jaw.
    scene.attach(pizza,to=placed_rat.connector(jaw),by=bite,orient=spin((1,0,0),-(math.degrees(math.asin(100/math.hypot(230,12)))+math.degrees(math.atan2(12,230)))),color='yellow')
    return scene


if __name__=='__main__':
    model=build()
    assert 400 <= len(parts(model)) <= 4000
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=215, el=30, width=1600, height=1100)

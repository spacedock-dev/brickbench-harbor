"""The Sword Throne: a clip-mounted blade fan over a three-step stone dais."""
from pathlib import Path

from brickagent import Assembly, ID, spin, connectors, check, view

X=(1,0,0)
Y=(0,1,0)
Z=(0,0,1)


def build():
    model = Assembly('Throne and dais')
    contacts = []
    # Track the exposed stud grid. Every structural and surface part is seated
    # by a real connector rather than by its bounding box.
    grid = {}
    def remember(p):
        for c in p.stud:
            grid[tuple(round(v,6) for v in c.at)] = c
        return p
    remember(model.add('91405', color='black'))

    def seated(stem, x, y, z, color='dark bluish gray', orient=ID):
        for kind,index,h in [(kind,i,c) for kind in ('hole','tube') for i,c in enumerate(connectors(stem,kind))]:
            delta=orient.dir(h.at)
            key=(round(x+delta[0],6),round(y+delta[1],6),round(z+delta[2],6))
            if key in grid:
                target=grid[key]
                break
        else:
            raise ValueError(f'No stud for {stem} at {(x,y,z)}')
        p=model.attach(stem,to=target,by=(kind,index),orient=orient,color=color)
        for c in [*p.hole,*p.tube]:
            grid.pop(tuple(round(v,6) for v in c.at),None)
        return remember(p)

    # Each rise is two plates; tread depth is two studs. The rear edges align.
    for row_count, front, ys in [(7,140,(-8,-16)),(6,100,(-24,-32)),(5,60,(-40,-48))]:
        for y in ys:
            for n in range(row_count):
                seated('2445',0,y,front-40*n)

    # Three broad, smooth treads, with staggered joints and varied stone tones.
    for level,(y,z) in enumerate([(-24,140),(-40,100),(-56,60)]):
        if level==1:
            for x in (-100,100):
                seated('3068b',x,y,z,'light bluish gray')
            for x in (-40,40):
                seated('87079',x,y,z,'light gray' if x==40 else 'light bluish gray')
        else:
            for x in (-80,0,80):
                seated('87079',x,y,z,'light gray' if level==0 and x==-80 else 'light bluish gray')

    # Thin framed plinth, outside the raised stonework.
    for x in (-80,0,80):
        seated('2431',x,-8,-150)
    for x in (-150,-130,130,150):
        for z in (-120,-40,40,120):
            seated('2431',x,-8,z,orient=spin(Y,90))
    for x in range(-110,111,20):
        seated('3070b',x,-8,-130)

    # Seat: four black feet and a solid, tiled, four-stud-wide pan.
    for x in (-30,30):
        for z in (-30,10):
            seated('3005',x,-72,z,'black')
            seated('3005',x,-96,z,'black')
    seated('3031',0,-104,0,'black') # plate 4x4
    seated('87079',0,-112,20,'black')
    seated('2431',0,-112,-10,'black')
    seated('3010',0,-128,-30,'black')
    for x in (-20,20):
        seated('2412b',x,-136,-30,'pearl dark gray')

    # Tall concealed rear frame, carrying two overlapping ranks of swords.
    # Its staggered rows give the blades separate depths while their silhouettes overlap.
    back_studs = {}
    for x in (-50,50):
        for z in (-110,-90):
            for y in (-72,-96,-120,-144):
                stem = '87087' if z == -110 else '3005'
                post = seated(stem,x,y,z,'black')
                if z == -110:
                    back_studs[x,y] = post.open[0]
    # Four metal bands close the rear of the chair, with a small joint between each.
    for y in (-72,-96,-120,-144):
        panel = model.attach('6636',to=back_studs[-50,y],by=('hole',0),orient=spin(X,90),color='pearl dark gray')
        contacts.append((panel.hole[5],back_studs[50,y]))
    seated('3034',0,-152,-100,'black')
    rear = seated('3035',0,-160,-100,'black')
    # Lower forward rank: a narrower cross-member on independent rear columns.
    for x in (-30,30):
        for y in (-72,-96,-120):
            seated('3005',x,y,-70,'black')
    fore = seated('3795',0,-128,-60,'black') # 2x6 plate

    def fan_sword(support,x,z,a,color,depth=0):
        h=model.attach('15712',to=support.stud.near((x,support.pose.t[1],z)),by=('hole',0),color='black')
        # The sword's pommel clip takes only the final 2 LDU of this bar.
        # Keeping the rest of the bar behind the sword avoids crossing its solid pommel.
        b=model.attach('87994',to=h.clip[0],by=('bar',0),orient=spin(X,90),slide=depth,color='black')
        return model.attach('59',to=b.bar[0],by=('clip',1),orient=spin(Z,a)@spin(Y,90),slide=-29,color=color)

    for i in range(8):
        x=-70+20*i
        z=-120 if i%2==0 else -80
        a=(i-3.5)*6
        direction=90 if i<4 else -90
        source=0 if i<4 else 1
        hinge_base=model.attach('3937',to=rear.stud.near((x,-160,z+10)),by=('hole',source),orient=spin(Y,direction),color='black')
        hinge_top=model.attach('3938',to=hinge_base.hinge[0],by=('hinge',0),orient=spin(Z,a)@spin(Y,direction),color='black')
        clip=model.attach('4085c',to=hinge_top.open[source],by=('hole',0),orient=spin(Z,a)@spin(Y,180),color='black')
        model.attach('18031',to=clip.clip[0],by=('bar',0),orient=spin(Z,a)@spin(Y,90),color='pearl dark gray')
    for i in range(4):
        fan_sword(fore,-30+20*i,-70 if i%2==0 else -50,(i-1.5)*5,'pearl dark gray',-20)

    # Front side standards. Each is clad with a down-pointing sword that reads as a leg.
    for x in (-50,50):
        for y in (-72,-96,-120):
            seated('3005',x,y,30,'black')
        h=seated('4085c',x,-128,30,'black',spin(Y,180))
        model.attach('3847',to=h.clip[0],by=('bar',1),orient=spin(Z,180)@spin(Y,90),color='pearl dark gray')
        # Cap the visible top of the standard.
        seated('3024',x,-136,30,'black')
        seated('3070b',x,-144,30,'black')

    # Flat shortswords form the arm rails, attached by their hollow pommels
    # to outward-facing SNOT studs on the rear standards.
    arm_orient=spin(Y,-90)@spin(Z,90)
    for x in (-50,50):
        for y in (-72,-96,-120):
            seated('3005',x,y,-30,'black')
        seated('3024',x,-128,-30,'black')
        seated('3024',x,-136,-30,'black')
        p=seated('87087',x,-160,-30,'black',spin(Y,180))
        model.attach('3847',to=p.open[0],by=('post',2),orient=arm_orient,color='pearl dark gray')

    # Flagstones on every exposed part of the upper landing. Tiles use the
    # remaining studs, with modest variation and a narrow dark edge.
    for z in range(-110,51,20):
        for x in range(-110,111,20):
            key=(x,-48,z)
            if key not in grid: continue
            shade='dark bluish gray' if abs(x)==110 or z==-110 else 'light bluish gray'
            if shade=='light bluish gray' and ((x+110)//20+3*(z+110)//20)%11==3:
                shade='light gray'
            # Wide tiles make the floor calm and masonry-like, not a field of studs.
            if (x+20,-48,z) in grid and abs(x)!=110 and abs(x+20)!=110:
                seated('3069b',x+10,-56,z,shade)
            else:
                seated('3070b',x,-56,z,shade)
    # Face the standard BrickAgent camera; the MPD retains this assembly.
    scene = Assembly('The Sword Throne')
    placed = scene.add(model,pose=spin(Y,180))
    scene.extra_contacts = tuple((placed.connector(a),placed.connector(b)) for a,b in contacts)
    return scene


if __name__ == '__main__':
    throne=build()
    check(throne,contacts=throne.extra_contacts)
    directory = Path(__file__).resolve().parent
    throne.write(directory / 'model.mpd')
    view(throne,directory / 'preview.png',az=25,el=22)

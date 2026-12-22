"""Pop-Up Buccaneer: a display model with twelve captive toy swords."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    model = Assembly('Pop-Up Buccaneer')
    placed = []

    def put(stem, xyz, color, rot=ID):
        """Seat grid parts using an exact connector whenever there is support."""
        pose = move(*xyz) @ rot
        for hole in connectors(stem, 'hole'):
            goal = pose(hole.at)
            axis = pose.dir(hole.axis)
            for support in reversed(placed):
                for kind in ('stud', 'open'):
                    for stud in getattr(support, kind):
                        if max(abs(a-b) for a,b in zip(stud.at, goal)) < 1e-7 and max(abs(a-b) for a,b in zip(stud.axis, axis)) < 1e-7:
                            p = model.attach(stem, to=stud, by=(hole.type, hole.index), orient=rot, color=color)
                            placed.append(p)
                            return p
        p = model.add(stem, pose=pose, color=color)
        placed.append(p)
        return p

    # Two overlapping layers and an internal floor tie all four curved quarters.
    for layer in range(2):
        y = -8*layer
        r = spin(UP, 90*layer)
        put('3029', (0,y,0), 'dark brown', r)
        for sign in (-1,1):
            p = r((0,0,80*sign))
            put('3031', (p[0],y,p[2]), 'dark brown', r)
        for angle in (0,90,180,270):
            q = spin(UP,angle)
            p = q((80,0,-80))
            put('30565', (p[0],y,p[2]), 'dark brown', q)
    put('41539',(0,-16,0),'reddish brown')

    # Hollow barrel, with three narrow sword slots on each cardinal side.
    slots = {1:-30, 3:10, 5:-10}
    sword_colors = ('red','blue','green','yellow')
    for row in range(8):
        y = -32-24*row
        hoop = row in (0,4,7)
        brown = 'dark brown' if hoop else 'reddish brown'
        for angle in (0,90,180,270):
            q = spin(UP,angle)
            p = q((40,0,-40))
            put('48092',(p[0],y,p[2]),brown,q)
            def side(stem, x, yy, rad, c, rotation=ID):
                p = q((x,0,-rad))
                return put(stem,(p[0],yy,p[2]),c,q @ rotation)
            if row not in slots:
                wall = side('30414' if row==4 else '3010',0,y,110,brown)
                if row==4:
                    for idx in range(4):
                        model.attach('98138',to=wall.open[idx],by=('tube',0),orient=q @ spin((1,0,0),90),color='pearl gold' if idx in (0,3) else 'dark brown')
            else:
                slot = slots[row]
                side('3710',0,y+16,110,brown)
                # Two plate layers leave a 1-stud wide, 2-plate high aperture.
                remain = [-30,-10,10,30]
                remain.remove(slot)
                for yy in (y+8,y):
                    if slot == -30:
                        side('3623',10,yy,110,brown)
                    elif slot == 30:
                        side('3623',-10,yy,110,brown)
                    else:
                        pair = [-30,-10] if slot==10 else [10,30]
                        side('3023',sum(pair)/2,yy,110,brown)
                        side('3024',30 if slot==10 else -30,yy,110,brown)
                c = sword_colors[(angle//90 + (row-1)//2)%4]
                # A flat toy blade enters the actual opening; its hilt stays outside.
                side('3460',slot,y+8,140,c,spin(UP,-90))
                side('2431',slot,y,100,c,spin(UP,-90))
                side('3070b',slot,y,150,c)
                side('3623',slot,y,170,c)
                side('63864',slot,y-8,170,c)
                side('1748',slot,y,200,c,spin(UP,-90))

    # Tiled lip keeps the top open and gives the barrel a finished silhouette.
    for angle in (0,90,180,270):
        q = spin(UP,angle)
        p = q((40,0,-40))
        put('27507',(p[0],-208,p[2]),'dark brown',q)
        p = q((0,0,-110))
        put('2431',(p[0],-208,p[2]),'dark brown',q)

    # Hidden rigid pedestal supports the bust without showing legs or a body.
    for y in range(-40,-209,-24):
        put('3003',(0,y,0),'reddish brown')
    put('3035',(0,-216,0),'dark blue')
    put('2456',(0,-240,0),'dark blue')
    put('3009',(0,-240,30),'dark blue')
    for x in (-40,0,40):
        collar = put('11211',(x,-240,-30),'dark blue')
        for idx in range(2):
            c = 'red' if x==0 else 'white'
            model.attach('25269' if x!=0 else '3070b',to=collar.open[idx],by=('hole',0),orient=spin((1,0,0),90) @ spin(UP,180 if x<0 else 0),color=c)
    for x in (-80,80):
        for z in (-20,20):
            put('3023',(x+10 if x<0 else x-10,-224,z),'dark blue',spin(UP,90))
            put('15068',(x,-216,z),'dark blue',spin(UP,-90 if x<0 else 90))

    # Six-stud wide head: front studs use a regular 20-LDU facial grid.
    face = {}
    for y in (-280,-320):
        for x in (-40,0,40):
            p = put('22885',(x,y,-30),'yellow')
            for s in p.open:
                face[tuple(round(v,6) for v in s.at)] = s
        # The back and the center fill the same 5-plate course.
        for yy,stem in ((y+16,'3001'),(y+8,'3020'),(y,'3020')):
            put(stem,(0,yy,0),'yellow')
        for yy,stem in ((y+16,'3009'),(y+8,'3666'),(y,'3666')):
            put(stem,(0,yy,30),'yellow')
        # Side cheeks, studded outward, with a smooth curved skin.
        for x in (-50,50):
            q = spin(UP,90 if x>0 else -90)
            p = put('22885',(x,y,0),'yellow',q)
            outer = spin((0,0,1),90 if x>0 else -90)
            if y == -280:
                skin = model.attach('15068',to=p.open[2],by=('hole',2),orient=outer @ spin(UP,90 if x>0 else -90),color='yellow')
            elif x>0:
                sideface = outer @ spin(UP,90)
                strap = model.attach('3710',to=p.open[0],by=('hole',1),orient=sideface,color='black')
                skin = model.attach('3069b',to=p.open[2],by=('hole',0),orient=sideface,color='yellow')
                tails = []
                for idx in (2,3):
                    tails.append(model.attach('49668',to=strap.stud[idx],by=('hole',0),orient=sideface,color='red'))
                model.attach('1748',to=tails[0].stud[0],by=('hole',0),orient=sideface,color='red')
            else:
                skin = model.attach('3068b',to=p.open[2],by=('hole',1),orient=outer,color='yellow')
            placed.append(skin)

    front = spin((1,0,0),90)
    def facial(stem,x,y,c,orientation=front,by=('hole',0)):
        p = model.attach(stem,to=face[(float(x),float(y),-40.0)],by=by,orient=orientation,color=c)
        placed.append(p)
        return p
    # Broad smiling mouth, white teeth recessed between black corners.
    mouth = facial('3710',-30,-270,'black')
    model.attach('3069b',to=mouth.stud[1],by=('hole',0),orient=front,color='white')
    model.attach('25269',to=mouth.stud[0],by=('hole',0),orient=front,color='white')
    model.attach('25269',to=mouth.stud[3],by=('hole',0),orient=front @ spin(UP,180),color='white')
    # Thick black mustache: curved halves curl outward from the nose.
    facial('29119',-30,-290,'black',front @ spin(UP,-90),('hole',1))
    facial('29120',30,-290,'black',front @ spin(UP,90),('hole',1))
    # Eye, circular patch and a black strap across the temple.
    facial('98138p07',-30,-310,'white',by=('tube',0))
    bridge = facial('15573',-10,-310,'yellow')
    model.attach('22388',to=bridge.open[0],by=('hole',0),orient=front,color='yellow')
    facial('98138',30,-310,'black',by=('tube',0))
    facial('3070b',50,-310,'black')

    # Cover unused facial studs with warm yellow skin.
    for x,y in ((-50,-310),(-50,-290),(50,-290),(-50,-270),(50,-270),(-50,-250),(-30,-250),(-10,-250),(10,-250),(30,-250),(50,-250)):
        facial('3070b',x,y,'yellow')

    # Red cloth cap and the knot/tails at the back of the bandanna.
    put('3032',(0,-328,0),'red')
    for x in (-40,0,40):
        for z in (-20,20):
            put('30602',(x,-328,z),'red',spin(UP,0 if z<0 else 180))
    return model


if __name__ == '__main__':
    result = build()
    check(result)
    output = Path(__file__).resolve().parent
    result.write(output / 'model.mpd')
    view(result, output / 'preview.png', az=25, el=18)
    view(result, output / 'back.png', az=210, el=25)

"""The Saltwater Poppet: a small, deliberately wonky pirate doll."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, parts
import numpy as np

FRONT = spin((1, 0, 0), 90)


def build():
    m = Assembly('The Saltwater Poppet')
    placed = []

    def put(stem, x, y, z, color, orient=ID):
        """Seat structural layers on an exact existing stud whenever available."""
        pose = move(x, y, z) @ orient
        for h in connectors(stem, 'hole') + connectors(stem, 'tube'):
            hp = pose(h.at)
            for old in reversed(placed):
                for kind in ('stud', 'open'):
                    for s in getattr(old, kind):
                        if np.linalg.norm(np.array(s.at) - hp) < 1e-7 and np.dot(pose.dir(h.axis), s.axis) > .999:
                            p = m.attach(stem, to=s, by=(h.type, h.index), orient=orient, color=color)
                            placed.append(p)
                            return p
        p = m.add(stem, pose=pose, color=color)
        placed.append(p)
        return p

    def front(stem, holder, color, by=('hole', 0), yaw=0, orient=None, index=0):
        p = m.attach(stem, to=next(c for c in holder.open if c.axis[2] > .99), by=by, orient=orient, yaw=yaw if orient is None else 0, color=color)
        placed.append(p)
        return p

    # Small black plinth, warm brass rim, and a worn wooden deck.
    base = put('41539', 0, 0, 0, 'black')
    rim = put('41539', 0, -8, 0, 'dark tan')
    deck = put('3958', 0, -16, 0, 'reddish brown')
    for z in (-70,70):
        put('2431', -40,-16,z,'black')
        put('2431', 40,-16,z,'black')
    for x in (-70,70):
        put('2431',x,-16,0,'black',spin(UP,90))
        for z in (-50,50):
            put('3070b',x,-16,z,'black')
    # Deck boards leave exact openings for the soles.
    for z in (-50,50):
        for x in (-40,0,40):
            if z == -50 and x < 40:
                put('3070b',x-10 if x==-40 else x+10,-24,z,'dark brown')
            else: put('3069b',x,-24,z,'dark brown')
    for x in (-50,50):
        put('2431',x,-24,0,'reddish brown',spin(UP,90))
    # Left boot has a longer toe; the right is patched and one plate shorter at the toe.
    put('3020',-20,-24,-20,'black',spin(UP,90))
    put('3069b',-20,-32,-50,'dark brown')
    put('3021',20,-24,-10,'black',spin(UP,90))
    left = put('3003',-20,-48,20,'dark brown')
    right = put('3003',20,-48,20,'black')
    put('15068',-20,-24,-20,'dark brown')
    put('15068',20,-24,-20,'black')
    put('3022',-20,-56,20,'reddish brown')
    put('3022',20,-56,20,'dark brown')
    # A connected waist bridges the two stumpy boots.
    waist = put('3020',0,-64,0,'dark brown')
    # Three layers of coat: ragged tails, belted waist, little shoulders.
    rows = {}
    coat_back = {}
    for y in (-88,-112,-136):
        for x in (-30,-10,10,30):
            rows[x,y] = put('26604' if y == -136 and abs(x)==30 else '87087',x,y,-10,'dark brown', spin(UP,-90) if y == -136 and x == -30 else ID)
        put('3010',0,y,10,'dark brown')
        coat_back[y] = put('30414',0,y,30,'dark brown',spin(UP,180))
    # Lower coat tails and linen shirt.
    for x in (-30,30):
        front('11477',rows[x,-88],'reddish brown',by=('hole',1),orient=FRONT @ spin(UP,180))
    for x in (-10,10):
        front('3070b',rows[x,-88],'dark red',orient=FRONT)
    # A skew waist belt and brass buckle, sitting proud of the coat.
    belt_mount = front('3024',rows[-30,-112],'dark brown',orient=FRONT)
    belt = m.attach('3710',to=belt_mount.stud[0],by=('hole',0),yaw=7,color='reddish brown')
    for i in (1,2,3):
        m.attach('3070b',to=belt.stud[i],by=('hole',0),color='reddish brown')
    buckle = m.attach('3024',to=belt.stud[0],by=('hole',0),color='pearl gold')
    m.attach('98138',to=buckle.stud[0],by=('tube',0),color='black')
    # Linen beneath two lapels, and a diagonal baldric.
    for x in (-10,10): front('3070b',rows[x,-136],'tan',orient=FRONT)
    for x in (-30,):
        front('54200',rows[x,-136],'reddish brown',orient=FRONT @ spin(UP,180 if x<0 else 0))
    baldric_mount = front('3024',rows[30,-136],'dark brown',orient=FRONT)
    baldric_mount = m.attach('3024',to=baldric_mount.stud[0],by=('hole',0),color='dark brown')
    baldric_mount = m.attach('3024',to=baldric_mount.stud[0],by=('hole',0),color='dark brown')
    baldric = m.attach('3710',to=baldric_mount.stud[0],by=('hole',3),yaw=-55,color='black')
    for i in (1,): m.attach('3070b',to=baldric.stud[i],by=('hole',0),color='black')
    lower_mount = m.attach('6141',to=baldric.stud[0],by=('tube',0),color='black')
    m.attach('3069b',to=lower_mount.stud[0],by=('hole',0),orient=FRONT @ spin(UP,12),color='dark tan')
    # Short sleeves extend sideways with tiny mitten hands.
    for x,side in ((-30,0),(30,1)):
        sh = rows[x,-136]
        sleeve = m.attach('3062b',to=sh.open[side],by=('tube',0),color='dark brown')
        cuff = m.attach('6141',to=sleeve.open[0],by=('tube',0),color='dark tan')
        palm = m.attach('18674',to=cuff.stud[0],by=('tube',0),color='tan')
        m.attach('98138',to=palm.open[0],by=('tube',0),color='tan')
    # Coat seams, a worn patch, and a crooked belt continue around the back.
    rear_orient = spin((1,0,0),-90)
    for x in (-30,30):
        holder = coat_back[-136].open.near((x,-126,40))
        mount = m.attach('3024',to=holder,by=('hole',0),color='dark brown')
        m.attach('3069b',to=mount.stud[0],by=('hole',0),orient=rear_orient @ spin(UP,90),color='reddish brown')
    for x in (-10,10):
        mount = m.attach('3024',to=coat_back[-112].open.near((x,-102,40)),by=('hole',0),color='dark brown')
        m.attach('3069b',to=mount.stud[0],by=('hole',0),orient=rear_orient @ spin(UP,90),color='dark tan' if x<0 else 'dark brown')
        m.attach('3070b',to=coat_back[-136].open.near((x,-126,40)),by=('hole',0),color='dark brown')
    mount = m.attach('3024',to=coat_back[-88].open.near((-30,-78,40)),by=('hole',0),color='dark brown')
    mount = m.attach('3024',to=mount.stud[0],by=('hole',0),color='dark brown')
    m.attach('2431',to=mount.stud[0],by=('hole',0),orient=rear_orient @ spin(UP,-5),color='reddish brown')
    # Shoulder cap, small neck, then the oversized head.
    put('3031',0,-144,0,'dark brown')
    put('3022',0,-152,0,'tan')
    headplate = put('3032',0,-160,0,'dark brown')
    face = {}
    sides = {}
    for y,c in ((-184,'tan'),(-208,'tan'),(-232,'red')):
        for x in (-50,-30,-10,10,30,50):
            face[x,y] = put('26604' if abs(x)==50 else '87087',x,y,-30,c,spin(UP,-90) if x == -50 else ID)
        for z in (-10,10): put('3009',0,y,z,'dark brown')
        for x in (-40,0,40):
            sides[x,y] = put('11211',x,y,30,'dark brown',spin(UP,180))
    # Face planes: cloth cheeks, black button eyes, blunt nose, and moustache.
    for x in (-50,50):
        front('54200',face[x,-208],'tan',orient=FRONT @ spin(UP,180))
        front('54200',face[x,-184],'dark tan',orient=FRONT @ spin(UP,180))
    for x in (-30,30):
        cheek = front('3024',face[x,-208],'tan',orient=FRONT)
        m.attach('98138',to=cheek.stud[0],by=('tube',0),color='black')
        front('3070b',face[x,-184],'tan',orient=FRONT)
    for x in (-10,10):
        front('54200',face[x,-208],'dark tan',orient=FRONT)
        pass  # moustache is mounted on the braid clip below
    # A broad crimson cloth band with irregular top contours.
    for x in (-30,-10,10,30):
        front('3070b',face[x,-232],'red',orient=FRONT)
    cap = put('3032',0,-240,0,'dark brown')
    for x in (-50,-30,-10,10,30,50):
        put('11477',x,-240,-20,'black' if x in (-30,-10) else 'dark brown')
    for x in (-40,0,40):
        put('15068',x,-240,20,'dark brown' if x==0 else 'black',spin(UP,180))
    # Downward, irregular dark locks with sparse tiny beads.
    for sign in (-1,1):
        h = face[sign*50,-232]
        side = 0 if sign < 0 else 1
        rotation = spin((0,0,1),90) if sign > 0 else spin((0,0,1),-90) @ spin(UP,180)
        side_mount = m.attach('6141',to=h.open[side],by=('tube',0),color='dark brown')
        strand = m.attach('3710',to=side_mount.stud[0],by=('hole',0),orient=rotation,color='black')
        for i in range(4):
            m.attach('54200' if i in (1,3) else '98138',to=strand.stud[i],by=('hole',0) if i in (1,3) else ('tube',0),yaw=90 if i==1 else -90,color='dark brown')
        mount = front('3024',h,'black',orient=FRONT)
        mount = m.attach('3024',to=mount.stud[0],by=('hole',0),color='black')
        dread = m.attach('3710',to=mount.stud[0],by=('hole',0),orient=FRONT @ spin(UP,-90),color='black')
        for i in range(4):
            m.attach('98138',to=dread.stud[i],by=('tube',0),color='pearl gold' if i==2 and sign<0 else 'dark tan' if i==1 and sign>0 else 'dark brown')
    # The back is a curtain of locks with varied lengths and faceted ends.
    for x in (-40,0,40):
        h = sides[x,-232]
        for i in (0,1):
            mount = m.attach('6141',to=h.open[i],by=('tube',0),color='dark brown')
            length = 3 if (x,i) in ((-40,0),(0,1)) else 4
            lock = m.attach('3623' if length==3 else '3710',to=mount.stud[0],by=('hole',0),orient=spin((1,0,0),-90) @ spin(UP,90),color='black')
            if (x,i) == (40,0): knot_support = lock.stud[1]
            for j in range(length):
                if (x,i,j) == (40,0,1): continue
                m.attach('54200' if j == length-1 else '98138',to=lock.stud[j],by=('hole',0) if j==length-1 else ('tube',0),color='dark tan' if (x,i,j)==(0,0,1) else 'dark brown',yaw=180)
    # Crimson side knot and two cloth ends, on the rear-right strand.
    knot = m.attach('6141',to=knot_support,by=('tube',0),color='red')
    knot = m.attach('6141',to=knot.stud[0],by=('tube',0),color='red')
    knot = m.attach('6141',to=knot.stud[0],by=('tube',0),color='red')
    tails = m.attach('3023',to=knot.stud[0],by=('hole',0),orient=spin((1,0,0),-90),color='red')
    for i in (0,1):
        m.attach('11477',to=tails.stud[i],by=('hole',1),orient=spin((1,0,0),-90),color='red')
    # Beard braids hang forward of the torso, tied with pale and brass beads.
    for x in (-10,10):
        mount = front('3024',face[x,-184],'dark brown',orient=FRONT)
        clip = m.attach('15712',to=mount.stud[0],by=('hole',0),color='dark brown')
        rod = m.attach('87994',to=clip.clip[0],by=('bar',0),orient=ID,slide=30,color='dark brown')
        # Bar direction is vertical; six closely packed rings form a narrow braid.
        for offset,c in ((10,'dark brown'),(18,'black'),(26,'dark brown'),(34,'black'),(42,'dark tan'),(50,'pearl gold')):
            m.attach('85861',to=rod.bar[0],by=('clip',0),orient=ID,slide=30-offset,color=c)
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=20, el=15)

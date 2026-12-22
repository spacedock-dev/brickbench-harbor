"""Midnight Birthday — an open-front pizzeria and security-office LEGO diorama."""
from pathlib import Path

from brickagent import Assembly, ID, UP, at, spin, connectors, compatible, check, view


class Builder:
    """Seat ordinary masonry exactly, recording its first stud connection."""
    def __init__(self, title):
        self.model = Assembly(title)
        self.studs = {}

    @staticmethod
    def key(p):
        return tuple(round(a, 7) for a in p)

    def remember(self, occurrence):
        for kind in ('stud', 'open'):
            for c in occurrence.connectors(kind):
                self.studs.setdefault(self.key(c.at), []).append(c)
        return occurrence

    def put(self, stem, x=0, z=0, h=0, color='white', rot=ID):
        pose = at(x=x, y=-h, z=z) @ rot
        result = None
        for kind in ('hole', 'tube'):
            for c in connectors(stem, kind):
                for target in self.studs.get(self.key(pose(c.at)), ()):
                    if compatible(target, c) and all(abs(a-b)<1e-7 for a,b in zip(pose.dir(c.axis), target.axis)):
                        result = self.model.attach(stem, to=target, by=c, orient=rot, color=color)
                        break
                if result is not None: break
            if result is not None: break
        if result is None:
            result = self.model.add(stem, pose=pose, color=color)
        return self.remember(result)

    def on(self, stem, target, color, by=None, **options):
        return self.remember(self.model.attach(stem, to=target, by=by, color=color, **options))


def performer(kind):
    colors = {'bear':('reddish brown','tan'), 'rabbit':('dark purple','lavender'), 'chicken':('yellow','orange')}
    body, accent = colors[kind]
    b = Builder('Animatronic '+kind)
    # Oversized feet, exposed ankle and elbow rings, separate shin housings.
    for x in (-1.5,1.5):
        b.put('3023',x,0,1,accent,spin(UP,90))
        b.put('3005',x,.5,4,body)
        b.put('6141',x,.5,5,'black')
        b.put('3005',x,.5,8,body)
    b.put('3020',0,0,9,body)
    b.put('3001',0,0,12,body)
    chest=[]
    for x in (-1,1):
        chest.append(b.put('11211',x,-.5,15,body))
    b.put('3010',0,.5,15,body)
    for x in (-2.5,2.5):
        b.put('3062b',x,.5,8,accent)
        b.put('87087' if kind=='rabbit' and x<0 else '3005',x,.5,11,body)
        b.put('6141',x,.5,12,'black')
        b.put('3005',x,.5,15,body)
    b.put('3666',0,.5,16,body)
    b.put('3710',0,-.5,16,body)
    # SNOT belly/bib, then a dark bow tie on top.
    bibcolor = 'white' if kind=='chicken' else accent
    bib=[]
    for holder in chest:
        bib.append(b.on('3023',holder.open[0],bibcolor,by=('hole',0)))
    # Mechanical collar and broad, square robot head.
    b.put('4032a',0,0,17,'dark bluish gray')
    mouth=[]
    for x in (-1,1):mouth.append(b.put('11211',x,-.5,20,body))
    b.put('3010',0,.5,20,body)
    face=[]
    for x in (-1.5,-.5,.5,1.5):
        face.append(b.put('87087',x,-.5,23,body))
    b.put('3010',0,.5,23,body)
    b.put('3020',0,0,24,body)
    for holder in (face[0],face[3]):
        b.on('98138p07',holder.open[0],'white',by=('tube',0))
    # A projecting muzzle and teeth sit below the eye line; a small centered nose above.
    if kind=='chicken':
        for holder in (face[1],face[2]):
            b.on('54200',holder.open[0],'orange',by=('hole',0))
        for holder in mouth:
            b.on('3069b',holder.open[0],'orange',by=('hole',0))
    else:
        muzzle=b.on('3794b',face[1].open[0],accent,by=('hole',0))
        b.on('98138',muzzle.open[0],'black',by=('tube',0))
        for holder in mouth:
            lip=b.on('3023',holder.open[0],accent,by=('hole',0))
            b.on('2412b',lip.stud[0],'white',by=('hole',0))
    if kind=='bear':
        # Top hat with broad brim and crown; ears beside it.
        b.put('3020',0,0,25,'black')
        b.put('3003',0,0,28,'black')
        b.put('3068b',0,0,29,'black')
        for x in (-1.5,1.5):
            ear=b.put('87087',x,.5,28,body)
            b.on('98138',ear.open[0],accent,by=('tube',0))
        for holder in bib:
            b.on('54200',holder.stud[1],'black',by=('hole',0))
    elif kind=='rabbit':
        # Tall, separated ears with light inner faces.
        for x in (-1.5,1.5):
            b.put('3005',x,.5,27,body)
            e=b.put('87087',x,.5,30,body)
            b.on('3070b',e.open[0],accent,by=('hole',0))
            b.put('3070b',x,.5,31,body)
        for holder in bib:
            b.on('54200',holder.stud[1],'red',by=('hole',0))
        hand = next(p for p in b.model.children if p.what=='87087' and p.pose.t==(-50.,-88.,10.))
        grip=b.on('3062b',hand.open[0],'dark purple',by=('tube',0))
        b.on('11640',grip.open[0],'red',by=('post',0),orient=ID)
    else:
        # Upright crest feathers.
        for x in (-.5,.5):
            b.put('4589',x,.5,27,'yellow')
        # Bib has two colored buttons / party-print accent.
        for holder in bib:
            b.on('98138',holder.stud[1],'magenta',by=('tube',0))
    return b.model


def birthday_table(index):
    b=Builder('Birthday table '+str(index))
    # 8x4 tabletop, firmly supported by two chunky trestles.
    for x in (-2,2):
        b.put('3003',x,0,3,'light bluish gray')
        b.put('3003',x,0,6,'light bluish gray')
    top=b.put('3035',0,0,7,'white')
    # Red table runners and a white tabletop with anchors for the party accessories.
    for x in (-3.5,3.5):
        b.put('2431',x,0,8,'red',spin(UP,90))
    for x in (-2,0,2):
        for z in (-1,1):
            b.put('3022',x,z,8,'white')
    # Pizza, birthday cake, drinks and conical party hats.
    b.put('4150p02',-2,0,9,'tan')
    b.put('4032a',1,0,9,'reddish brown')
    cake=b.put('4032a',1,0,10,'white')
    candle=b.on('3062b',cake.stud[0],'bright light blue',by=('tube',0))
    b.on('4589',candle.open[0],'trans orange',by=('tube',0))
    b.put('3899',-1.5,1.5,11,'trans light blue')
    b.put('3899',2.5,-1.5,11,'trans light blue')
    b.put('4589',-.5,-1.5,11,'dark purple')
    b.put('4589',2.5,1.5,11,'bright light blue')
    # Benches are separate, attached to the floor in the completed scene.
    return b.model


def guard():
    fig=Assembly('Cowering night guard')
    hips=fig.add('3815b',color='dark blue')
    right=fig.attach('3816c',to=hips.hinge[0],by=('hinge',0),yaw=270,color='dark blue')
    fig.attach('3817c',to=hips.hinge[1],by=('hinge',0),yaw=90,color='dark blue')
    torso=fig.attach('973p7r',to=hips.fixed[1],by=('fixed',0),color='light bluish gray')
    for stem,i,angle in [('3818',0,120),('3819',1,240)]:
        arm=fig.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='light bluish gray')
        fig.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=fig.attach('3626cp80',to=torso.pin[0],by=('socket',0),yaw=180,color='yellow')
    fig.attach('4485b',to=head.open[0],color='dark blue')
    return fig,right.hole[0]


def build():
    b=Builder('MIDNIGHT BIRTHDAY - Pizzeria cutaway')
    # 40x28 foundation. Crossing courses make a single rigid display base.
    for x in range(0,40,8):
        for z in range(0,28,4):
            b.put('3035',x+3.5,z+1.5,0,'black')
    for x in range(2,38,4):
        for z in range(0,24,8):
            b.put('3035',x+1.5,z+3.5,1,'dark bluish gray',spin(UP,90))
        b.put('3031',x+1.5,25.5,1,'dark bluish gray')
    for x in (.5,38.5):
        for z in range(0,28,4):
            b.put('3020',x,z+1.5,1,'dark bluish gray',spin(UP,90))
    # Floor: checkerboard dining hall, industrial gray office, studded furniture mounting squares.
    anchors=set()
    for cx,cz in [(8.5,8.5),(20.5,8.5)]:
        # table support squares and the four bench feet
        for dx in (-2,2):
            for dz in (0,-4,4):
                anchors.add((int(cx+dx-.5)//2*2,int(cz+dz-.5)//2*2))
    for x in range(0,40,2):
        for z in range(0,28,2):
            edge=x==0 or z==0 or z==26 or x==28 or x==38
            stage=2<=x<26 and 20<=z<26
            c='dark bluish gray' if x>=30 else ('black' if ((x+z)//2)%2==0 else 'white')
            if edge:c='dark red' if x<30 else 'dark bluish gray'
            studded=(x==0 or z==26 or x==28 or x==38) or stage or (x,z) in anchors or (x==26 and z==22) or (12<=x<=16 and z==0) or (x in (12,14) and z==18) or (x>=30 and z>=16) or (x in (30,32) and z in (4,6))
            b.put('3022' if studded else '3068b',x+.5,z+.5,2,c)
    # Back wall: cream upper band, dark-red wainscot, and a black trim course.
    for course in range(13):
        h=5+course*3
        c='dark red' if course<2 else ('black' if course==2 else 'tan')
        for x in range(0,40,4):
            # Front studs in upper course support signs and decorations.
            if course==12 or (course==6 and x==32):
                for xx in (x+.5,x+2.5):b.put('11211',xx,27,h,c)
            else:b.put('3010',x+1.5,27,h,c)
    # Continuous black wall cap, with studs supporting the balloons.
    for x in range(0,40,4):b.put('3710',x+1.5,27,42,'black')
    # Left wall tapers toward the open front; the office partition leaves a doorway.
    for z in range(2,26,4):
        height=6 if z<14 else 8
        for course in range(height):
            if course==4 and z in (6,14):
                for zz in (z+.5,z+2.5):b.put('11211',0,zz,17,'tan',spin(UP,90))
            else:
                b.put('3010',0,z+1.5,5+3*course,'dark red' if course<2 else 'tan',spin(UP,90))
        b.put('2431',0,z+1.5,3+height*3,'black',spin(UP,90))
    for z in range(16,26,2):
        for course in range(7):b.put('3004',29,z+.5,5+course*3,'dark bluish gray',spin(UP,90))
        b.put('3069b',29,z+.5,24,'black',spin(UP,90))
    # Printed wall menu and balloon invitation.
    menu=next(p for p in b.model.children if p.what=='11211' and p.pose.t==(0.,-136.,130.))
    b.on('26603p03',menu.open[0],'white',by=('hole',0))
    invitation=next(p for p in b.model.children if p.what=='11211' and p.pose.t==(0.,-136.,290.))
    b.on('3069bp84',invitation.open[0],'white',by=('hole',0))
    # Low cutaway office wall, and red warning jambs around the open passage.
    for z in range(2,26,4):
        for course in range(2):b.put('3010',39,z+1.5,5+course*3,'dark bluish gray',spin(UP,90))
        b.put('2431',39,z+1.5,9,'black',spin(UP,90))
    for z in (14,26):
        for h in (5,8,11,14,17,20,23):b.put('3005',29,z,h,'dark red')
        b.put('3070b',29,z,24,'black')
    # Raised stage with a tan edge and a broad central step.
    for x in range(2,26,4):
        for z in range(20,26,2):b.put('3001',x+1.5,z+.5,5,'dark purple')
    for x in range(2,26,4):
        for z in range(20,26,2):b.put('3020',x+1.5,z+.5,6,'dark purple')
    for x in range(2,26,2):
        for z in range(20,26,2):
            b.put('3022',x+.5,z+.5,7,'dark tan' if z==20 else 'dark purple')
    for x in (12,14):
        b.put('3022',x+.5,18.5,3,'dark tan')
        b.put('3022',x+.5,18.5,4,'dark tan')
        b.put('3068b',x+.5,18.5,5,'tan')
    # Three performers with distinct costumes and faces.
    for kind,x in [('bear',6.5),('rabbit',14.5),('chicken',22.5)]:
        b.model.add(performer(kind),pose=at(x=x,y=-7,z=23.5))
    # Singer's microphone stand, attached to the stage.
    micbase=b.put('18674',9.5,21.5,8,'black')
    mic=micbase
    for _ in range(5):mic=b.on('3062b',mic.open[0],'black',by=('tube',0))
    grille=b.on('3626b',mic.open[0],'dark bluish gray',by=('hole',0))
    b.on('98138',grille.open[0],'black',by=('tube',0))
    # Speakers flank the stage with round SNOT drivers.
    for x in (2,26):
        base=7 if x==2 else 2
        for h in (base+3,base+6,base+9):
            cabinet=b.put('87087',x,23,h,'black')
            b.on('98138',cabinet.open[0],'dark bluish gray',by=('tube',0))
        b.put('3070b',x,23,base+10,'black')
    # Purple stage pilasters with gold finials.
    for x in (2,26):
        for h in range(5,30,3):b.put('3062b',x,26,h,'dark purple')
        b.put('4589',x,26,32,'pearl gold')
    # Alternating triangular pennants and balloon clusters on the upper back wall.
    wall_holders=[p for p in b.model.children if p.what=='11211' and p.pose.t[1]==-328]
    for i,p in enumerate(wall_holders):
        if 4<=p.pose.t[0]/20<=26:
            b.on('35787',p.open[0],['red','bright light blue','yellow','magenta'][i%4],by=('hole',1))
    for x,c in [(3,'red'),(9,'bright light blue'),(21,'magenta'),(27,'yellow')]:
        p=b.put('87087',x,27,45,'tan')
        b.on('4740',p.open[0],c,by=('tube',0))
    office_sign=[]
    for holder in wall_holders:
        if 30<=holder.pose.t[0]/20<38:
            office_sign.extend(holder.open)
    for connector,letter in zip(office_sign,'security'):
        b.on('3070bpt'+letter,connector,'black',by=('hole',0))
    # Tables sit on the floor anchoring squares, leaving a generous central aisle.
    for i,(cx,cz) in enumerate([(8.5,8.5),(20.5,8.5)],1):
        b.model.add(birthday_table(i),pose=at(x=cx,y=-2,z=cz))
        for zz in (cz-4,cz+4):
            for xx in (cx-2,cx+2):b.put('3003',xx,zz,5,'dark red')
            b.put('3034',cx,zz,6,'red')
            for xx in (cx-2,cx,cx+2):b.put('3068b',xx,zz,7,'red')
    # Security desk: a cramped L, drawer pedestals, four CRT screens, keyboards.
    for x,z in [(32,24),(37,24),(32,18)]:
        for h in (5,8):b.put('3003',x+.5,z+.5,h,'dark tan')
    desk=b.put('3035',34.5,24.5,9,'dark tan')
    b.put('3032',32.5,19.5,9,'dark tan',spin(UP,90))
    for x in (31.5,34.5,37.5):
        stand=b.put('3004',x,25,12,'black')
        screen=b.put('22885',x,25,17,'black')
        b.on('3068bp72' if x==34.5 else '3068bp5b',screen.open[0],'black',by=('hole',0))
        b.put('3069bp80',x,23,10,'light bluish gray')
    # Fourth screen on the return, facing into the office.
    b.put('3004',32,19.5,12,'black',spin(UP,90))
    side=b.put('22885',32,19.5,17,'black',spin(UP,90))
    b.on('3068bp7d',side.open[0],'black',by=('hole',0))
    # Front desk makes the guard crouch behind a narrow bank of furniture.
    for x in (34.5,37.5):
        for h in (5,8):b.put('3003',x,17.5,h,'dark tan')
    b.put('3031',36.5,17.5,9,'dark tan')
    for x in (35.5,37.5):b.put('3069b',x,16,10,'dark bluish gray')
    # Cupcake with a pink frosting cap, eyes, and a birthday candle.
    b.put('4032a',34.5,17.5,10,'reddish brown')
    for x in (34,35):
        eye=b.put('87087',x,17,13,'dark pink')
        b.on('98138p07',eye.open[0],'white',by=('tube',0))
    b.put('3004',34.5,18,13,'dark pink')
    icing=b.put('18674',34.5,17.5,14,'dark pink')
    candle=b.on('6141',icing.open[0],'yellow',by=('tube',0))
    b.on('54200',candle.stud[0],'trans orange',by=('hole',0))
    # Guard is physically seated by the two thigh sockets on a low plate.
    seat=b.put('3023',36.5,21,3,'dark bluish gray')
    fig,anchor=guard()
    b.model.attach(fig,to=seat.stud[0],by=anchor,orient=ID)
    # Security-office wall clock and utility panel.
    clock=next(p for p in b.model.children if p.what=='11211' and p.pose.t==(690.,-184.,540.))
    b.on('4150p03',clock.open[0],'white',by=('hole',0))
    for z in (12,13):
        for h in (5,8):b.put('3005',29,z,h,'dark bluish gray')
        control=b.put('87087',29,z,11,'dark bluish gray',spin(UP,90))
        b.on('98138',control.open[0],'trans red' if z==12 else 'trans green',by=('tube',0))
    # Paper clutter, vent grille, and power-unit details in the exposed office foreground.
    b.put('3068b',34.5,8.5,3,'white')
    b.put('3069b',36.5,12,3,'white')
    for h in (5,8):b.put('3003',31.5,5.5,h,'dark bluish gray')
    b.put('3022',31.5,5.5,9,'black')
    for x in (31,32):b.put('2412b',x,5.5,10,'light bluish gray',spin(UP,90))
    # Small printed name plaque on the display's front apron.
    for x,letter in zip(range(12,17),'pizza'):
        holder=b.put('87087',x,0,5,'black')
        b.on('3070bpt'+letter,holder.open[0],'black',by=('hole',0))
        b.put('3070b',x,0,6,'black')
    return b.model


if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=35, width=1800, height=1250)

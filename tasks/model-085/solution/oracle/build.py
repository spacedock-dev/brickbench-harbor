"""Captain Quill: a cheerful theatrical pirate display sculpture."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

FRONT = spin((1,0,0),90)

def build():
    m = Assembly('Captain Quill — the rainbow privateer')
    studs = {}
    def key(p): return tuple(round(v,5) for v in p)
    def put(stem,x,y,z,c,rot=ID):
        pose = move(x,y,z) @ rot
        obj=None
        for kind in ('hole','tube'):
            for i,h in enumerate(connectors(stem,kind)):
                pt=key(pose(h.at))
                target=studs.get(pt)
                if target is not None and key(pose.dir(h.axis))==key(target.axis):
                    obj=m.attach(stem,to=target,by=(kind,i),orient=rot,color=c)
                    break
            if obj: break
        if obj is None: obj=m.add(stem,pose=pose,color=c)
        for kind in ('stud','open'):
            for s in getattr(obj,kind): studs[key(s.at)]=s
        return obj
    def front(stem,target,c,by=('hole',0),rot=FRONT):
        return m.attach(stem,to=target,by=by,orient=rot,color=c)
    def rectangle(w,d,x,y,z,c,plate=False):
        # Rectangles tiled with regular bricks and plates.
        widths = [8,6,4,3,2,1]
        ids={False:{(4,2):'3001',(3,2):'3002',(2,2):'3003',(1,2):'3004',
                    (8,1):'3008',(6,1):'3009',(4,1):'3010',(3,1):'3622',(2,1):'3004',(1,1):'3005'},
             True:{(8,2):'3034',(6,2):'3795',(4,2):'3020',(3,2):'3021',(2,2):'3022',(1,2):'3023',
                   (8,1):'3460',(6,1):'3666',(4,1):'3710',(3,1):'3623',(2,1):'3023',(1,1):'3024'}}
        zz=z-d*10
        remaining=d
        while remaining:
            row=min(2,remaining); xx=x-w*10; n=w
            while n:
                width=next(a for a in widths if a<=n and (a,row) in ids[plate])
                stem=ids[plate][width,row]
                r=ID
                if width==1 and row==2: r=spin(UP,90)
                put(stem,xx+width*10,y,zz+row*10,c,r)
                xx+=width*20;n-=width
            zz+=row*20;remaining-=row
    # Low stepped display plinth, dark ocean blue with a warm deck.
    for x in (-80,80): put('3036',x,16,0,'dark blue')
    for x in (-120,-40,40,120): put('3032',x,8,0,'dark bluish gray',spin(UP,90))
    for x in (-80,80): put('3036',x,0,0,'dark tan')
    # Chunky boots: long toes, tall shafts and turned-over cuffs.
    for x in (-60,60):
        rectangle(4,6,x,-8,-20,'black',True)
        rectangle(4,3,x,-32,10,'black')
        rectangle(4,3,x,-56,10,'black')
        for dx in (-30,-10,10,30):
            put('11477',x+dx,-8,-40,'black')
        rectangle(4,4,x,-64,0,'black',True)
        rectangle(4,4,x,-72,0,'reddish brown',True)
    for x in (-40,40):
        rectangle(2,3,x,-96,-10,'dark blue')
        rectangle(2,3,x,-120,-10,'dark blue')
    # Red coat tails and waist. Black stripe circles the whole waist.
    rectangle(8,4,0,-128,0,'dark blue',True)
    for x in (-50,50): rectangle(3,4,x,-152,0,'red')
    rectangle(2,4,0,-152,0,'dark blue')
    rectangle(8,4,0,-176,0,'red')
    rectangle(8,3,0,-200,10,'black')
    belt=[]
    for x in (-60,-20,20,60): belt.append(put('11211',x,-200,-30,'black'))
    # Gold buckle mounted over the broad belt, with a black inset.
    buckle=front('3023',belt[1].open[1],'pearl gold',by=('hole',0))
    jewel=m.attach('3794b',to=buckle.stud[0],by=('hole',0),orient=FRONT,color='pearl gold')
    front('3070b',jewel.open[0],'black')
    # Three courses of coat; front studs carry lapels and gold buttons.
    coat=[]
    for y in (-224,-248,-272):
        rectangle(8,3,0,y,10,'red')
        row=[]
        for x in (-60,-20,20,60): row.append(put('11211',x,y,-30,'red'))
        coat.append(row)
    for j,row in enumerate(coat):
        for ix in (() if j==2 else (0,3)):
            front('98138',row[ix].open[1 if ix==0 else 0],'pearl gold',by=('tube',0))
        for ix in (1,2):
            front('3069b',row[ix].open[0],'white')
    # Folded gold lapels, offset outside the white shirt.
    for ix in (0,3):
        front('11477',coat[2][ix].open[1 if ix==0 else 0],'pearl gold',by=('hole',1),
              rot=FRONT @ spin(UP,90 if ix==0 else -90))
    # Neck.
    rectangle(4,2,0,-280,0,'yellow',True)
    # Left arm drops relaxed; the right forearm is lifted forward.
    # Shoulder bridges tie the independent sleeve courses into the coat.
    for x in (-100,100):
        for y in (-224,-248,-272):
            if x==100 and y==-248:
                rectangle(2,2,x,-240,0,'red',True)
                rectangle(2,2,x,-248,0,'red',True)
            else: rectangle(2,2,x,y,0,'red')
    for x in (-80,80): put('3020',x,-280,0,'pearl gold')
    rectangle(2,2,-100,-200,0,'white')
    rectangle(2,2,-100,-176,0,'yellow')
    # Right elbow extends forward, then rises to a fist beside the face.
    rectangle(2,2,100,-224,-40,'red')
    put('3020',100,-232,-20,'red',spin(UP,90))
    rectangle(2,2,100,-240,-40,'white',True)
    rectangle(2,2,100,-248,-40,'white',True)
    rectangle(2,2,100,-272,-40,'yellow')
    put('3020',120,-280,-40,'yellow')
    # Sword grip is cradled by yellow fingers and a raised thumb.
    put('3062b',150,-304,-50,'reddish brown')
    put('3005',130,-304,-50,'yellow')
    put('98138',130,-312,-50,'yellow')
    # Generous golden crossguard.
    put('3024',150,-312,-50,'pearl gold')
    put('3710',140,-320,-50,'pearl gold')
    put('6141',110,-328,-50,'pearl gold')
    put('6141',170,-328,-50,'pearl gold')
    # The blade is replaced by a triple-layer fan of ribbed feather elements.
    spine=put('87087',150,-344,-50,'dark purple')
    put('98138',150,-352,-50,'pearl gold')
    feather_rot=FRONT @ spin(UP,90)
    target=spine.open[0]
    # Each feather attaches at its root; depth spacers clear the natural curve.
    for shade,angle in (('medium azure',16),('bright light orange',-22),('magenta',0)):
        spacer=front('3005',target,'dark purple')
        spacer=front('3024',spacer.stud[0],'dark purple')
        spacer=front('3024',spacer.stud[0],'dark purple')
        leaf=m.attach('6148',to=spacer.stud[0],by=('tube',0),orient=spin((0,0,1),angle) @ feather_rot,color=shade)
        target=leaf.open[0]
    # A broad, smooth SNOT face panel carries the graphic features.
    face=[]
    for y in (-304,-328,-352,-376,-400):
        rectangle(6,3,0,y,10,'yellow')
        row=[]
        for x in (-40,0,40): row.append(put('11211' if y==-352 else '3004',x,y,-30,'yellow'))
        face.append(row)
    panel=front('3958',face[2][0].open[0],'yellow',by=('hole',3))
    # Panel center is (0,-332,-48); tile coordinates use its 20 LDU grid.
    def pixel(stem,x,y,c,by=('hole',0),rot=FRONT):
        return front(stem,panel.stud.near((x,y,-48)),c,by=by,rot=rot)
    # Large white eyes and dark pupils, correctly seated over four panel studs.
    for x in (-50,30):
        eye=pixel('18674',x,-362,'white')
        front('98138',eye.open[0],'black',by=('tube',0))
    nose=pixel('3794b',-10,-342,'yellow')
    front('98138',nose.open[0],'yellow',by=('tube',0))
    # Open smile with white teeth and rounded lower corners.
    pixel('3069b',-10,-322,'white')
    for x in (-30,30): pixel('3070b',x,-322,'black')
    pixel('3069b',-10,-302,'black')
    pixel('25269',-30,-302,'black',rot=FRONT @ spin(UP,270))
    pixel('25269',30,-302,'black')
    # Smooth yellow surrounding face, leaving the eyes and smile unobstructed.
    used={(-50,-382),(-30,-382),(-50,-362),(-30,-362),
          (30,-382),(50,-382),(30,-362),(50,-362),
          (-10,-342),(10,-342),(-30,-322),(-10,-322),(10,-322),(30,-322),
          (-30,-302),(-10,-302),(10,-302),(30,-302)}
    for x in (-50,-30,-10,10,30,50):
        for y in (-382,-362,-342,-322,-302,-282):
            if (x,y) not in used and (x,y) not in ((-50,-342),(50,-342)): pixel('3070b',x,y,'yellow')
    # Ears and a hollow gold stud hoop earring.
    for x,index in ((-50,1),(50,0)):
        ear=pixel('3023',x,-342,'yellow',by=('hole',index))
        outer=ear.stud.near((-70 if x<0 else 70,-342,-56))
        front('85861' if x<0 else '98138',outer,'pearl gold' if x<0 else 'yellow',by=('tube',0))
    # Gold-edged oversized bicorne: broad brim with upturned tapered crown.
    rectangle(14,6,0,-408,0,'pearl gold',True)
    rectangle(14,6,0,-416,0,'black',True)
    # Wide base, narrow middle and sloping ends give the distinctive bicorne profile.
    rectangle(10,4,0,-440,0,'black')
    for x,r in ((-110,spin(UP,-90)),(110,spin(UP,90))):
        for z in (-20,20): put('3039',x,-440,z,'black',r)
    rectangle(8,3,0,-464,10,'black')
    for x in (-60,-20,20,60):
        hatstud=put('11211' if x==-20 else '3004',x,-464,-30,'black')
        if x==-20: badge=hatstud
    backing=front('3022',badge.open[1],'pearl gold')
    front('3068bp9b',backing.stud[0],'white')
    for x,r in ((-90,spin(UP,-90)),(90,spin(UP,90))):
        for z in (-20,20): put('3039',x,-464,z,'black',r)
    rectangle(6,4,0,-488,0,'black')
    for x,r in ((-70,spin(UP,-90)),(70,spin(UP,90))):
        for z in (-20,20): put('3039',x,-488,z,'black',r)
    rectangle(6,4,0,-496,0,'pearl gold',True)
    for x in (-50,-30,-10,10,30,50):
        put('3069b',x,-504,0,'black',spin(UP,90))
    # Smooth deck border and the visible deck between the boots.
    for x in (-150,-130,-110,110,130,150):
        put('6636',x,-8,0,'dark tan',spin(UP,90))
    for x in (-10,10): put('6636',x,-8,0,'dark tan',spin(UP,90))
    for x in (-60,60): put('3069b',x,-8,50,'dark tan')
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=18,el=12,width=1400,height=1400)

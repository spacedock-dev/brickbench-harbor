"""Captain Kissbeard: a framed, shallow-relief pirate portrait."""
from math import acos, atan2, degrees, hypot
from brickagent import Assembly, ID, UP, at, move, spin, connectors, measure, check, view, parts

# The artwork is authored face-up: columns are +X, rows run toward -Z.
W, H = 20, 24
PLATES = {(1,1):'3024',(2,1):'3023b',(3,1):'3623',(4,1):'3710',
          (6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',
          (4,2):'3020',(6,2):'3795',(8,2):'3034',(10,2):'3832',
          (4,4):'3031',(6,4):'3032',(8,4):'3035',(8,6):'3036'}
TILES = {(1,1):'3070b',(2,1):'3069b',(3,1):'63864',(4,1):'2431',
         (6,1):'6636',(8,1):'4162',(2,2):'3068b',(3,2):'26603',(4,2):'87079'}


def build():
    panel = Assembly('Captain Kissbeard - relief and frame')
    layers = {}
    def remember(part, level):
        table = layers.setdefault(level, {})
        for s in part.stud:
            c = round((s.at[0]+190)/20)
            r = round((230-s.at[2])/20)
            table[c,r] = s

    # Six backing plates; the next layer bridges every backing seam.
    for r in (0,8,16):
        for c,w,stem in ((0,16,'92438'),(16,4,'3035')):
            rot = ID if w==16 else spin(UP,90)
            p = panel.add(stem, color='dark brown',
                          pose=move(-190+20*c+10*(w-1),0,230-20*r-70) @ rot)
            remember(p,0)

    def rect(stem,c,r,w,h,tint,level,rotation=None,source_kind='hole'):
        """Seat a rectangle using a real underside connector, including rotated parts."""
        if rotation is None:
            native = measure(stem)
            nw = round((native[1][0]-native[0][0])/20)
            nh = round((native[1][2]-native[0][2])/20)
            rotation = ID if (nw,nh)==(w,h) else spin(UP,90)
        bounds = measure(stem)
        ctr = ((bounds[0][0]+bounds[1][0])/2,0,(bounds[0][2]+bounds[1][2])/2)
        rc = rotation.dir(ctr)
        origin = (-190+20*c+10*(w-1)-rc[0],0,230-20*r-10*(h-1)-rc[2])
        # Deepest connector sits on the support; other labelled holes may be recessed.
        source = max(connectors(stem,source_kind) or connectors(stem,'tube'),key=lambda s:s.at[1])
        q=rotation.dir(source.at)
        key=(round((origin[0]+q[0]+190)/20),round((230-origin[2]-q[2])/20))
        p=panel.attach(stem,to=layers[level][key],by=source,orient=rotation,color=tint)
        remember(p,level+1)
        return p

    for r in (0,6,12,18):
        rect('3027',2,r,16,6,'dark brown',0)
        rect('3795',0,r,2,6,'dark brown',0)
        rect('3795',18,r,2,6,'dark brown',0)

    # Staggered picture frame: warm wood outside, a fine metallic inner fillet.
    frame=set()
    for r in (0,23):
        for c,w in ((0,8),(8,8),(16,4)):
            p=rect(PLATES[w,1],c,r,w,1,'reddish brown',1)
            rect(TILES[w,1],c,r,w,1,'reddish brown',2)
            frame.update((x,r) for x in range(c,c+w))
    for c in (0,19):
        for r,h in ((1,8),(9,8),(17,6)):
            rect(PLATES[h,1],c,r,1,h,'reddish brown',1)
            rect(TILES[h,1],c,r,1,h,'reddish brown',2)
            frame.update((c,y) for y in range(r,r+h))
    for r in (1,22):
        for c,w in ((1,8),(9,8),(17,2)):
            rect(PLATES[w,1],c,r,w,1,'dark brown',1)
            rect(TILES[w,1],c,r,w,1,'pearl gold',2)
            frame.update((x,r) for x in range(c,c+w))
    for c in (1,18):
        for r,h in ((2,8),(10,8),(18,4)):
            rect(PLATES[h,1],c,r,1,h,'dark brown',1)
            rect(TILES[h,1],c,r,1,h,'pearl gold',2)
            frame.update((c,y) for y in range(r,r+h))

    art={}
    def paint(c,r,w,h,tint):
        for x in range(c,c+w):
            for y in range(r,r+h): art[x,y]=tint
    # Orange frock coat, stepped shoulder silhouette, ivory shirt and lapels.
    paint(4,3,12,4,'orange')
    paint(5,7,10,1,'orange')
    paint(6,8,7,1,'orange')
    paint(8,3,3,5,'white')
    paint(7,3,1,3,'dark orange'); paint(11,3,1,3,'dark orange')
    paint(6,6,2,2,'dark orange'); paint(11,6,2,2,'dark orange')
    paint(7,8,1,1,'white'); paint(11,8,1,1,'white')
    # Neck and cheeks. The face stays broad and almost planar.
    paint(8,8,3,2,'medium nougat')
    paint(7,9,4,1,'tan')
    paint(6,10,6,1,'tan')
    paint(5,11,7,4,'tan')
    paint(4,12,1,2,'medium nougat'); paint(12,12,1,2,'medium nougat')
    paint(5,14,1,1,'medium nougat')
    # Bandanna tucked under a broad black tricorn.
    paint(5,15,8,1,'red'); paint(6,16,6,1,'red')
    paint(12,14,2,1,'red'); paint(13,12,1,2,'red')
    paint(3,17,12,1,'black'); paint(3,18,2,1,'black'); paint(13,18,2,1,'black')
    paint(5,18,8,2,'black'); paint(6,20,6,1,'black')
    # Shoulder parrot in profile: tail, body, cheek, hooked beak, and eye.
    paint(14,7,1,3,'dark green')
    paint(15,8,1,2,'green')
    paint(14,10,3,3,'green')
    paint(14,13,2,2,'green')
    paint(13,13,1,1,'yellow')
    paint(13,14,1,1,'bright light orange')
    paint(15,10,1,2,'lime')
    # Eye patch and diagonal strap across the temple.
    paint(6,13,2,2,'black')
    paint(5,14,1,1,'black')
    paint(9,13,2,1,'white')

    # Areas reserved for individually sculpted details.
    special=set()
    def reserve(c,r,w,h):
        special.update((x,y) for x in range(c,c+w) for y in range(r,r+h))
    reserve(6,13,2,2)       # rounded patch
    reserve(9,13,2,1)       # living eye
    reserve(8,18,2,2)       # Jolly Roger badge
    reserve(7,10,4,2)       # substantial lips
    reserve(14,13,2,2)      # round parrot cheek
    reserve(15,10,1,2)      # wing feather
    reserve(13,13,1,2)      # hooked beak
    reserve(9,14,2,1)       # eyebrow
    reserve(8,12,1,1)       # low-relief nose
    reserve(6,7,2,2); reserve(11,7,2,2)  # angled lapels
    for c,r in ((5,4),(5,6),(13,4),(13,6)):
        reserve(c,r,1,1)

    # Pack equal-color areas with the largest useful rectangular real pieces.
    def pack(cells,palette,level):
        remaining=dict(cells)
        opts=[]
        for (w,h),stem in palette.items():
            opts.append((w,h,stem))
            if w!=h: opts.append((h,w,stem))
        opts.sort(key=lambda p:(p[0]*p[1],min(p[:2]),p[0]),reverse=True)
        while remaining:
            c,r=min(remaining,key=lambda k:(k[1],k[0]))
            tint=remaining[c,r]
            for w,h,stem in opts:
                keys=[(x,y) for x in range(c,c+w) for y in range(r,r+h)]
                if all(remaining.get(k)==tint for k in keys):
                    rect(stem,c,r,w,h,tint,level)
                    for k in keys: del remaining[k]
                    break
    # Sea-green field is a plate lower than the pirate.
    background={(c,r):'dark turquoise' for c in range(2,18) for r in range(2,22) if (c,r) not in art}
    pack(background,TILES,1)
    pack(art,PLATES,1)
    pack({k:v for k,v in art.items() if k not in special},TILES,2)

    rect('14769',6,13,2,2,'black',2)  # smooth, round 2x2 eyepatch
    rect('3070b',9,13,1,1,'tan',2)
    rect('98138p0b',10,13,1,1,'white',2)
    rect('1748',9,14,2,1,'black',2)
    rect('98138',8,12,1,1,'tan',2)
    rect('3068bp9b',8,18,2,2,'white',2,rotation=spin(UP,180))
    cheek=rect('18674',14,13,2,2,'green',2)
    panel.attach('98138p07',to=cheek.open[0],by=('tube',0),orient=ID,color='white')
    rect('54200',13,14,1,1,'bright light orange',2,rotation=spin(UP,270))
    rect('54200',13,13,1,1,'yellow',2,rotation=spin(UP,90))
    rect('35787',6,7,2,2,'white',2,rotation=spin(UP,90))
    rect('35787',11,7,2,2,'white',2,rotation=ID)
    rect('11477',15,10,1,2,'lime',2,rotation=spin(UP,180))
    for c,r in ((5,4),(5,6),(13,4),(13,6)):
        rect('98138',c,r,1,1,'pearl gold',2)
    # The upper and lower lip have distinct colors and different projection.
    # Each half curves toward the pucker in the middle of the mouth.
    for r,tint,depth in ((10,'dark red',1),(11,'red',2)):
        for level in range(2,2+depth):
            rect('3710',7,r,4,1,tint,level)
        rect('11477',7,r,2,1,tint,2+depth,rotation=spin(UP,270))
        rect('11477',9,r,2,1,tint,2+depth,rotation=spin(UP,90))

    # Rear easel. Both hinge halves are connected; the long, narrow brace
    # reaches the same tabletop as the frame's bottom edge.
    backing_holes={}
    for p in panel.children[:6]:
        for h in p.hole:
            backing_holes[round((h.at[0]+190)/20),round((230-h.at[2])/20)]=h
    hinge_top=panel.attach('3938',to=backing_holes[9,11],by=('open',0),orient=ID,color='dark brown')
    # pivot z=10; the leg's end is 310 LDU from its first stud.
    theta=degrees(acos(230/hypot(310,14))-atan2(14,310))
    tilt=spin((1,0,0),-theta)
    hinge_base=panel.attach('3937',to=hinge_top.hinge[0],by=('hinge',0),orient=tilt,color='dark brown')
    leg=panel.attach('4282',to=hinge_base.hole[1],by=('stud',0),
                     orient=tilt @ spin(UP,90),color='dark brown')
    panel.attach('4282',to=leg.hole[0],by=('stud',0),orient=tilt @ spin(UP,90),color='dark brown')

    model=Assembly('Captain Kissbeard - framed pirate portrait')
    model.add(panel,pose=move(0,-240,0) @ spin((0,1,0),180) @ spin((1,0,0),-90))
    return model


if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=20,el=12,width=1400,height=1500)
    view(model,'/work/back.png',az=155,el=18,width=1100,height=1300)

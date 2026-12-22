"""A stud-built tabletop operation game, with six removable white tokens.

All dimensions in the layout are stud cells. The laminate, raised body and
recesses are true geometry, rather than an illustration on a flat plate.
"""
from brickagent import Assembly, ID, UP, at, spin, check, view

W, H = 40, 56

def build():
    model = Assembly('Operation - steady hands')
    # A map of the exposed stud at every cell in each construction layer.
    def remember(occ, table):
        for c in occ.stud:
            x,y,z=c.at
            table[(round(x/20+19.5),round(z/20+27.5))]=c
    def rectangle(stem, x,z,w,h, shade, lower=None, table=None, y=0):
        # Rectangular parts run along X. Rotate when their long side runs Z.
        from brickagent import measure
        lo,hi=measure(stem)
        native_w=round((hi[0]-lo[0])/20)
        native_h=round((hi[2]-lo[2])/20)
        orient=ID if (native_w,native_h)==(w,h) else spin(UP,90)
        if lower is None:
            occ=model.add(stem,pose=at(x=x+(w-1)/2-19.5,y=y/8,z=z+(h-1)/2-27.5)@orient,color=shade)
        else:
            # Select the bottom hole that occupies the top-left cell after rotation.
            from brickagent import connectors
            hs=connectors(stem,'hole')
            # Matrix transform gives the local horizontal minimum.
            def transformed(c):
                p=orient.matrix
                a=c.at
                return (sum(p[0][j]*a[j] for j in range(3)),sum(p[2][j]*a[j] for j in range(3)))
            c=min(hs,key=lambda c:(round(transformed(c)[1],5),round(transformed(c)[0],5)))
            occ=model.attach(stem,to=lower[(x,z)],by=('hole',c.index),orient=orient,color=shade)
        if table is not None: remember(occ,table)
        return occ
    tile_opts=[('3068b',2,2),('2431',4,1),('2431',1,4),('3069b',2,1),('3069b',1,2),('3070b',1,1)]
    brick_opts=[('3001',4,2),('3001',2,4),('3003',2,2),('3010',4,1),('3010',1,4),('3004',2,1),('3004',1,2),('3005',1,1)]
    def pack(grid,options,lower,table=None):
        pending=dict(grid)
        for x,z in sorted(grid,key=lambda c:(c[1],c[0])):
            if (x,z) not in pending: continue
            shade=pending[(x,z)]
            for stem,w,h in options:
                cells=[(a,b) for b in range(z,z+h) for a in range(x,x+w)]
                if all(pending.get(c)==shade for c in cells):
                    rectangle(stem,x,z,w,h,shade,lower,table)
                    for c in cells: del pending[c]
                    break
    # Foundation: 8x8 plates, joined by a second layer whose seams are staggered.
    bottom={}; deck={}
    for z in range(0,H,8):
        for x in range(0,W,8): rectangle('41539',x,z,8,8,'dark bluish gray',table=bottom)
    for z,h in [(0,4)]+[(z,8) for z in range(4,52,8)]+[(52,4)]:
        for x,w in [(0,4),(4,8),(12,8),(20,8),(28,8),(36,4)]:
            stem='3031' if w==h==4 else ('3035' if min(w,h)==4 else '41539')
            rectangle(stem,x,z,w,h,'yellow',bottom,deck)
    # Tray beside the board, with the same bottom plane and a staggered laminate.
    for z in range(22,46,4):
        rectangle('3035',42,z,8,4,'dark bluish gray',table=bottom)
        rectangle('3020',50,z,2,4,'dark bluish gray',table=bottom)
    for z,h in [(22,2),(24,4),(28,4),(32,4),(36,4),(40,4),(44,2)]:
        for x,w in [(42,4),(46,4),(50,2)]:
            stem='3031' if w==h==4 else ('3022' if w==h==2 else '3020')
            rectangle(stem,x,z,w,h,'yellow',bottom,deck)
    # Patient contour, with a one-cell warm outline.
    skin=set()
    for z in range(9,22):
        for x in range(9,30):
            if ((x-19)/8.1)**2+((z-15)/6.25)**2<=1: skin.add((x,z))
    for x in (10,11,27,28):
        for z in range(14,18): skin.add((x,z))
    def fill(x0,x1,z0,z1):
        skin.update((x,z) for z in range(z0,z1+1) for x in range(x0,x1+1))
    fill(16,22,20,23)   # neck
    fill(10,28,24,27)   # shoulders
    fill(12,26,26,39)   # trunk
    fill(8,11,26,37); fill(28,31,26,37) # arms
    fill(7,10,36,40); fill(29,32,36,40) # hands
    fill(13,18,39,49); fill(21,26,39,49) # legs
    fill(11,18,49,51); fill(21,28,49,51) # feet
    # Recess boundaries. Each has its own uninterrupted dark red floor.
    wells=[('Wishbone',16,24,7,7),('Heart',12,32,6,6),
           ('Butterfly',20,32,6,6),('Funny bone',13,42,6,8),
           ('Wrench',27,29,5,7),('Spare ribs',21,42,6,6)]
    interiors=set(); rims=set()
    for label,x,z,w,h in wells:
        for b in range(z,z+h):
            for a in range(x,x+w):
                if a in (x,x+w-1) or b in (z,z+h-1): rims.add((a,b))
                else: interiors.add((a,b))
    # Ensure all wells lie within the silhouette; silver edges meet tan skin.
    skin |= rims
    raised={}
    for c in skin-interiors:
        x,z=c
        edge=any((x+dx,z+dz) not in skin for dx,dz in [(1,0),(-1,0),(0,1),(0,-1)])
        raised[c]='light bluish gray' if c in rims else ('medium nougat' if edge else 'tan')
        if 38<=z<=40 and 12<=x<=26 and c not in rims: raised[c]='red' if z>=39 else 'white'
    body_studs={}
    pack(raised,brick_opts,deck,body_studs)
    # Replace skin tiles with a worried face and a little cropped brown hair.
    face=dict(raised)
    for x,z in face:
        if 9<=z<=10 and 15<=x<=23: face[(x,z)]='dark brown'
        if x in (12,26) and 12<=z<=14: face[(x,z)]='dark brown'
    for x,z in [(14,12),(15,12),(16,11),(22,11),(23,12),(24,12)]: face[(x,z)]='dark brown'
    # Downturned mouth, with raised middle and lowered corners.
    for x,z in [(16,19),(17,18),(18,18),(19,18),(20,18),(21,18),(22,19)]: face[(x,z)]='dark brown'
    # Eyes and nose have actual height; their studs remain exposed for attachment.
    face_holes={(x,z) for x in [15,16,22,23] for z in [14,15]}
    face_holes|={(x,z) for x in [18,19] for z in [16,17]}
    for c in face_holes: face.pop(c,None)
    pack(face,tile_opts,body_studs)
    for x in (15,22):
        eye=rectangle('3022',x,14,2,2,'white',body_studs)
        for c in eye.stud:
            # Pupils look towards the viewer's left, accentuating the anxious brows.
            xp,yp,zp=c.at
            shade='black' if abs(xp-((x-19.5)*20))<1 and zp==((14-27.5)*20) else 'white'
            model.attach('98138' if shade=='black' else '3070b',to=c,by=('tube',0) if shade=='black' else ('hole',0),color=shade)
    nose=rectangle('30367a',18,16,2,2,'red',body_studs)
    model.attach('98138',to=nose.open[0],by=('tube',0),color='red')
    # Graphic board field, yellow outer frame and narrow red inner rule.
    field={}
    for z in range(H):
        for x in range(W):
            if (x,z) in raised: continue
            d=min(x,z,W-1-x,H-1-z)
            field[(x,z)]='yellow' if d==0 else ('red' if d==1 else 'light aqua')
            if 2<=z<=8: field[(x,z)]='yellow' if d>=2 else field[(x,z)]
            if (x,z) in interiors: field[(x,z)]='dark red'
    # Brick lettering, fully tiled and flush with the top panel.
    font={
      'O':['111','101','101','101','111'], 'P':['110','101','110','100','100'],
      'E':['111','100','110','100','111'], 'R':['110','101','110','101','101'],
      'A':['010','101','111','101','101'], 'T':['111','010','010','010','010'],
      'I':['1','1','1','1','1'], 'N':['101','111','111','111','101']}
    letter_x=3
    for letter in 'OPERATION':
        for dz,row in enumerate(font[letter]):
            for dx,v in enumerate(row):
                if v=='1': field[(W-1-letter_x-dx,3+dz)]='red'
        letter_x += len(font[letter][0])+1
    # Tiny heartbeat strip and a hospital cross decorate otherwise open corners.
    for x,z in [(4,46),(5,46),(6,46),(7,45),(8,47),(9,46)]: field[(x,z)]='red'
    for x,z in [(34,10),(34,11),(34,12),(33,11),(35,11)]: field[(x,z)]='white'
    # Seats for the contents replace floor tiles (never place parts atop a tile).
    reserved={(19,27),(20,27),(19,28),(20,28),(19,29),(20,29),(14,34),(22,34),(15,46),(29,32),(23,43),(23,44),(23,45),(36,25)}
    for c in reserved: field.pop(c,None)
    pack(field,tile_opts,deck)
    # White wishbone: a connected Y built from two curved horns and a straight stem.
    # Its clip platform is removable as one small assembly.
    wish=Assembly('Removable wishbone')
    platform=wish.add('3021',pose=spin(UP,90),color='dark red')
    bridge=wish.attach('3023b',to=platform.stud[1],by=('hole',0),orient=ID,color='white')
    for st,sgn in zip(bridge.stud,[-1,1]):
        cl=wish.attach('15712',to=st,by=('hole',0),color='white')
        wish.attach('53451',to=cl.clip[0],by=('bar',0),
                    orient=spin((0,0,1),sgn*90)@spin(UP,180),color='white')
    jumper=wish.attach('3794b',to=platform.stud[3],by=('hole',0),orient=ID,color='dark red')
    cl=wish.attach('15712',to=jumper.open[0],by=('hole',0),color='dark red')
    wish.attach('78258',to=cl.clip[0],by=('bar',0),orient=spin((1,0,0),90),slide=2,color='white')
    model.attach(wish,to=deck[(19,27)],by=platform.hole[1],orient=ID)
    # Heart token: the heart outline is a dedicated molded LEGO plate.
    p=rectangle('3024',14,34,1,1,'dark red',deck)
    heart=model.attach('39613',to=p.stud[0],by=('hole',3),color='white',orient=ID)
    for c in heart.stud: model.attach('98138',to=c,by=('tube',0),color='white')
    # Butterfly - molded wing shape with antennae, mounted low within its well.
    p=rectangle('3024',22,34,1,1,'dark red',deck)
    model.attach('80674',to=p.stud[0],by=('tube',0),color='white',orient=ID)
    # Long bone in a padded clip, lying flat.
    p=rectangle('3024',15,46,1,1,'dark red',deck)
    cl=model.attach('15712',to=p.stud[0],by=('hole',0),color='dark red')
    model.attach('92691',to=cl.clip[0],by=('bar',0),orient=spin((1,0,0),90),color='white')
    # A tiny white open-end wrench in the forearm well.
    p=rectangle('3024',29,32,1,1,'dark red',deck)
    cl=model.attach('15712',to=p.stud[0],by=('hole',0),color='dark red')
    model.attach('55299',to=cl.clip[0],by=('bar',0),orient=spin((1,0,0),90),color='white')
    # Spare ribs: removable white spine plate with three horizontal ribs.
    ribs=Assembly('Removable spare ribs')
    backbone=ribs.add('3623',pose=spin(UP,90),color='white')
    for c in backbone.stud:
        clip=ribs.attach('15712',to=c,by=('hole',0),orient=spin(UP,90),color='white')
        ribs.attach('87994',to=clip.clip[0],by=('bar',0),orient=spin((0,0,1),90),color='white')
    model.attach(ribs,to=deck[(23,44)],by=backbone.hole[1],orient=ID)
    # Tiled instrument tray, beside the patient rather than on top of him.
    tray={(x,z):('yellow' if x in (42,51) or z in (22,45) else 'dark blue') for z in range(22,46) for x in range(42,52)}
    # Long paired silver tines and a broad closed heel: immediately reads as tweezers.
    tool_cells={(x,z) for z in range(25,42) for x in (45,48)}
    tool_cells|={(x,z) for z in range(24,27) for x in range(45,49)}
    tool_cells|={(45,42),(48,42)}
    for c in tool_cells: tray.pop(c,None)
    tray.pop((46,25),None)
    pack(tray,tile_opts,deck)
    tool_studs={}
    pack({c:'light bluish gray' for c in tool_cells},[('3710',1,4),('3023b',1,2),('3022',2,2),('3024',1,1)],deck,tool_studs)
    tooltop={c:'flat silver' for c in tool_cells}
    # Cord endpoints: sockets are visible on board and at the heel of the tool.
    tooltop.pop((46,25),None)
    # Offset the tile seams from the supporting plates so the tool lifts as a unit.
    for x in (45,48):
        for z in range(27,43): tooltop.pop((x,z),None)
    pack(tooltop,tile_opts,tool_studs)
    for x in (45,48):
        rectangle('3069b',x,27,1,2,'flat silver',tool_studs)
        for z in (29,33,37): rectangle('2431',x,z,1,4,'flat silver',tool_studs)
        rectangle('1126',x,41,1,2,'flat silver',tool_studs)
    p=rectangle('3024',36,25,1,1,'dark bluish gray',deck)
    p=model.attach('3024',to=p.stud[0],by=('hole',0),color='dark bluish gray')
    model.attach('3024',to=tool_studs[(46,25)],by=('hole',0),color='light bluish gray')
    cord=model.attach('76384',to=p.stud[0],by=('tube',0),orient=ID,color='black')
    model.attach('98138',to=cord.stud[0],by=('tube',0),color='light bluish gray')
    model.attach('98138',to=cord.stud[1],by=('tube',0),color='light bluish gray')
    return model

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=180,el=70,width=1500,height=1600)

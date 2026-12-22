"""The Dinner Disagreement — a sculptural LEGO restaurant vignette.
Native dimensions are in studs horizontally and plates vertically.
"""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, connectors

PLATES={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',
        (2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',
        (4,4):'3031',(6,4):'3032',(8,4):'3035',(8,6):'3036',(8,8):'41539',(16,8):'92438'}
BRICKS={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',
        (2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
TILES={(1,1):'3070b',(2,1):'3069b',(4,1):'2431',(6,1):'6636',(8,1):'4162',(2,2):'3068b',(4,2):'87079'}

class Builder:
    def __init__(self, model, rotate=True): self.a=model; self.ground=set(); self.rotate=rotate
    def rect(self,x,z,w,d,h,c,kind='brick'):
        """A rectangle of interlocking stock parts, with its underside at h."""
        table=BRICKS if kind=='brick' else TILES if kind=='tile' else PLATES
        thick=3 if kind=='brick' else 1
        result=[]
        rotated = self.rotate and kind in ('plate','brick') and h>0 and h%2==0 and ((w>=4 and d>=3) or (w<=2 and d>=4))
        ox,oz=x,z
        if rotated: w,d=d,w
        def packable(n,depth):
            sizes=[k[0] for k in table if k[1]==depth]
            possible={0}
            for v in range(1,int(n)+1):
                if any(v-a in possible for a in sizes): possible.add(v)
            return n in possible
        # Alternate orientation to bridge longitudinal seams between courses.
        dz=0
        while dz<d:
            depth=2 if d-dz>=2 and w>=2 and kind!='tile' and packable(w,2) else 1
            if kind=='plate': depth=next((v for v in (8,6,4,2,1) if v<=d-dz and any(k[1]==v and k[0]<=w for k in table) and packable(w,v)),1)
            dx=0
            while dx<w:
                width=max(a for a,b in table if b==depth and a<=w-dx and packable(w-dx-a,depth))
                stem=table[width,depth]
                px,pz=(ox+dz+(depth-1)/2,oz+dx+(width-1)/2) if rotated else (ox+dx+(width-1)/2,oz+dz+(depth-1)/2)
                p=self.a.add(stem,pose=move(20*px,-8*(h+thick),20*pz)@(spin(UP,90) if rotated else ID),color=c)
                result.append(p)
                if h==0:
                    self.ground.update((xx,zz) for xx in range(int(x+dx),int(x+dx+width)) for zz in range(int(z+dz),int(z+dz+depth)))
                dx+=width
            dz+=depth
        return result
    def side(self,x,z,h,c,turn=180):
        return self.a.add('87087',pose=move(20*x,-8*(h+3),20*z)@spin(UP,turn),color=c)


def head(kind):
    a=Assembly(kind+' expressive head'); b=Builder(a,rotate=False)
    cat=kind=='cat'; blonde=kind=='blonde'
    skin='white' if cat else 'light nougat'
    hair='bright light yellow' if blonde else 'dark brown'
    base=b.rect(-2.5,-1.5,6,4,0,skin,'plate')[0]
    holder=None
    for row in range(5):
        h=1+row*3
        b.rect(-2.5,-1.5,6,3,h,skin if cat else hair)
        for col in range(6):
            x=-2.5+col
            if row==0 and col in (0,2,4):
                mount=b.side(x,1.5,h,skin)
                if col==0: holder=mount
            else: b.rect(x,1.5,1,1,h,skin if cat or 0<col<5 else hair)
    orientation=spin((1,0,0),-90)
    source=connectors('3958','hole')
    address=min(range(len(source)),key=lambda i:sum((source[i].at[j]-(-50,8,50)[j])**2 for j in range(3)))
    panel=a.attach('3958',to=holder.open[0],by=('hole',address),orient=orientation,color=skin)
    def cell(col,row,stem,c,angle=0):
        stud=panel.stud.near((-50+20*col,-22-20*row,48))
        by=('tube',0) if stem.startswith('98138') or stem=='6141' else ('hole',0)
        return a.attach(stem,to=stud,by=by,orient=orientation@spin(UP,angle),color=c)
    for row in range(6):
        for col in range(6):
            stem,c='3070b',skin if cat or 0<col<5 else hair
            if cat:
                if row==4 and col in (1,4): stem,c='98138p0b','white'
                if row==2 and col==2: stem,c='25269','light pink'
                if row==1 and col==2: stem,c='98138','black'
                if row==2 and col in (1,3): stem,c='24246','white'
            else:
                if row==4 and col in (1,4): stem,c='98138p07','white'
                if row==2 and col in (2,3): stem,c='3070b','black' if blonde else 'dark red'
                if row==1 and col in (2,3): stem,c='24246','dark red'
                if row==5 and col in (1,4): stem,c='54200','dark tan' if blonde else hair
                if row==0 and col in (0,5): stem,c='98138','pearl gold'
                if blonde and row==3 and col==3: stem,c='25269',skin
            cell(col,row,stem,c,180 if row==5 and col==4 else 0)
    cap=b.rect(-2.5,-1.5,6,4,16,skin if cat else hair,'plate')[0]
    if cat:
        # Outward-facing ball joints securely carry both flattened triangular ears.
        for side in (-1,1):
            target=cap.stud.near((side*30,-136,-10))
            mount=a.attach('22890',to=target,by=('hole',0),orient=ID if side==1 else spin(UP,180),color='white')
            ear=Assembly('angled cat ear '+str(side))
            socket=ear.add('14418',color='white')
            ep=ear.attach('3022',to=socket.open[0],by=('hole',0),orient=ID,color='white')
            ear_core=ear.attach('3003',to=ep.stud[0],by=('hole',0),orient=ID,color='white')
            ear.attach('3043',to=ear_core.stud[2],by=('hole',0),orient=spin(UP,90),color='white')
            ori=spin((0,0,1),side*18)@(spin(UP,180) if side==1 else ID)
            a.attach(ear,to=mount.ball[0],by=socket.ball[0],orient=ori)
        for xx in (-1.5,-.5,.5,1.5):
            p=b.rect(xx,.5,1,1,17,'white','plate')[0]
            a.attach('54200',to=p.stud[0],by=('hole',0),color='white')
    else:
        # Curved crown sections meet at their low ends without overlapping.
        for x in (-2.5,-1.5,-.5,.5,1.5,2.5):
            for z in (-1.5,.5):
                target=cap.stud.near((20*x,-136,20*z))
                a.attach('11477',to=target,by=('hole',1),orient=ID,color='tan' if blonde and x in (-2.5,2.5) else hair)
    return a,base.tube.near((0,8,0))


def build():
    scene=Assembly('THE DINNER DISAGREEMENT'); b=Builder(scene)
    # Two crossed courses give the large, low display plinth a single connected shell.
    for z in range(0,32,8):
        for x in range(0,48,16): b.rect(x,z,16,8,-2,'black','plate')
    for z,d in ((0,4),(4,8),(12,8),(20,8),(28,4)):
        for x,w in ((0,4),(4,8),(12,8),(20,8),(28,8),(36,8),(44,4)):
            b.rect(x,z,w,d,-1,'dark bluish gray','plate')
    # Walnut rails frame recessed warm fabric panels on the restaurant partition.
    for h in range(0,24,3):
        if h in (0,3,21): b.rect(1,2,46,2,h,'reddish brown')
        else:
            b.rect(1,2,46,1,h,'reddish brown')
            for xx in range(1,47):
                if xx in (9,17,25,33,41):
                    post=b.side(xx,3,h,'reddish brown')
                    scene.attach('3070b',to=post.open[0],by=('hole',0),color='reddish brown')
                else: b.rect(xx,3,1,1,h,'reddish brown' if xx in (1,46) else 'dark tan')
        b.rect(1,4,2,11,h,'reddish brown' if h in (0,3,21) else 'dark tan')
        b.rect(45,4,2,9,h,'reddish brown' if h in (0,3,21) else 'dark tan')
    b.rect(1,2,46,2,24,'dark brown','tile')
    b.rect(1,4,2,11,24,'dark brown','tile')
    b.rect(45,4,2,9,24,'dark brown','tile')
    # All chairs have substantial feet, walnut frames and padded burgundy surfaces.
    def chair(x,z,occupied=False):
        for xx in (x,x+5):
            for zz in (z,z+5):
                for h in range(0,21,3): b.rect(xx,zz,1,1,h,'dark brown')
        b.rect(x,z,6,7 if occupied else 6,21,'reddish brown','plate')
        b.rect(x,z,6,7 if occupied else 6,22,'dark red','plate')
        if not occupied: b.rect(x,z+1,6,5,23,'dark red','tile')
        for h in range(23,44,3):
            if h in (26,29,32,35,38,41):
                for xx in range(x,x+6):
                    p=b.side(xx,z,h,'reddish brown')
                    scene.attach('3070b',to=p.open[0],by=('hole',0),color='dark red')
            else: b.rect(x,z,6,1,h,'reddish brown')
        b.rect(x,z,6,1,44,'dark brown','tile')
    chair(38,16,True); chair(24,5); chair(20,26)
    for xx in (38,40,41,43): b.rect(xx,22,1,1,23,'dark red','tile')
    # Table: braced double pedestal, thick walnut apron, cream linen cover.
    for x in (20,31):
        b.rect(x,16,3,8,0,'dark brown','plate')
        for h in range(1,31,3): b.rect(x+1,18,1,4,h,'reddish brown')
    b.rect(18,13,18,13,31,'reddish brown','plate')
    b.rect(18,13,18,13,32,'white','plate')
    # Cat sits squarely on the cushion; its small paws project forward.
    for h,w,d,xx,zz in ((23,6,5,38,17),(26,5,4,38,18),(29,5,4,38,18),(32,4,3,39,18),(35,4,3,39,18),(38,4,3,39,18)):
        b.rect(xx,zz,w,d,h,'white')
    b.rect(39,18,4,3,41,'white','plate')
    for xx in (39,42):
        for h in (23,26,29,32): b.rect(xx,22,1,1,h,'white')
        b.rect(xx,22,1,1,35,'white','tile')
    # White curled tail wraps along the seat edge.
    b.rect(43,18,1,4,26,'white')
    b.rect(43,21,1,1,29,'white','tile')
    b.rect(43,18,1,3,29,'white','tile')
    b.rect(38,18,1,4,32,'white','tile')
    b.rect(39,21,4,1,32,'white','tile')
    neck=b.rect(40,19,2,2,42,'white')[0]
    jumper=scene.attach('87580',to=neck.stud[0],by=('hole',0),orient=ID,color='white')
    cat,anchor=head('cat'); scene.attach(cat,to=jumper.open[0],by=anchor,orient=spin(UP,32))
    # Blonde: offset layers produce the pronounced lean across the table.
    for xx in (7,11):
        b.rect(xx,18,3,5,0,'black','plate')
        for h in range(1,22,3): b.rect(xx,18,2,4,h,'black')
    b.rect(7,18,6,4,22,'black','plate')
    for h,xx in ((23,7),(26,8),(29,9),(32,10),(35,11),(38,12),(41,12),(44,12)):
        b.rect(xx,18,6,4,h,'black')
    for hh,xx in ((26,7),(29,8),(32,9),(35,10),(38,11)):
        b.rect(xx,18,1,4,hh,'black','tile')
    b.rect(12,18,6,4,47,'black','plate')
    # Bare shoulders above a horizontal off-the-shoulder neckline.
    b.rect(12,18,6,4,48,'light nougat','plate')
    b.rect(12,18,6,4,49,'light nougat')
    b.rect(14,19,2,2,52,'light nougat','plate')
    neck=b.rect(14,19,2,2,53,'light nougat')[0]
    j=scene.attach('87580',to=neck.stud[0],by=('hole',0),orient=ID,color='light nougat')
    woman,anchor=head('blonde'); scene.attach(woman,to=j.open[0],by=anchor,orient=spin(UP,-28))
    for xx,zz in [(13,z) for z in (18,19,20)]+[(x,z) for x in (14,15) for z in (18,21)]+[(16,z) for z in range(18,22)]:
        b.rect(xx,zz,1,1,52,'light nougat','tile')
    # A broad two-layer arm connects directly to the shoulder; its hand has one raised index.
    b.rect(17,21,14,2,52,'light nougat','plate')
    b.rect(18,21,13,2,53,'light nougat','plate')
    b.rect(18,21,10,2,54,'light nougat','tile')
    b.rect(28,21,3,2,54,'light nougat')
    b.rect(30,21,4,1,57,'light nougat','plate')
    b.rect(31,21,3,1,58,'light nougat','tile')
    for xx in (28,29,30): b.rect(xx,22,1,1,57,'light nougat','tile')
    # The second arm bends down to brace its palm on the table's left edge.
    for h in (34,37,40,43,46,49): b.rect(12,22,2,2,h,'light nougat')
    b.rect(12,21,2,3,52,'light nougat','plate')
    b.rect(12,22,6,2,33,'light nougat','plate')
    b.rect(14,22,4,2,34,'light nougat','tile')
    # Brunette behind her: feet, dark trousers, a muted blue blouse and shoulders.
    for xx in (3,7):
        b.rect(xx,8,3,5,0,'black','plate')
        for h in range(1,31,3): b.rect(xx,8,2,4,h,'dark bluish gray')
    b.rect(3,8,6,4,31,'dark bluish gray','plate')
    for h in range(32,53,3): b.rect(3,8,6,4,h,'sand blue')
    b.rect(3,8,6,4,53,'sand blue','plate')
    b.rect(5,9,2,2,54,'light nougat')
    n=b.rect(5,9,2,2,57,'light nougat','plate')[0]
    j=scene.attach('87580',to=n.stud[0],by=('hole',0),orient=ID,color='light nougat')
    woman,anchor=head('brunette'); scene.attach(woman,to=j.open[0],by=anchor,orient=spin(UP,-12))
    for xx in range(3,9):
        for zz in range(8,12):
            if (xx in (3,4,7,8) and zz in (10,11)) or (xx in (5,6) and zz in (9,10)): continue
            b.rect(xx,zz,1,1,54,'sand blue','tile')
    # Arms reach forward; hooked fingers descend along both exposed shoulders.
    b.rect(3,10,2,8,54,'sand blue','plate')
    b.rect(3,16,9,2,55,'sand blue','plate')
    b.rect(11,17,2,4,52,'light nougat')
    b.rect(11,18,2,3,55,'light nougat','tile')
    b.rect(11,18,1,3,49,'light nougat')
    b.rect(7,10,2,8,54,'sand blue','plate')
    b.rect(8,14,11,2,55,'sand blue','plate')
    b.rect(17,15,2,6,52,'light nougat')
    b.rect(17,16,2,5,55,'light nougat','tile')
    b.rect(18,18,1,3,49,'light nougat')
    # Table settings, reserved studs surrounded by smooth linen tiles.
    reserved=set()
    def reserve(x,z,w,d): reserved.update((xx,zz) for xx in range(x,x+w) for zz in range(z,z+d))
    # A broad, shallow white salad plate right in front of the cat.
    reserve(30,18,6,6)
    plate=scene.add('11213',pose=move(650,-8*34,410),color='white')
    salad=scene.attach('4032',to=plate.stud.near((640,-272,400)),by=('hole',0),orient=ID,color='green')
    for i,s in enumerate(salad.stud):
        scene.attach('54200' if i%2 else '25269',to=s,by=('hole',0),yaw=90*i,color=('lime','bright green','dark green','green')[i])
    # Additional curved leaves remain attached around the salad mound.
    for target,c in (((600,-272,410),'lime'),((700,-272,410),'dark green'),((650,-272,370),'green'),((650,-272,450),'lime')):
        scene.attach('25269',to=plate.stud.near(target),by=('hole',0),yaw=35,color=c)
    reserve(20,14,4,4)
    plate2=scene.add('60474',pose=move(430,-8*34,310),color='white')
    # Glassware: foot, slender stem, clear bowl, open upper rim.
    for xx,zz in ((26,15),(34,15),(28,24),(20,24)):
        reserve(xx,zz,2,2)
        p=b.rect(xx,zz,2,2,33,'trans clear','plate')[0]
        foot=scene.attach('87580',to=p.stud[0],by=('hole',0),orient=ID,color='trans clear')
        stem=scene.attach('6141',to=foot.open[0],by=('tube',0),color='trans clear')
        stem=scene.attach('6141',to=stem.stud[0],by=('tube',0),color='trans clear')
        scene.attach('3941',to=stem.stud[0],by=('tube',0),orient=ID,color='trans clear')
    for xx,zz in ((24,18),(27,18),(25,22)):
        reserve(xx,zz,2,3)
        b.rect(xx,zz,2,3,33,'white','plate')
        b.rect(xx,zz,2,3,34,'white','plate')
        b.rect(xx+1,zz,1,3,35,'white','tile')
        b.rect(xx,zz+1,1,2,35,'white','tile')
        p=b.rect(xx,zz,1,1,35,'white','plate')[0]
        scene.attach('54200',to=p.stud[0],by=('hole',0),orient=spin(UP,90),color='white')
    # Forks and knives use silver rods and pronged grille tiles at this larger scale.
    for xx,zz in ((19,19),(23,21),(24,13),(31,14)):
        reserve(xx,zz,1,4)
        b.rect(xx,zz,1,2,33,'light bluish gray','tile')
        p=b.rect(xx,zz+2,1,1,33,'light bluish gray','plate')[0]
        scene.attach('2412b',to=p.stud[0],by=('hole',0),orient=spin(UP,90),color='light bluish gray')
    # Linen tile field avoids every attachment beneath a setting.
    for xx in range(18,36):
        for zz in range(13,26):
            if (xx,zz) not in reserved: b.rect(xx,zz,1,1,33,'white','tile')
    # Cut-stone floor, with an uninterrupted narrow frame around the diorama.
    def floor_color(xx,zz):
        return 'dark tan' if xx in (0,47) or zz in (0,31) else ('tan' if ((xx//4+zz//4)%2)==0 else 'light bluish gray')
    for zz in range(32):
        for xx in range(48):
            if (xx,zz) in b.ground: continue
            c=floor_color(xx,zz)
            if xx<47 and zz<31 and all((x,z) not in b.ground and floor_color(x,z)==c for x in (xx,xx+1) for z in (zz,zz+1)):
                b.rect(xx,zz,2,2,0,c,'tile')
            elif xx<47 and (xx+1,zz) not in b.ground and floor_color(xx+1,zz)==c:
                b.rect(xx,zz,2,1,0,c,'tile')
            else: b.rect(xx,zz,1,1,0,c,'tile')
    return scene

if __name__=='__main__':
    m=build()
    output=Path(__file__).resolve().parent
    check(m)
    m.write(output/'model.mpd')
    view(m,output/'preview.png',az=195,el=26,width=1600,height=1100)

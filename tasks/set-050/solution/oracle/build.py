"""Drawing Hands: an architectural LEGO interpretation of the drawing paradox.

The paper is a tiled mosaic on a cross bonded black plinth. Each hand is a
separate, reusable relief sculpture, with a continuous stepped underside and
curved caps. The pencils use real hollow round bricks, a concealed ball joint,
and a graphite bar threaded into the sharpening cone.
"""
from math import sqrt
import numpy as np
from brickagent import Assembly, Pose, ID, UP, at, move, spin, check, view

SKIN = 'light nougat'
INK = 'dark bluish gray'

# Rectangles are specified by the first stud, rather than by part origins.
PLATES = [(8,8,'41539'), (8,4,'3035'), (4,8,'3035'),
          (4,4,'3031'), (8,2,'3034'), (2,8,'3034'),
          (6,2,'3795'), (2,6,'3795'), (4,2,'3020'), (2,4,'3020'),
          (3,2,'3021'), (2,3,'3021'), (2,2,'3022'),
          (4,1,'3710'), (1,4,'3710'), (3,1,'3623'), (1,3,'3623'),
          (2,1,'3023'), (1,2,'3023'), (1,1,'3024')]
TILES = [(4,2,'87079'), (2,4,'87079'), (2,2,'3068b'),
         (8,1,'4162'), (1,8,'4162'), (6,1,'6636'), (1,6,'6636'),
         (4,1,'2431'), (1,4,'2431'), (3,1,'63864'), (1,3,'63864'),
         (2,1,'3069b'), (1,2,'3069b'), (1,1,'3070b')]

def rect(model, stem, x, z, nx, nz, y, color):
    # All these rectangular parts have their long direction along X.
    rot = spin(UP,90) if nz > nx else ID
    return model.add(stem, pose=move(20*(x+(nx-1)/2),y,20*(z+(nz-1)/2)) @ rot, color=color)

def pave(model, cells, y, color, catalog=TILES, phase=0):
    """Greedy exact grid packing, returning the occupied studs and their parts."""
    cells = set(cells)
    owners = {}
    while cells:
        # Alternating the scan direction bonds seams in consecutive layers.
        x,z = min(cells, key=lambda p:(p[1],p[0])) if not phase else max(cells,key=lambda p:(p[1],p[0]))
        for nx,nz,stem in catalog:
            ox,oz = (x,z) if not phase else (x-nx+1,z-nz+1)
            footprint = {(i,j) for i in range(ox,ox+nx) for j in range(oz,oz+nz)}
            if footprint <= cells:
                part=rect(model,stem,ox,oz,nx,nz,y,color)
                for p in footprint: owners[p]=part
                cells -= footprint
                break
    return owners


def sculpted_hand():
    hand=Assembly('hand - sculpted relief')
    intervals={}
    caps=[]
    def ramp(x,z,width,low,reverse=False,contour=False):
        for zz in range(z,z+width):
            hh=low
            if contour:
                hh-=max(0,abs(zz-.5)-1.5)//1
                hh=int(hh)
            caps.append((x,zz,hh,reverse))
            intervals[x,zz]=(max(0,(x-1)//2),hh+int(reverse))
            intervals[x+1,zz]=(max(0,x//2),hh+int(not reverse))
    ramp(0,-2,5,1)
    ramp(2,-2,5,6)
    ramp(4,-3,7,11,contour=True)
    ramp(6,-3,8,14,contour=True)
    ramp(8,-3,8,14,contour=True)
    # Knuckles and descending distal phalanges, rather than upright pillars.
    ramp(10,3,2,11,True)
    ramp(10,1,2,14)
    ramp(12,1,2,12,True)
    ramp(10,-1,2,16)
    ramp(12,-1,2,14,True)
    ramp(10,-3,2,17)
    ramp(12,-3,2,16,True)
    # The thumb is a separate lobe on the inside edge of the hand.
    ramp(4,-5,2,5)
    ramp(6,-5,2,9)
    ramp(8,-5,2,12)
    ramp(10,-5,1,14)
    intervals[11,-3]=(5,16)
    intervals[12,-3]=(6,16)
    caps=[c for c in caps if not (c[1]==-3 and c[0] in (10,12))]

    # The curled finger pads have enough thickness for rounded front skins.
    for x,z,b in [(11,3,3),(11,4,3),(13,1,4),(13,2,4),(13,-1,5),(13,0,5)]:
        intervals[x,z]=(b,intervals[x,z][1])
    # Replace exact 3-plate intervals with side-stud bricks. This makes the
    # rounded side skin and fingernails structural parts of the sculpture.
    reserved=set()
    side_jobs=[]
    def side(x,z,h,positive):
        b,t=intervals[x,z]
        if h-3<b or h>t:return
        for level in range(h-2,h+1):reserved.add((x,z,level))
        side_jobs.append((x,z,h,positive))
    for x,z,h in [(4,3,8),(5,3,9),(6,4,10),(7,4,11),(8,4,10),(9,4,11),(10,4,10)]:
        side(x,z,h,True)
    for x,z,h in [(4,-5,4),(5,-5,5),(6,-5,7),(7,-5,8),(8,-5,10),(9,-5,11),(10,-5,13),(11,-5,14)]:
        side(x,z,h,False)
    front_jobs=[]
    for x,z,h in [(11,3,6),(13,1,7),(13,-1,9),(13,-3,11)]:
        if not any((x,j,k) in reserved for j in (z,z+1) for k in range(h-2,h+1)):
            for j in (z,z+1):
                for k in range(h-2,h+1):reserved.add((x,j,k))
            front_jobs.append((x,z,h))
    nail_jobs=[]
    for x,z,h in [(11,3,11),(13,1,12),(13,-1,14),(13,-3,16)]:
        # The final index segment at z=-3 remains a little shorter near the grip.
        if all(intervals.get((x,j),(0,0))[0]<=h-3 and intervals.get((x,j),(0,0))[1]>=h for j in (z,z+1)):
            if not any((x,j,k) in reserved for j in (z,z+1) for k in range(h-2,h+1)):
                for j in (z,z+1):
                    for k in range(h-2,h+1):reserved.add((x,j,k))
                nail_jobs.append((x,z,h))
    top_studs={}
    for h in range(1,max(t for b,t in intervals.values())+1):
        cells={p for p,(b,t) in intervals.items() if b<h<=t and (*p,h) not in reserved}
        # A real cross seam joins the rising wrist to the cantilevered palm.
        layer={}
        if h in (3,7):
            bridge={(3,0),(4,0)} if h==3 else {(9,-5),(10,-5)}
            layer.update(pave(hand,bridge,-8*h,SKIN,PLATES));cells-=bridge
        layer.update(pave(hand,cells,-8*h,SKIN,PLATES,phase=h%2))
        for pt,owner in layer.items():
            if intervals[pt][1]==h:top_studs[pt]=(owner,h)
    for x,z,h,positive in side_jobs:
        rot=spin(UP,180) if positive else ID
        brick=hand.add('87087',pose=at(x=x,y=-h,z=z)@rot,color=SKIN)
        if intervals[x,z][1]==h:top_studs[x,z]=(brick,h)
        skin_rot=spin((1,0,0),-90)@spin(UP,180) if positive else spin((1,0,0),90)
        hand.attach('11477',to=brick.open[0],by=('hole',1),orient=skin_rot,color=SKIN)
    nail_rot=Pose((0,-1,0,0,0,-1,1,0,0))
    for x,z,h in front_jobs:
        brick=hand.add('11211',pose=at(x=x,y=-h,z=z+.5)@spin(UP,90),color=SKIN)
        hand.attach('15068',to=brick.open[0],by=('hole',2),orient=nail_rot,color=SKIN)
    for x,z,h in nail_jobs:
        brick=hand.add('11211',pose=at(x=x,y=-h,z=z+.5)@spin(UP,90),color=SKIN)
        for j in (z,z+1):
            if intervals[x,j][1]==h:top_studs[x,j]=(brick,h)
        hand.attach('1748',to=brick.open[0],by=('hole',0),orient=nail_rot,color='white')
    pending=set(caps)
    for x,z,h,reverse in sorted(caps):
        if (x,z,h,reverse) not in pending:continue
        rot=spin(UP,90 if reverse else -90)
        lx=x+1 if reverse else x
        owner,hh=top_studs[lx,z]
        target=owner.stud.near((20*lx,-8*h,20*z))
        neighbor=(x,z+1,h,reverse)
        if neighbor in pending:
            # A two-wide curved skin gives the palm and fingers broad surfaces.
            index=2 if reverse else 3
            hand.attach('15068',to=target,by=('hole',index),orient=rot,color=SKIN)
            pending.remove(neighbor)
        else:
            hand.attach('11477',to=target,by=('hole',1),orient=rot,color=SKIN)
        pending.remove((x,z,h,reverse))
    owner,h=top_studs[11,-3]
    support=hand.attach('3023',to=owner.stud.near((220,-128,-60)),by=('hole',0),orient=ID,color=SKIN)
    support=hand.attach('3023',to=support.stud[0],by=('hole',0),orient=ID,color=SKIN)
    mount=hand.attach('22890',to=support.stud[0],by=('hole',0),orient=ID,color=SKIN)
    return hand,mount.ball[0],intervals


def pencil(distance):
    pen=Assembly('yellow pencil - wood graphite ferrule eraser')
    cone=pen.add('4589',color='tan')
    last=cone
    # Place the concealed socket at a multiple-of-eight interval which leaves
    # 6-14 LDU of graphite visible above the cone's narrow end.
    origin=8*round((distance-16)/8)
    # Cone bottom is at 24; the joint is 4 below its plate origin.
    body_len=int(origin-24)
    n=body_len//24
    spacers=(body_len%24)//8
    for i in range(n):
        last=pen.attach('3062b',to=last.tube[0],by=('open',0),orient=ID,color='yellow')
    for i in range(spacers):
        last=pen.attach('6141',to=last.tube[0],by=('stud',0),orient=ID,color='yellow')
    socket=pen.attach('14704',to=last.tube[0],by=('open',0),orient=ID,color=SKIN)
    # The end of the pencil extends past the fingers, giving the drawing gesture
    # a clearly visible shaft and eraser above the paper.
    last=pen.attach('3062b',to=socket.hole[0],by=('open',0),orient=ID,color='yellow')
    for i in range(2):
        last=pen.attach('3062b',to=last.tube[0],by=('open',0),orient=ID,color='yellow')
    for i in range(3):
        last=pen.attach('6141',to=last.tube[0],by=('stud',0),orient=ID,color='flat silver')
    last=pen.attach('3062b',to=last.tube[0],by=('open',0),orient=ID,color='sand red')
    cap_pin=pen.attach('4274',to=last.socket[0],by=('pin',0),orient=spin((0,0,1),90),seat='center',slide=-3,color='sand red')
    pen.attach('6908',to=cap_pin.open[0],by=('hole',0),orient=spin((1,0,0),180),color='sand red')
    finger=pen.attach('87087',to=socket.open[1],by=('hole',0),orient=spin(UP,180),color=SKIN)
    pen.attach('24246',to=finger.open[0],by=('hole',0),orient=spin((1,0,0),-90),color='white')
    pen.attach('98138',to=finger.stud[0],by=('tube',0),orient=ID,color=SKIN)
    joint=np.array(socket.ball[0].at)
    # The graphite is a continuous bar passing through the hollow sharpening
    # cone and into the barrel. Its exposed end is adjusted with the legal slide.
    axial=sqrt(distance*distance-joint[0]**2-joint[2]**2)
    tip_y=joint[1]-axial
    pen.attach('30374',to=cone.clip[0],by=('bar',0),orient=ID,
               slide=-36-tip_y,color='black')
    return pen,socket.ball[0],np.array((0.,tip_y,0.))


def aim(source, target):
    """Map source exactly onto target, choosing roll to hide the socket below."""
    a=source/np.linalg.norm(source); b=target/np.linalg.norm(target)
    sa=np.array((0.,0.,1.)); sa-=a*np.dot(a,sa); sa/=np.linalg.norm(sa)
    tb=np.array((0.,-1.,0.)); tb-=b*np.dot(b,tb); tb/=np.linalg.norm(tb)
    A=np.column_stack((a,sa,np.cross(a,sa)))
    B=np.column_stack((b,tb,np.cross(b,tb)))
    return Pose(tuple((B@A.T).ravel()))


def build(roll=-30):
    scene=Assembly('DRAWING HANDS')
    plinth=Assembly('shallow black plinth - bonded plates')
    # Foundation 8x8 squares, then a half-square offset upper course.
    for z in range(0,40,8):
        for x in range(0,56,8): rect(plinth,'41539',x,z,8,8,0,'black')
    # Offset rectangular fields force upper plates to bridge lower seams.
    for z0,z1 in [(0,4),(4,12),(12,20),(20,28),(28,36),(36,40)]:
        for x0,x1 in [(0,4),(4,12),(12,20),(20,28),(28,36),(36,44),(44,52),(52,56)]:
            pave(plinth,{(x,z) for x in range(x0,x1) for z in range(z0,z1)},-8,'black',PLATES)
    border={(x,z) for x in range(56) for z in range(40) if x<2 or x>53 or z<2 or z>37}
    pave(plinth,border,-16,'black')
    scene.add(plinth)
    paper=Assembly('white sheet and unfinished cuff drawings')
    sheet={(x,z) for x in range(2,54) for z in range(2,38)}
    pave(paper,sheet,-16,'white',PLATES)
    hand,joint,intervals=sculpted_hand()
    root=at(x=10,y=-2,z=28)
    inverse=at(x=45,y=-2,z=11) @ spin(UP,180)
    occ1=scene.add(hand,pose=root)
    occ2=scene.add(hand,pose=inverse)
    # Every visible paper detail is a flush tile at the paper's own surface.
    occupied=set()
    for pose in (root,inverse):
        for (x,z),(b,t) in intervals.items():
            if b==0:
                v=pose((x*20,0,z*20)); occupied.add((round(v[0]/20),round(v[2]/20)))
    marks={}
    def mark(x,z,c=INK):
        if (x,z) in sheet: marks[x,z]=c
    # The left sleeve has a taper, an open wrist oval, doubled cuff seam, button,
    # and light hatching. Missing contour segments occur at the pencil tip.
    outline=[(3,z) for z in range(23,33)]
    outline += [(x,21) for x in range(4,10)] + [(x,34) for x in range(4,9)]
    outline += [(9,22),(10,22),(11,23),(12,25),(13,26),(13,27),(13,28)]
    outline += [(9,33),(10,33),(11,32),(12,31),(13,30)]
    outline += [(8,z) for z in range(24,33)]
    for x,z in outline: mark(x,z)
    for x,z in [(4,24),(5,25),(4,27),(5,28),(4,30),(5,31),(6,33)]: mark(x,z,'light bluish gray')
    mark(6,28,'black')
    # Deliberate symmetry makes each pencil arrive at the other's unfinished cuff.
    for (x,z),c in list(marks.items()): mark(55-x,39-z,c)
    for p in occupied: marks.pop(p,None)
    unfilled=sheet-occupied
    for c in ('white',INK,'light bluish gray','black'):
        cells={p for p in unfilled if marks.get(p,'white')==c}
        if c=='black':
            for x,z in cells:paper.add('98138',pose=at(x=x,y=-3,z=z),color=c)
        else:
            pave(paper,cells,-24,c)
    scene.add(paper)
    # Graphite tip centers sit one bar radius above the surface; the lower rim
    # touches the paper. They touch the unfinished contours, not the wrists.
    for occ, target in [(occ1,(45*20,-27.85,18*20)),(occ2,(10*20,-27.85,21*20))]:
        receiving=occ.connector(joint)
        delta=np.array(target)-np.array(receiving.at)
        pen,pen_joint,tip=pencil(float(np.linalg.norm(delta)))
        q=tip-np.array(pen_joint.at)
        scene.attach(pen,to=receiving,by=pen_joint,orient=spin(delta,roll) @ aim(q,delta))
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=20,el=48,width=1600,height=1100)

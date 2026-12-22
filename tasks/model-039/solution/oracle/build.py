"""The Strawbound Sorcerer — a yellow turtle wizard in flight."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view
import numpy as np

class Builder:
    """Lay out exact stud-grid parts and record the first available stud join."""
    def __init__(self, title):
        self.m = Assembly(title)
        self.placed = []
    def put(self, stem, x, y, z, color, rot=ID):
        pose = move(x,y,z) @ rot
        for source in connectors(stem, 'hole'):
            pt = np.array(pose.matrix)[:3,:3] @ source.at + np.array([x,y,z])
            axis = np.array(pose.matrix)[:3,:3] @ source.axis
            for prev in reversed(self.placed):
                if isinstance(prev.what,Assembly): continue
                for kind in ('stud','open'):
                    for target in getattr(prev,kind):
                        if compatible(target,source) and np.linalg.norm(np.array(target.at)-pt)<1e-6 and np.linalg.norm(np.array(target.axis)-axis)<1e-6:
                            p = self.m.attach(stem, to=target, by=source, orient=rot, color=color)
                            self.placed.append(p)
                            return p
        p=self.m.add(stem, pose=pose, color=color)
        self.placed.append(p)
        return p
    def attach(self,*args,**kwargs):
        p=self.m.attach(*args,**kwargs)
        self.placed.append(p)
        return p


def shell():
    b=Builder('Shell • jade scutes')
    base=b.put('74611',0,0,0,'dark green')
    for x in (-20,20):
        for z in (-30,30):
            b.put('3039',x,-24,z,'olive green' if x<0 else 'green',ID if z<0 else spin(UP,180))
    for x in (-30,30):
        b.put('3039',x,-24,0,'green',spin(UP,-90 if x<0 else 90))
    b.put('3022',0,-8,0,'dark green')
    b.put('30367a',0,-32,0,'olive green')
    b.put('98138',0,-40,0,'olive green')
    # Smooth scute centers and a scalloped dark-green rim.
    for p in list(b.placed):
        if p.what=='3039':
            b.attach('3069b',to=p.stud[0],by=('hole',0),orient=p.pose,color='olive green' if p.color!=2 else 'green')
    for c in base.stud:
        x,_,z=c.at
        if abs(x)>=70 or abs(z)>=70 or (abs(x)==50 and abs(z)>=30):
            if x==10 and z==70:
                b.attach('4589',to=c,by=('tube',0),color='yellow')
            else:
                b.attach('98138',to=c,by=('tube',0),color='dark green')
    return b.m,base.tube[14]


def raised_arm():
    b=Builder('Raised sleeve and ruby wand')
    root=b.put('14418',0,0,0,'blue')
    b.put('3795',-40,-8,10,'blue')
    b.put('3001',-20,-32,10,'blue')
    b.put('3023',-50,-40,10,'blue',spin(UP,90))
    b.put('3023',-50,-48,10,'blue',spin(UP,90))
    b.put('3023',-30,-40,10,'blue',spin(UP,90))
    b.put('93606',-20,-56,10,'blue',spin(UP,90))
    palm=b.put('30367a',-80,-32,10,'yellow')
    grip=b.attach('61252',to=palm.open[0],by=('hole',0),orient=ID,color='yellow')
    wr=spin((0,0,1),-90)
    wand=b.attach('63965a',to=grip.clip[0],by=('bar',1),orient=wr,color='pearl gold')
    cup=b.attach('4589',to=wand.bar[0],by=('clip',0),orient=wr,slide=44,color='pearl gold')
    b.attach('30153',to=cup.open[0],by=('post',0),orient=wr,color='trans red')
    return b.m,root.ball[0]


def link_orientation(start,end):
    from brickagent.pose import Pose
    dx=np.array(start)-np.array(end)
    dx/=np.linalg.norm(dx)
    dy=np.array((0.,0.,1.))
    dy-=dx*np.dot(dx,dy)
    dy/=np.linalg.norm(dy)
    dz=np.cross(dx,dy)
    return Pose(tuple(np.column_stack((dx,dy,dz)).ravel()))


def dress_link(b,link):
    """A studded articulated bone hidden by a curved blue sleeve."""
    cover=b.attach('3022',to=link.open[0],by=('hole',0),orient=link.pose,color='blue')
    b.attach('15068',to=cover.stud[0],by=('hole',2),orient=link.pose,color='blue')


def build():
    """Return the complete 178-piece display model, with no export side effects."""
    b=Builder('The Strawbound Sorcerer')
    # A low, round midnight-blue plinth and a transparent flying support.
    base=b.put('6177',0,160,0,'black')
    b.put('6177',0,152,0,'dark blue')
    b.put('18674',0,144,0,'pearl gold')
    for y in (120,96,72,48,24):
        b.put('3062b',0,y,0,'trans clear')
    b.put('3022',0,16,0,'reddish brown')
    # Laminated wooden broom spine; straw bristles fan out at the rear.
    b.put('4282',-80,8,0,'dark brown')
    b.put('3022',100,8,0,'dark brown')
    b.put('2445',-40,0,0,'reddish brown')
    b.put('3022',100,0,0,'reddish brown')
    b.put('3544',-240,0,30,'tan',spin(UP,90))
    b.put('3545',-240,0,-30,'tan',spin(UP,90))
    for sign in (-1,1):
        z=sign*10
        b.put('3460',-240,-8,z,'tan')
        b.put('6636',-260,-16,z,'tan')
        b.put('3023',-260,-8,sign*30,'tan')
        b.put('3022',-300,-8,sign*40,'tan')
        b.put('2431',-280,-16,sign*30,'dark tan')
        b.put('63864',-310,-16,sign*50,'tan')
    for x in (-190,-170):
        b.put('2412b',x,-16,0,'tan',spin(UP,90))
    b.put('3022',-140,-8,0,'dark brown')
    b.put('3068b',-140,-16,0,'dark brown')
    # Polished wood on the exposed front of the broom.
    for z in (-10,10):
        b.put('3069b',80,-8,z,'reddish brown')
        if z<0:
            b.put('3070b',110,-8,z,'dark brown')
    # Raised handle: a real round wooden bar runs through the yellow grip.
    mount=b.put('87087',110,-24,10,'reddish brown',spin(UP,90))
    rod=b.attach('63965a',to=mount.clip[0],by=('bar',1),orient=spin((0,0,1),90),color='reddish brown')
    # Body: broad lower robes taper to a narrow neck.
    b.put('3032',0,-8,0,'blue')
    for y in (-32,-56):
        b.put('3001',0,y,0,'blue')
        for x in (-50,50):
            b.put('11211' if y==-56 else '3004',x,y,0,'blue',spin(UP,90 if x>0 else -90))
    # Back studs for the shell, front studs for the robe trim.
    for x in (-30,-10,10,30):
        b.put('87087',x,-32,-30,'blue')
        b.put('87087',x,-56,-30,'blue')
    for x in (-30,-10,10,30):
        b.put('3005',x,-32,30,'blue')
    back=[]
    for x in (-10,10):
        back.append(b.put('87087',x,-56,30,'blue',spin(UP,180)))
    for x in (-30,30):
        b.put('3005',x,-56,30,'blue')
    # Swept shoulder slopes and a gold robe clasp.
    b.put('3037',0,-80,-10,'blue')
    b.put('3037',0,-80,10,'blue',spin(UP,180))
    for x in (-50,50):
        b.put('11477',x,-56,0,'blue')
    # Dark-blue lapels above a softly curved robe hem.
    for x in (-10,10):
        target=next(p for p in b.placed if p.what=='87087' and np.allclose(p.pose.t,(x,-56,-30)))
        b.attach('3069b',to=target.open[0],by=('hole',0),orient=spin((1,0,0),90) @ spin(UP,90),color='dark blue')
    front=next(p for p in b.placed if p.what=='87087' and np.allclose(p.pose.t,(-30,-56,-30)))
    b.attach('98138',to=front.open[0],by=('tube',0),color='pearl gold')
    for x in (-10,30):
        fold=next(p for p in b.placed if p.what=='87087' and np.allclose(p.pose.t,(x,-32,-30)))
        b.attach('15068',to=fold.open[0],by=('hole',2),orient=spin((1,0,0),90) @ spin(UP,180),color='blue')
    # Two dangling yellow feet with blue hems.
    for x in (-40,40):
        foot=b.put('11211',x,8,-30,'yellow')
        b.put('3023',x,0,-30,'blue')
        b.attach('15068',to=foot.open[1],by=('hole',2),orient=spin((1,0,0),90) @ spin(UP,180),color='yellow')
    # Turtle shell, mounted in the back's SNOT grid.
    sh,connector=shell()
    b.attach(sh,to=back[0].open[0],by=connector,orient=spin((1,0,0),-90),color='green')
    # Neck and a generous, friendly head.
    b.put('6143',0,-104,0,'yellow')
    b.put('3032',0,-112,0,'yellow')
    for y in (-136,-160):
        b.put('3001',0,y,0,'yellow')
        for x in (-50,50):
            b.put('11211' if y==-160 else '3004',x,y,0,'yellow',spin(UP,90 if x>0 else -90))
        b.put('3009',0,y,30,'yellow')
    lower=[]
    for x in (-40,0,40):
        lower.append(b.put('11211',x,-136,-30,'yellow'))
    eyes=[]
    bridge_holder=b.put('11211',0,-160,-30,'yellow')
    for x in (-50,-30,30,50):
        p=b.put('87087' if abs(x)==30 else '3005',x,-160,-30,'yellow')
        if abs(x)==30: eyes.append(p)
    b.put('2456',0,-184,-20,'yellow')
    b.put('2456',0,-184,20,'yellow')
    b.put('3032',0,-192,0,'yellow')
    for x in (-50,50):
        cheek=next(p for p in b.placed if p.what=='11211' and np.allclose(p.pose.t,(x,-160,0)))
        target=cheek.open.near((x+(-10 if x<0 else 10),-150,-10))
        orient=spin((0,0,1),90 if x>0 else -90) @ spin(UP,90 if x>0 else -90)
        b.attach('88930',to=target,by=('hole',3 if x>0 else 5),orient=orient,color='yellow')
    # Printed eyes sit inside the openings of a single round spectacle frame.
    for p in eyes:
        spacer=b.attach('6141',to=p.open[0],by=('tube',0),color='yellow')
        spacer=b.attach('6141',to=spacer.stud[0],by=('tube',0),color='yellow')
        lens=b.attach('4740',to=spacer.stud[0],by=('tube',0),color='white')
        b.attach('98138p07',to=lens.open[0],by=('tube',0),color='white')
    bridge=b.attach('3794b',to=bridge_holder.open[0],by=('hole',0),orient=spin((1,0,0),90),color='yellow')
    spacer=b.attach('6141',to=bridge.open[0],by=('tube',0),color='black')
    spacer=b.attach('6141',to=spacer.stud[0],by=('tube',0),color='black')
    b.attach('35365',to=spacer.stud[0],by=('hole',0),color='black')
    # Low, projecting muzzle beneath the clear spectacle rims.
    muzzle=b.attach('3795',to=lower[0].open[0],by=('hole',1),orient=spin((1,0,0),90),color='yellow')
    snout_orient=spin((1,0,0),90) @ spin(UP,90)
    b.attach('93273',to=muzzle.stud.near((30,-106,-48)),by=('hole',2),orient=snout_orient,color='yellow')
    for x in (-50,50):
        b.attach('54200',to=muzzle.stud.near((x,-106,-48)),by=('hole',0),orient=spin((1,0,0),90) @ spin(UP,90 if x>0 else -90),color='yellow')
    for x in (-50,30):
        b.attach('3069b',to=muzzle.stud.near((x,-126,-48)),by=('hole',0),orient=spin((1,0,0),90),color='yellow')
    b.attach('3069bp69',to=muzzle.stud.near((-10,-126,-48)),by=('hole',0),orient=spin((1,0,0),90),color='yellow')
    # Blue brim, gold hatband, and a sharply pointed crown.
    b.put('6177',0,-200,0,'blue')
    b.put('60474',0,-208,0,'pearl gold')
    b.put('3943b',0,-256,0,'blue')
    b.put('3942c',0,-304,0,'blue')
    b.put('4589',0,-328,0,'blue')
    # Ball joints place the two sleeves in distinct expressive poses.
    left_holder=next(p for p in b.placed if p.what=='11211' and np.allclose(p.pose.t,(-50,-56,0)))
    right_holder=next(p for p in b.placed if p.what=='11211' and np.allclose(p.pose.t,(50,-56,0)))
    left_spacer=b.attach('85861',to=left_holder.open.near((-60,-46,10)),by=('tube',0),color='blue')
    right_spacer=b.attach('85861',to=right_holder.open.near((60,-46,10)),by=('tube',0),color='blue')
    left_joint=b.attach('14417',to=left_spacer.open[0],by=('post',0),orient=spin((0,0,1),-90) @ spin(UP,90),color='blue')
    right_joint=b.attach('14417',to=right_spacer.open[0],by=('post',0),orient=spin((0,0,1),90) @ spin(UP,-90),color='blue')
    arm,arm_socket=raised_arm()
    b.attach(arm,to=left_joint.ball[0],by=arm_socket,orient=spin((0,0,1),50) @ spin((1,0,0),180),color='blue')
    # Palm is clipped around the actual wooden bar.
    start=np.array(right_joint.ball[0].at)
    grip_x=start[0]+30+np.sqrt(60**2-(-60-start[1])**2-(30-start[2])**2)
    hand=b.attach('61252',to=rod.bar[0],by=('clip',0),orient=ID,slide=grip_x-rod.bar[0].at[0],color='yellow')
    knuckle=b.attach('6141',to=hand.stud[0],by=('tube',0),orient=ID,color='yellow')
    palmplate=b.attach('4032a',to=knuckle.stud[0],by=('tube',0),orient=ID,color='yellow')
    palm=b.attach('30367a',to=palmplate.stud[0],by=('hole',0),orient=ID,color='yellow')
    wrist=b.attach('14418',to=palm.open[0],by=('post',0),orient=spin(UP,180),color='blue')
    b.attach('3069b',to=wrist.open[0],by=('hole',0),orient=spin(UP,180),color='blue')
    finish=np.array(wrist.ball[0].at)
    upper=b.attach('14419',to=right_joint.ball[0],by=('ball',1),orient=link_orientation(start,finish) @ spin((1,0,0),90),color='blue')
    dress_link(b,upper)
    # This contact closes the shoulder–arm–hand–broom loop.
    b.m.required_contacts = ((upper.ball[0], wrist.ball[0]),)
    return b.m

if __name__ == '__main__':
    model=build()
    check(model, contacts=model.required_contacts)
    out=Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model,out / 'preview.png',az=25,el=20)
    view(model,out / 'back.png',az=210,el=20)

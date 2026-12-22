from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, parts
import numpy as np

FRONT = spin((1,0,0),90)

class Sculptor:
    def __init__(self):
        self.model=Assembly('The playful scientist')
        self.studs={}
    def register(self,p):
        for typ in ('stud','open'):
            for c in getattr(p,typ):
                key=tuple(round(v,5) for v in (*c.at,*c.axis))
                self.studs[key]=c
        return p
    def put(self,stem,x,y,z,col,orient=ID,ground=False):
        pose=move(x,y,z) @ orient
        for c in connectors(stem,'hole'):
            q=pose.matrix @ np.array([*c.at,1.])
            axis=pose.matrix[:3,:3] @ np.array(c.axis)
            key=tuple(round(float(v),5) for v in (*q[:3],*axis))
            if key in self.studs:
                p=self.model.attach(stem,to=self.studs[key],by=(c.type,c.index),orient=orient,color=col)
                return self.register(p)
        if not ground:
            raise RuntimeError(f'No support for {stem} at {x,y,z}')
        return self.register(self.model.add(stem,pose=pose,color=col))
    def attach(self,stem,to,by,col,orient=FRONT):
        return self.register(self.model.attach(stem,to=to,by=by,orient=orient,color=col))
    def row(self,width,y,z,col,kind='brick'):
        ids={1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'} if kind=='brick' else {1:'3024',2:'3023',3:'3623',4:'3710',6:'3666',8:'3460'}
        return self.put(ids[width],0,y,z,col)
    def rectangle(self,w,d,y,col,xc=0,zc=0,plate=False):
        # Bonded two-stud-deep rows, chosen to bridge the previous layer.
        ids={2:'3022',4:'3020',6:'3795',8:'3034'} if plate else {2:'3003',4:'3001',6:'2456',8:'3007'}
        for zz in range(d//2):
            z=zc+20*(2*zz-(d/2-1))
            rem=w; start=xc-w*10
            while rem:
                n=min(rem,8)
                if n not in ids: n=2 if rem<4 else 4
                self.put(ids[n],start+n*10,y,z,col)
                start+=n*20; rem-=n


def build():
    b=Sculptor(); m=b.model
    # Small stepped museum plinth.
    b.put('3036',0,0,0,'black',ground=True)
    b.rectangle(8,6,-8,'dark bluish gray',plate=True)
    b.rectangle(4,4,-32,'black')
    b.rectangle(6,4,-40,'black',plate=True)
    for x in (-60,60):
        b.put('3068b',x,-16,-40,'black')
        b.put('3068b',x,-16,0,'black')
        b.put('3068b',x,-16,40,'black')
    for x in (-20,20):
        b.put('3069b',x,-16,-50,'black')
        b.put('3069b',x,-16,50,'black')
    # Jacket, broad shoulders and a white shirt.
    b.rectangle(8,4,-64,'dark bluish gray')
    b.rectangle(12,6,-72,'dark bluish gray',plate=True)
    b.rectangle(12,6,-96,'dark bluish gray')
    # Front edge on the next layer has sideways studs for the lapels.
    jacket=[]
    for x in (-60,-20,20,60):
        jacket.append(b.put('11211',x,-120,-50,'dark bluish gray'))
    b.rectangle(8,4,-120,'dark bluish gray',zc=0)
    b.row(8,-120,50,'dark bluish gray')
    for s in (-1,1):
        r=spin(UP,90*s)
        for z in (-40,0,40):
            b.put('3039',s*90,-120,z,'dark bluish gray',orient=r)
    # Sloping black lapels, attached to the front of the chest.
    for i,x in enumerate((-60,-20,20,60)):
        p=jacket[i]
        if abs(x)==20:
            b.attach('15068',p.open[0],('hole',2),'white',orient=FRONT)
        else:
            b.attach('15068',p.open[0],('hole',2),'black',orient=FRONT)
    b.rectangle(4,2,-128,'tan',plate=True)
    b.rectangle(4,2,-136,'tan',plate=True)
    b.put('3958',0,-144,0,'tan')
    # Chin and skull. The first level is narrower, then the cheeks widen.
    front={}
    side={}
    rear={}
    for y in (-168,-192,-216,-240,-264):
        width=6 if y==-168 else 8
        # Four stud deep interior, with a white rear rim on the upper skull.
        if width==6:
            b.rectangle(8,4,y,'tan',zc=0)
            b.row(8,y,50,'tan')
        else:
            b.rectangle(6,4,y,'tan',zc=0)
            for ss in (-1,1):
                for zz in (-30,-10,10,30):
                    side[(y,ss,zz)]=b.put('87087',ss*70,y,zz,'white' if y<=-216 else 'tan',orient=spin(UP,ss*90))
            for xx in (-60,-20,20,60):
                rear[(y,xx)]=b.put('11211',xx,y,50,'white',orient=spin(UP,180))
        xs=(-40,0,40) if width==6 else (-60,-20,20,60)
        for x in xs:
            if y==-192 and abs(x)==20:
                xx=-30 if x<0 else 30
                front[(y,x)]=b.put('87087',xx,y,-50,'black')
                continue
            col='white' if abs(x)==60 and y<=-216 else 'tan'
            front[(y,x)]=b.put('11211',x,y,-50,col)
    # The chin is a smooth rim below the open mouth.
    for x in (-40,0,40):
        b.attach('3069b',front[(-168,x)].open[0],('hole',0),'medium nougat' if x==0 else 'tan')
    for x in (-60,-20,20,60):
        p=front[(-192,x)]
        if abs(x)==20:
            b.attach('3070b',p.open[0],('hole',0),'black')
    # Horizontal pink tongue, with a red lower edge.
    tongue=b.put('3020',0,-176,-80,'dark pink',orient=spin(UP,90))
    b.put('3068b',0,-184,-80,'bright pink')
    b.put('1126',0,-184,-110,'bright pink')
    # Two thick curved locks form the parted mustache.
    for x in (-20,20):
        p=front[(-216,x)]
        backing=b.attach('3794b',p.open[0],('hole',0),'white')
        rot=FRONT @ spin(UP,100 if x<0 else -100)
        b.attach('11477',backing.open[0],('hole',1),'white',orient=rot)
    # Eye frames and dark pupils.
    eye_frames={}
    for x in (-20,20):
        p=front[(-240,x)]
        eye_frames[x]=b.attach('3023',p.open[0],('hole',0),'tan')
    for x,k in ((-20,0),(20,1)):
        eye=b.attach('3024',eye_frames[x].stud[k],('hole',0),'white')
        b.attach('98138p2g',eye.stud[0],('tube',0),'white',orient=FRONT @ spin(UP,180))
    # White curved brows taper toward the temples.
    for x in (-20,20):
        p=front[(-264,x)]
        rot=FRONT @ spin(UP,90 if x<0 else -90)
        b.attach('11477',p.open[0 if x<0 else 1],('hole',1),'white',orient=rot)
    b.attach('3069b',front[(-264,-20)].open[1],('hole',0),'tan')
    # A deep nose with a rounded cap, nestled between the eyes.
    nose=b.attach('3004',eye_frames[-20].stud[1],('hole',0),'tan')
    b.attach('11477',nose.stud[1],('hole',1),'tan',orient=FRONT @ spin(UP,90))
    # White crown, stepped and curved at the front and rear.
    b.rectangle(8,2,-288,'white')
    for x in (-40,40):
        b.put('3037',x,-288,-30,'white')
        b.put('3037',x,-288,30,'white',orient=spin(UP,180))
    for x in (-70,-50,-30,-10,10,30,50,70):
        b.put('50950',x,-312,-10,'white')
    # Hair wraps around both temples and the back of the skull.
    for ss in (-1,1):
        lateral=spin((0,0,1),90*ss)
        for yy in (-216,-240,-264):
            for zz in (-30,10):
                root=side[(yy,ss,zz)]
                backing=b.attach('3023',root.open[0],('hole',0),'white',orient=lateral @ spin(UP,90))
                b.attach('11477',backing.stud[0],('hole',1),'white',orient=lateral)
        b.attach('6141',side[(-192,ss,-30)].open[0],('tube',0),'tan',orient=lateral)
    back=spin((1,0,0),-90)
    for xx in (-60,-20,20,60):
        p=rear[(-264,xx)]
        spacer=b.attach('3023',p.open[1],('hole',0),'white',orient=back)
        panel=b.attach('3020',spacer.stud[0],('hole',1),'white',orient=back @ spin(UP,90))
        b.attach('93606',panel.stud[1],('hole',4),'white',orient=back)
    # Smooth cheek planes and shoulder surfaces finish the bust.
    for xx in (-60,60):
        b.attach('3069b',front[(-192,xx)].open[0],('hole',0),'tan')
        b.attach('3070b',front[(-240,xx)].open[1 if xx<0 else 0],('hole',0),'tan')
    for xx in (-60,60):
        for zz in (-20,20):
            b.put('3068b',xx,-128,zz,'dark bluish gray')
    for zz in (-50,50):
        for xx in (-40,40):
            b.put('2431',xx,-128,zz,'dark bluish gray')
    for zz in (-30,30):
        b.put('2431',0,-128,zz,'dark bluish gray')
    for xx in (-90,90):
        for zz in (-40,0,40):
            b.put('3069b',xx,-128,zz,'dark bluish gray',orient=spin(UP,90))
    # Angled white locks create the scientist's wild, spreading silhouette.
    for s in (-1,1):
        for y,length,angle in ((-216,4,-28),(-240,6,3),(-264,4,29)):
            p=front[(y,s*60)]
            stem={4:'3710',5:'3666',6:'3666'}[length]
            if length==5: length=6
            idx=0 if s==1 else length-1
            orient=FRONT @ spin(UP,s*angle)
            root=b.attach('3024',p.open[1 if s==1 else 0],('hole',0),'white')
            root=b.attach('3024',root.stud[0],('hole',0),'white')
            hair=b.attach(stem,root.stud[0],('hole',idx),'white',orient=orient)
            # Curves follow the same angle and flow away from the head.
            rot=orient @ spin(UP,-90 if s==1 else 90)
            for j in range(1,length-1,2):
                target=hair.stud[j if s==1 else length-1-j]
                if j==1 and y in (-240,-264):
                    sprout=b.attach('3024',target,('hole',0),'white')
                    sprout=b.attach('3024',sprout.stud[0],('hole',0),'white')
                    sprout=b.attach('3024',sprout.stud[0],('hole',0),'white')
                    secondary=FRONT @ spin(UP,s*(-12 if y==-240 else 10))
                    wisp=b.attach('3623',sprout.stud[0],('hole',0 if s==1 else 2),'white',orient=secondary)
                    wrot=secondary @ spin(UP,-90 if s==1 else 90)
                    b.attach('11477',wisp.stud[0 if s==1 else 2],('hole',1),'white',orient=wrot)
                    b.attach('54200',wisp.stud[2 if s==1 else 0],('hole',0),'white',orient=wrot)
                else:
                    b.attach('11477',target,('hole',1),'white',orient=rot)
            end=hair.stud[-1 if s==1 else 0]
            b.attach('54200',end,('hole',0),'white',orient=rot)
    assert len(parts(m)) <= 400
    return m

if __name__=='__main__':
    model=build()
    check(model)
    folder=Path(__file__).resolve().parent
    model.write(folder/'model.mpd')
    view(model,folder/'preview.png',az=15,el=12)

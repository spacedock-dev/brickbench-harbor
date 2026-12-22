"""The Door Vault — a brick-built monster warehouse and bedroom portal."""
from brickagent import Assembly, ID, UP, at, move, spin, connectors, compatible, measure, parts, check, view
import numpy as np

class Builder:
    """Place gridded parts by an exact available stud, recording authored joins."""
    def __init__(self, name):
        self.m = Assembly(name)
        self.studs = {}
    def put(self, stem, x=0, y=0, z=0, c='dark bluish gray', rot=0):
        orient = spin(UP, rot) if rot else ID
        desired = move(x*20, y, z*20) @ orient
        obj = None
        for h in connectors(stem, 'hole'):
            if h.type not in ('hole','tube'): continue
            p = desired.matrix @ np.array([*h.at,1.])
            k = tuple(round(float(v),6) for v in p[:3])
            t = self.studs.get(k)
            axis = desired.matrix[:3,:3] @ np.array(h.axis)
            if t is not None and np.linalg.norm(axis-np.array(t.axis)) < 1e-6 and compatible(t,h):
                obj = self.m.attach(stem,to=t,by=(h.type,h.index),orient=orient,color=c)
                break
        if obj is None:
            obj = self.m.add(stem,pose=desired,color=c)
        for typ in ('stud','open'):
            for s in getattr(obj,typ):
                self.studs[tuple(round(v,6) for v in s.at)] = s
        return obj
    def side(self, stem, target, c, by=('tube',0), orient=None, yaw=None):
        kw = {'orient':orient} if orient is not None else ({'yaw':yaw} if yaw is not None else {})
        return self.m.attach(stem,to=target,by=by,color=c,**kw)


def sulley():
    b=Builder('Sulley — turquoise fur and purple spots')
    C='dark turquoise'
    # Broad feet, two distinct legs, a wide pear-shaped torso.
    for x in (-2,2):
        foot=b.put('3020',x,-8,.5,C,90)
        for k in range(2): b.put('3003',x,-32-24*k,1.5,C)
        for xx in (x-.5,x+.5):
            b.put('11477',xx,-8,-.5,C)  # curved toe caps
    b.put('3031',0,-64,.5,C)
    # 6 x 4 body: studded edges carry round purple fur spots.
    for level in range(4):
        yy=-88-24*level
        b.put('3001',0,yy,.5,C)
        for xx in (-2.5,2.5):
            for zz in (-1,0,1,2):
                s=b.put('87087',xx,yy,zz,C,270 if xx<0 else 90)
                if (level+int(zz)+int(xx*2))%3==0:
                    b.side('98138',s.open[0],'purple')
                else:
                    b.side('3070b',s.open[0],C,by=('hole',0))
        for xx in (-1.5,-.5,.5,1.5):
            s=b.put('87087',xx,yy,-1,C)
            if (level+int(xx*2))%3==0:
                b.side('98138',s.open[0],'purple')
            else:
                b.side('3070b',s.open[0],C,by=('hole',0))
            b.put('3005',xx,yy,2,C)
    # Shoulders bridge body and long hanging arms.
    b.put('2445',0,-168,-.5,C)
    b.put('2445',0,-168,1.5,C)
    # Arms built upward from low hands, joined by shoulder plates.
    for x in (-5,5):
        for k in range(4):
            arm=b.put('3003',x,-88-24*k,.5,C)
        b.put('30165',x,-192,.5,C)
        for xx in (x-.5,x+.5):
            for k in range(4):
                h=b.put('87087',xx,-88-24*k,-1,C)
                if k==1:
                    b.side('98138',h.open[0],'medium lavender')
                elif k==0:
                    b.side('54200',h.open[0],'white',by=('hole',0))
                else:
                    b.side('3070b',h.open[0],C,by=('hole',0))
    # Neck and friendly square-round head.
    b.put('3020',0,-176,.5,C)
    for yy in (-200,-224):
        b.put('3001',0,yy,.5,C)
        for xx in (-1.5,-.5,.5,1.5):
            s=b.put('87087',xx,yy,-1,C)
            if yy==-224 and xx in (-1.5,1.5):
                b.side('4150p0a',s.open[0],'white',by=('hole',0 if xx<0 else 5),orient=spin((1,0,0),90))
            elif yy==-200:
                b.side('3069bp69',s.open[0], C,by=('hole',0),orient=spin((1,0,0),90)) if xx==-.5 else None
            if yy==-200 and xx in (-1.5,1.5):
                b.side('3070b',s.open[0],C,by=('hole',0))
            b.put('3005',xx,yy,2,C)
    b.put('3031',0,-232,.5,C)
    for xx in (-.5,.5):
        b.put('11477',xx,-232,-.5,C,180)
        b.put('11477',xx,-232,1.5,C)
    for xx in (-1.5,1.5):
        hornbase=b.put('85861',xx,-240,1,C)
        b.m.attach('53451',to=hornbase.open[0],by=('post',0),orient=spin((1,0,0),90) @ spin((0,0,1),-25 if xx<0 else 25),color='white')
    return b.m


def mike():
    b=Builder('Mike — round green body and one big eye')
    C='lime'
    for xx in (-1.5,1.5):
        b.put('3023',xx,-8,-.5,C,90)
        b.put('3005',xx,-32,0,C)
        b.put('3005',xx,-56,0,C)
    b.put('3031',0,-64,-.5,C)
    # Four rounded quarters make a curved, compact body.
    for yy in (-88,-112,-136):
        for xx,zz,rot in ((.5,0,0),(.5,1,90),(-.5,1,180),(-.5,0,270)):
            if yy==-112 and zz==0:
                arm=b.put('87087',1.5 if xx>0 else -1.5,yy,0,C,90 if xx>0 else 270)
                b.side('30367c',arm.open[0],C)
                b.put('3005',xx,yy,0,C)
                b.put('3005',xx,yy,-1,C)
            else:
                b.put('85080',xx,yy,zz,C,rot)
        for xx in (-.5,.5):
            face=b.put('87087',xx,yy,-2,C)
            if yy==-136 and xx==-.5: eye=face
            if yy==-88 and xx==.5: mouth=face
    pad=b.side('6141',eye.open[0],C)
    b.side('67095px0',pad.stud[0],'white',by=('hole',2))
    b.side('3069bp69',mouth.open[0],C,by=('hole',2),orient=spin((1,0,0),90))
    b.put('60474',0,-144,.5,C)
    for xx in (-.5,.5):
        b.put('11477',xx,-144,-.5,C,180)
        b.put('11477',xx,-144,1.5,C)
    for xx in (-1.5,1.5): b.put('4589',xx,-168,1,'tan')
    return b.m


def child():
    a=Assembly('Boo in pink with pigtails')
    legs=a.add('41879b',color='white',pose=move(0,-24,0))
    torso=a.attach('973',to=legs.fixed[0],by=('fixed',0),color='bright pink')
    for part,index,angle in (('3818',0,220),('3819',1,225)):
        arm=a.attach(part,to=torso.hinge[index],by=('hinge',0),yaw=angle,color='bright pink')
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat')
    head=a.attach('3626cp01',to=torso.pin[0],by=('socket',0),color='light nougat')
    a.attach('3625',to=head.open[0],by=('tube',0),color='dark brown')
    return a


def build():
    b=Builder('The Door Vault | Monsters at the bedroom threshold')
    # Forty by thirty-two stud plinth; staggered second layer locks all panels.
    for x in range(5):
        for z in range(4): b.put('41539',3.5+8*x,0,3.5+8*z,'black')
    for x in range(9):
        for z in range(7): b.put('3031',3.5+4*x,-8,3.5+4*z,'dark bluish gray')
    for x in range(10):
        for z in (.5,30.5): b.put('3020',1.5+4*x,-8,z,'dark bluish gray')
    for z in range(7):
        for x in (.5,38.5): b.put('3020',x,-8,3.5+4*z,'dark bluish gray',90)
    # Smooth floor around a deliberately studded character and bedroom stage.
    for x in range(0,40,2):
        for z in range(0,32,2):
            stage=(6<=x<=24 and 6<=z<=16) or (26<=x<=34 and 6<=z<=20)
            pillars=(x in (2,36) and z in (4,26)) or (x==4 and z==10)
            c='light bluish gray' if (x+z)//2%5 else 'dark bluish gray'
            if z in (0,30) or x in (0,38): c='black'
            if z==4 and 6<=x<=34: c='yellow' if x%4==0 else 'black'
            if 26<=x<=34 and 8<=z<=20: c='tan'
            b.put('3022' if stage or pillars else '3068b',x+.5,-16,z+.5,c)
    # Four industrial piers, with alternating hazard collars and inset lights.
    for x in (2.5,36.5):
        for z in (4.5,26.5):
            for k in range(14):
                c='yellow' if k in (0,2) else ('black' if k in (1,3) else 'dark bluish gray')
                b.put('3003',x,-40-24*k,z,c)
            b.put('3022',x,-360,z,'light bluish gray')
    # A continuous two-stud-wide, two-layer conveyor loop with staggered seams.
    # Track occupies x=2..37, z=4..27.
    for z in (4.5,26.5):
        for x in range(2,38,4): b.put('3020',x+1.5,-368,z,'dark bluish gray')
    for x in (2.5,36.5):
        for z in range(6,26,4): b.put('3020',x,-368,z+1.5,'dark bluish gray',90)
    for z in (4.5,26.5):
        for x in range(4,36,4): b.put('3020',x+1.5,-376,z,'light bluish gray')
    for x in (2.5,36.5):
        for z in range(4,28,4): b.put('3020',x,-376,z+1.5,'light bluish gray',90)
    # Silver rail caps and amber status beacons define the loop.
    for z in (4.5,26.5):
        for x in range(2,38,2): b.put('3022' if x in (2,36) else '3068b',x+.5,-384,z,'light bluish gray')
    for x in (2.5,36.5):
        for z in range(6,26,2): b.put('3068b',x,-384,z+.5,'light bluish gray')
    for x in (3,36):
        for z in (5,26):
            b.put('6141',x,-392,z,'black')
            b.put('3062b',x,-416,z,'trans orange')
            b.put('98138',x,-424,z,'black')
    # Operator station beside the first track support.
    b.put('3003',4.5,-40,10.5,'dark bluish gray')
    b.put('3039p34',4.5,-64,11,'light bluish gray')
    b.put('6141',4,-72,11,'trans red')
    b.put('6141',5,-72,11,'trans bright green')
    # Six colorful bedroom doors are genuinely suspended, joined at their tops.
    for j,(x,c) in enumerate(((7.5,'bright pink'),(13.5,'blue'),(19.5,'yellow'),(25.5,'red'),(31.5,'medium lavender'))):
        frame=b.put('60596',x,-336,26,'light bluish gray')
        door=b.m.attach('60616',to=frame.hinge[0],by=('hinge',0),yaw=0,color=c)
        b.m.attach('6141',to=door.open[0],by=('tube',0),color='pearl gold')
        # A hanger bar from the door to the underside of the rail.
        for xx in (x-1.5,x+1.5): b.put('3005',xx,-360,26,'dark bluish gray')
    # One turned door on each side conveys the circulating queue.
    for x,z,c in ((2,15.5,'orange'),(37,15.5,'green')):
        frame=b.put('60596',x,-336,z,'light bluish gray',90)
        door=b.m.attach('60623',to=frame.hinge[0],by=('hinge',0),yaw=0,color=c)
        for zz in (z-1.5,z+1.5): b.put('3005',x,-360,zz,'dark bluish gray')
    # Bedroom cutaway in warm pastels; open front and low side reveal the bed.
    for k in range(5):
        if k==3:
            for x in range(26,34):
                h=b.put('87087' if x==30 else '3005',x,-40-24*k,20,'lavender')
                b.put('3005',x,-40-24*k,21,'lavender')
                if x==30: b.side('4150p03',h.open[0],'white',by=('hole',0),orient=spin((1,0,0),90))
        else:
            for x in (27.5,31.5): b.put('3001',x,-40-24*k,20.5,'lavender')
        if k<2:
            for z in (12.5,16.5): b.put('3001',34.5,-40-24*k,z,'lavender',90)
    for x in (27.5,31.5): b.put('2431',x,-144,20,'white')
    for z in (12.5,16.5): b.put('2431',35,-72,z,'white',90)
    # Small bed: dark-pink quilt, rounded pillow and white end posts.
    for x in (29,32):
        for z in (15,18): b.put('3005',x,-40,z,'white')
    b.put('3031',30.5,-48,16.5,'white')
    b.put('3020',30.5,-56,15.5,'dark pink')
    b.put('3020',30.5,-56,17.5,'dark pink')
    for x in (29.5,31.5): b.put('3068b',x,-64,15.5,'bright pink')
    for x in (29,30,31,32): b.put('11477',x,-56,17.5,'white')
    # Bedside cabinet and toy blocks.
    b.put('3003',27.5,-40,17.5,'medium nougat')
    b.put('3022',27.5,-48,17.5,'white')
    lamp=b.put('6141',27,-56,17,'bright pink')
    b.put('4589',27,-80,17,'yellow')
    for x,z,c in ((27,13,'yellow'),(28,13,'blue'),(27,14,'red')): b.put('3005',x,-40,z,c)
    # Door jamb at the threshold, with a welcoming open white leaf.
    frame=b.put('60596',29.5,-160,8,'white')
    # Ordinary six-brick frame, bottom seated on the stage; top y=-160.
    leaf=b.m.attach('60616',to=frame.hinge[0],by=('hinge',0),yaw=50,color='white')
    deco=b.m.attach('3795',to=leaf.open[0],by=('hole',7),orient=leaf.pose @ spin((1,0,0),90) @ spin(UP,-90),color='white')
    for idx,col in ((0,'bright pink'),(5,'medium lavender'),(8,'bright pink')):
        b.m.attach('24866',to=deco.stud[idx],by=('tube',0),color=col)
    # Flowers on the jambs echo those attached to the open door leaf.
    for xx in (27,32):
        for k in range(6):
            h=b.put('87087',xx,-40-24*k,8,'white')
            if k in (1,3,5):
                flower=b.side('24866',h.open[0],('bright pink','medium lavender','yellow')[(k-1)//2])

    b.put('3008',29.5,-184,8,'white')
    b.put('2431',29.5,-192,8,'bright pink')
    # Characters stand together in front of the circulating doors.
    b.m.add(sulley(),pose=move(12.5*20,-16,10*20))
    b.m.add(mike(),pose=move(22.5*20,-16,10*20))
    b.m.add(child(),pose=move(29.5*20,-16,7*20))
    return b.m

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=20,el=25,width=1800,height=1200)

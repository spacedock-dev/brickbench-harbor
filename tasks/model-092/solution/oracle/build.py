"""Obelix and Dogmatix: a brick-built display sculpture."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)

def build():
    model = Assembly('The menhir delivery')
    def section(label, lower=0):
        a = Assembly(label)
        model.add(a, pose=move(0, lower, 0))
        return a
    def put(a, stem, x, h, z, col, rot=ID):
        return a.add(stem, pose=move(x, -h, z) @ rot, color=col)
    def row(a, width, x, h, z, col):
        ids={1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'}
        return put(a,ids[width],x,h,z,col)
    base=section('Woodland display base')
    for x in (-80,80):
        for z in (-40,80):put(base,'3036',x,0,z,'olive green')
    for z in (-40,80):put(base,'3032',200,0,z,'olive green',TURN)
    for x in (-120,0,160):
        for z in (-60,20,100):put(base,'3031' if x==-120 else '3035',x,-8,z,'dark brown')

    feet=section('Enormous leather shoes')
    for x in (-60,60):
        for h in (24,48):
            for z in (-60,-20,20):put(feet,'3001',x,h,z,'dark brown')
        for xx in (x-20,x+20):put(feet,'15068',xx,48,-60,'reddish brown')
        for z in (-20,20):put(feet,'3001',x,72,z,'dark brown')

    pants=section('Blue and white vertical striped trousers')
    for h in (96,120,144):
        for x in (-90,-70,-50,-30,30,50,70,90):
            col='blue' if int((x+90)/20)%2==0 else 'white'
            put(pants,'3010',x,h,0,col,TURN)
    for h in (168,192):
        for j,x in enumerate(range(-90,100,20)):
            if h==192 and x in (-10,10):
                for z in (-10,10,30):put(pants,'3005',x,h,z,'blue' if j%2==0 else 'white')
            else:put(pants,'3010',x,h,0,'blue' if j%2==0 else 'white',TURN)

    belt=section('Green belt and golden buckle', lower=24)
    for x in (-80,0,80):
        put(belt,'3020',x,224,-20,'green')
        put(belt,'3031',x,224,40,'green')
    holder=put(belt,'11211',0,216,-30,'green')
    belt.attach('3069b',to=holder.open[0],by=('hole',0),orient=FRONT,color='yellow')

    body=section('Broad bare chest and rounded belly', lower=24)
    skin='light nougat'
    for h in (248,272,296,320):
        for z in (-30,-10,10,30,50):
            if h==248 and z==-30:
                for x in (-80,-40,0,40,80):
                    holder=put(body,'11211',x,h,z,skin)
                    body.attach('93606',to=holder.open[0],by=('hole',4),orient=FRONT,color=skin)
            else:
                row(body,6,-40,h,z,skin);row(body,4,60,h,z,skin)
        if h==248:
            row(body,6,-40,h,70,skin);row(body,4,60,h,70,skin)
    # Shoulder bridge and neck.
    for z in (-20,20):
        put(body,'3795',0,328,z,skin)
        for x in (-80,80):put(body,'3022',x,328,z,skin)
    for x in (-40,40):put(body,'3039',x,352,-10,skin)
    for x in (-40,40):put(body,'3003',x,352,20,skin)
    put(body,'3003',0,352,0,skin)

    arms=section('Arms and hands', lower=24)
    for x in (-120,120):
        put(arms,'3941',x,248,0,skin)
        put(arms,'4032a',x,256,0,'black')
        for h in (280,304):put(arms,'3941',x,h,0,skin)
        put(arms,'30602',x,304,0,skin)

    head=section('Face red hair and twin braids', lower=24)
    # Six studs across, four deep, with face attachment rows.
    faces={}
    for h in (376,400,424,448):
        for z in (-30,-10,10,30):
            if z==-30:
                for x in (-40,0,40):
                    faces[(h,x)]=put(head,'11211',x,h,z,skin)
            else:row(head,6,0,h,z,skin)
    # Friendly printed eyes, clearly visible under the red eyebrows.
    for x,idx in [(-40,1),(40,0)]:
        head.attach('98138p07',to=faces[(424,x)].open[idx],by=('tube',0),orient=FRONT,color='white')
    # Large projecting nose.
    nose_mount=head.attach('3023',to=faces[(400,0)].open[0],by=('hole',0),orient=FRONT,color=skin)
    head.attach('15068',to=nose_mount.stud[0],by=('hole',2),orient=FRONT,color=skin)
    for side in (-1,1):
        holder=faces[(400,side*40)]
        pad=head.attach('3023',to=holder.open[0],by=('hole',0),orient=FRONT,color='red')
        rot=FRONT @ spin(UP,90*side)
        head.attach('11477',to=pad.stud[0 if side<0 else 1],by=('hole',1),orient=rot,color='red')
    # Small black smile below the mustache.
    head.attach('3069b',to=faces[(376,0)].open[0],by=('hole',0),orient=FRONT,color='black')
    # Smooth cheek and forehead panels surround the eyes and smile.
    for x in (-40,40):
        head.attach('3069b',to=faces[(376,x)].open[0],by=('hole',0),orient=FRONT,color=skin)
        head.attach('3070b',to=faces[(424,x)].open[0 if x<0 else 1],by=('hole',0),orient=FRONT,color=skin)
    for h in (424,448):head.attach('3069b',to=faces[(h,0)].open[0],by=('hole',0),orient=FRONT,color=skin)
    # Curved red hair beneath the helmet.
    for z in (-20,20):put(head,'3795',0,456,z,'red')
    for x in (-40,0,40):
        put(head,'3039',x,480,-10,'red')
        put(head,'3039',x,480,10,'red',spin(UP,180))
    for x in (-70,70):
        put(head,'6141',x,336,-30,'yellow')
        for h in (360,384,408):put(head,'3062b',x,h,-30,'red')
        put(head,'4589',x,432,-30,'red')
    # Eyebrows sit on the upper front stud row.
    for x in (-40,40):
        head.attach('3069b',to=faces[(448,x)].open[0],by=('hole',0),orient=FRONT,color='red')

    helmet=section('Small silver horned helmet', lower=24)
    for z in (-20,20):put(helmet,'3795',0,488,z,'dark bluish gray')
    for x in (-20,20):
        put(helmet,'3039',x,512,-10,'light bluish gray')
        put(helmet,'3039',x,512,10,'light bluish gray',spin(UP,180))
    # Horn sockets sit on the outer edge of the small helmet.
    for side in (-1,1):
        sock=put(helmet,'87087',side*50,512,10,'light bluish gray',spin(UP,90*side))
        helmet.attach('40379',to=sock.open[0],by=('post',0),orient=spin(UP,-90*side),color='white')

    stone=section('Tall faceted gray menhir carried on the back', lower=24)
    put(stone,'3032',0,256,100,'light bluish gray')
    for h in (280,304,328,352,376,400,424,448,472,496,520,544,568):
        w=6 if h<=328 or h>=520 else 8
        if h in (352,520):w=4
        if h==568:w=2
        stem={2:'3003',4:'3001',6:'2456',8:'3007'}[w]
        for z in (80,120):put(stone,stem,0,h,z,'light bluish gray')
        if h in (352,520,568):
            for side in (-1,1):
                for z in (70,90,110,130):
                    xx=50 if h!=568 else 30
                    put(stone,'3665' if h==352 else '3040b',side*xx,h,z,'light bluish gray',spin(UP,90*side))
    for x in (-20,20):
        put(stone,'3039',x,592,90,'light bluish gray')
        put(stone,'3039',x,592,110,'light bluish gray',spin(UP,180))

    dog=Assembly('Little white dog looking up')
    model.add(dog,pose=move(180,0,-40) @ spin(UP,-90))
    for x in (-10,10):
        for z in (-30,30):put(dog,'3005',x,24,z,'white')
    put(dog,'3020',0,32,0,'white',TURN)
    for z in (-30,-10,10,30):put(dog,'3004',0,56,z,'white')
    # A working finger hinge lifts the terrier's head toward his companion.
    put(dog,'3023',-10,64,20,'white',spin(UP,-90))
    neck=put(dog,'4275b',-10,72,20,'white',spin(UP,-90))
    terrier_head=Assembly('Upturned terrier head')
    head_hinge=put(terrier_head,'4276b',0,0,0,'white',TURN)
    put(terrier_head,'3022',10,8,0,'white')
    front=put(terrier_head,'11211',10,32,-10,'white')
    snout=terrier_head.attach('3023',to=front.open[0],by=('hole',0),orient=FRONT,color='white')
    nose_center=terrier_head.attach('3794b',to=snout.stud[0],by=('hole',0),orient=FRONT,color='white')
    terrier_head.attach('6141',to=nose_center.open[0],by=('tube',0),orient=FRONT,color='black')
    for side in (-1,1):
        eye=put(terrier_head,'87087',10+side*10,32,10,'white',spin(UP,90*side))
        terrier_head.attach('98138p07',to=eye.open[0],by=('tube',0),orient=spin((0,0,1),90*side),color='white')
        put(terrier_head,'54200',10+side*10,32,10,'black',spin(UP,180))
    terrier_head.attach('30602',to=front.stud[0],by=('hole',1),orient=ID,color='white')
    dog.attach(terrier_head,to=neck.hinge[0],by=head_hinge.hinge[0],orient=spin((1,0,0),-25),flip=True)
    put(dog,'3070b',10,64,10,'white')
    put(dog,'3062b',10,80,30,'white')
    put(dog,'4589',10,104,30,'white')
    ground=section('A few woodland leaves')
    for x,z in [(-130,70),(210,110)]:
        put(ground,'6255',x,16,z,'dark green')
    put(ground,'24866',-130,8,-70,'white')
    put(ground,'6141',-130,16,-70,'yellow')
    return model

if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(str(output / 'model.mpd'))
    view(model,str(output / 'preview.png'),az=25,el=18)
    view(model,str(output / 'back.png'),az=210,el=22)

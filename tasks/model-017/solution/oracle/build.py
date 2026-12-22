"""LILY-09: a crouching frog mech with Captain Reed in its mouth cockpit."""

from pathlib import Path

from brickagent import Assembly, Pose, ID, UP, move, spin, check, view
GREEN='green'
LIME='lime'
DARK='dark bluish gray'
BLACK='black'


def build():
    m=Assembly('LILY-09 Frog reconnaissance walker')
    def put(stem,x,y,z,c=GREEN,turn=0):
        return m.add(stem,pose=move(x,y,z) @ spin(UP,turn),color=c)
    def dec(stem,connector,by,c,orient=ID):
        return m.attach(stem,to=connector,by=by,orient=orient,color=c)

    # Each broad foot has a triangular web and three soft toe pads.
    for side in (-1,1):
        x=side*160
        put('3032',x,0,-60,'dark green',90)
        put('43722',x-60,0,-90,'dark green')
        put('43723',x+60,0,-90,'dark green')
        put('3031',x,-8,-40,GREEN)
        for dx in (-40,0,40):
            toe=put('3022',x+dx,-8,-120 if dx==0 else -100,LIME)
            dec('15068',toe.stud[0],('hole',2),LIME)
        put('3003',x,-32,-20,DARK)
        put('3795',x,-40,20,DARK,90)
        put('3020',x,-48,60,DARK)
        # Replace the outside edge of the knee block with a side-stud mounting.
        put('3002',x-side*10,-72,60,GREEN)
        mount=put('11211',x+side*30,-72,60,DARK,side*90)
        put('3795',x-side*40,-80,60,'dark green')
        for dx in (-20,20):
            put('93606',x+dx,-104,60,GREEN,180)
        # A curved calf shield makes the low forward fold visible.
        for dx in (-10,10):
            put('50950',x+dx,-64,-10,GREEN,180)
        orientation=spin((0,0,1),side*90)
        ring=dec('3960',mount.open[0],('tube',0),'dark green',orientation)
        hub=dec('4740',ring.stud[0],('tube',0),'metallic silver',orientation)
        dec('98138',hub.open[0],('tube',0),'orange',orientation)

    # A continuous chassis plate bridges both inward hip saddles.
    put('3028',0,-88,0,'dark green')
    for x in (-40,40):
        put('3020',x,-96,-20,BLACK)
    for x in (-60,-20,20,60):
        put('15068',x,-88,-60,LIME,180)
    # The open mouth has solid cheeks and a dark, recessed back wall.
    shoulders=[]
    for side in (-1,1):
        x=side*100
        put('3003',x,-112,0,GREEN)
        put('3023',x,-112,30,GREEN)
        cheek=put('11211',x,-112,-30,GREEN)
        front=cheek.open[0]
        for _ in range(3):
            skin=dec('3023',front,('hole',0),GREEN,spin((1,0,0),90))
            front=skin.stud[0]
        dec('15068',front,('hole',2),GREEN,spin((1,0,0),90))
        put('3020',x,-120,0,GREEN,90)
        put('3003',x,-152,0,GREEN)
        put('3023',x,-152,30,GREEN)
        cheek=put('11211',x,-152,-30,GREEN)
        front=cheek.open[0]
        for _ in range(3):
            skin=dec('3023',front,('hole',0),GREEN,spin((1,0,0),90))
            front=skin.stud[0]
        dec('15068',front,('hole',2),GREEN,spin((1,0,0),90))
        put('3020',x,-160,0,GREEN,90)
        shoulder=put('22890',side*100,-128,-30,DARK,0 if side==1 else 180)
        shoulders.append((side,shoulder))
    for x in (-40,40):
        for y in (-112,-136):
            put('3001',x,y,40,'dark green')
        put('3010',x,-160,30,'dark green')
        radiator=put('30414',x,-160,50,'dark green',180)
        back=spin((1,0,0),-90)
        spacer=dec('6141',radiator.open[2 if x<0 else 1],('tube',0),DARK,back)
        rim=dec('3960',spacer.stud[0],('tube',0),DARK,back)
        hub=dec('4740',rim.stud[0],('tube',0),BLACK,back)
        dec('98138',hub.open[0],('tube',0),'metallic silver',back)
    put('3028',0,-168,0,GREEN)
    # Soft brow and a smoothly curved dorsal shell.
    for x in (-80,80):
        put('3003',x,-192,-40,GREEN)
        put('3001',x,-192,40,GREEN)
    for x in (-20,20):
        put('93606',x,-192,20,GREEN)
    # Eye pedestals sit on top of the shell rather than through it.
    for side in (-1,1):
        x=side*80
        put('3031',x,-200,-20,GREEN)
        eye=put('6222',x,-224,0,GREEN)
        holder=put('87087',x-10,-224,-50,GREEN)
        face=dec('3960',holder.open[0],('tube',0),'white',spin((1,0,0),90))
        iris=dec('4740',face.stud[0],('tube',0),'bright light orange',spin((1,0,0),90))
        dec('98138',iris.open[0],('tube',0),BLACK,spin((1,0,0),90))
        top=dec('18674',eye.open[3],('hole',0),GREEN)
        dec('3960',top.open[0],('tube',0),GREEN)
    put('3020',0,-176,-40,GREEN)
    # Two dark nostrils in the green brow.
    for x in (-30,30):
        holder=put('87087',x,-200,-30,GREEN)
        dec('98138',holder.open[0],('tube',0),BLACK,spin((1,0,0),90))

    # Asymmetric articulated forearms with green armor and three webbed digits.
    for side,shoulder in shoulders:
        orientation=spin(UP,145 if side==1 else 20) @ spin((0,0,1),-15 if side==1 else 25)
        arm=m.attach('14418',to=shoulder.ball[0],by=('ball',0),orient=orientation,color=DARK)
        wrist=dec('22890',arm.open[0],('hole',1),DARK,orientation @ spin(UP,180))
        armor=dec('3023',wrist.open[0],('hole',0),GREEN,Pose(wrist.pose.rot))
        dec('3069b',armor.stud[0],('hole',0),GREEN,Pose(armor.pose.rot))
        hand=m.attach('14418',to=wrist.ball[0],by=('ball',0),
                      orient=orientation @ spin(UP,20 if side==1 else -15),color=DARK)
        palm=dec('3022',hand.open[0],('hole',0),GREEN,Pose(hand.pose.rot))
        for i in (0,1,3):
            dec('6141',palm.stud[i],('tube',0),LIME,Pose(palm.pose.rot))

    # A small seated frog, scaled to be clearly visible inside the mouth.
    pilot=Assembly('Captain Reed - seated frog pilot')
    def pp(stem,x,y,z,c=LIME,turn=0):
        return pilot.add(stem,pose=move(x,y,z) @ spin(UP,turn),color=c)
    pp('3941',0,-24,0)
    pp('3021',0,-32,10,LIME,90)
    pp('3023',0,-40,30)
    for x in (-10,10):
        holder=pp('87087',x,-64,30)
        e=pilot.attach('6141',to=holder.open[0],by=('tube',0),orient=spin((1,0,0),90),color='white')
        pilot.attach('98138p07',to=e.stud[0],by=('tube',0),orient=spin((1,0,0),90),color='white')
    pp('15068',0,-32,0,LIME,180)
    # Feet rest on the deck, beside the round seated body.
    for x in (-30,30):
        pp('3023',x,-8,0,LIME,90)
    m.add(pilot,pose=move(0,-96,-20))
    # Two consoles and joystick controls frame the pilot.
    for side in (-1,1):
        console=put('3039pcc',side*60,-120,-10,DARK)
        lever=dec('4592',console.stud[1 if side==1 else 0],('tube',0),BLACK)
        m.attach('4593',to=lever.hinge[0],by=('hinge',0),yaw=-55,color='red')
    return m


if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(str(output / 'model.mpd'))
    view(model, str(output / 'preview.png'), az=25, el=18)

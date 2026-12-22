"""Shovel Champion: a compact blue knight and a ruby-bearing spoil heap."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

BLUE = 'blue'
DARK = 'dark blue'
FRONT = spin((1, 0, 0), 90)
BACK = spin((1, 0, 0), -90) @ spin(UP, 180)

def build():
    m = Assembly('Shovel Champion')
    def put(stem, x, y, z, color=BLUE, rot=ID):
        return m.add(stem, pose=move(x,y,z) @ rot, color=color)
    def join(stem, to, by, color=BLUE, orient=ID, **kw):
        return m.attach(stem, to=to, by=by, color=color, orient=orient, **kw)

    # A single structural plate carries a shallow, studded earth inset.
    put('91405',0,-8,0,'black')
    for x in (-80,80):
        for z in (-60,60):
            put('3036',x,-16,z,'dark tan')
    # Black tiled edging and ochre soil, framing the little excavation.
    for x in range(-140,141,40):
        put('3069b',x,-24,-110,'black')
        put('3069b',x,-24,110,'black')
    for z in range(-80,81,40):
        put('3069b',-150,-24,z,'black',spin(UP,90))
        put('3069b',150,-24,z,'black',spin(UP,90))

    # Smooth exposed outer rim, two studs wide at front and rear.
    for z in (-150,-130,130,150):
        for x in (-120,-40,40,120):
            put('2431',x,-16,z,'black')

    # Raised earth under the forward boot, ringed by sloping soil.
    put('3003',40,-40,-20,'reddish brown')
    put('3003',80,-40,-20,'reddish brown')
    put('3039',40,-40,-50,'dark brown')
    put('3039',80,-40,-50,'reddish brown')
    put('3039',110,-40,-20,'dark brown',spin(UP,90))
    put('3039',80,-40,10,'dark brown',spin(UP,180))
    put('3022',40,-48,-20,'dark brown')
    put('3022',80,-48,-20,'reddish brown')
    gemseat=put('85861',70,-48,-50,'dark brown')
    join('30153',gemseat.open[0],('post',0),'trans red')
    for x,z,c in [(90,-50,'reddish brown'),(110,-70,'dark brown'),(90,50,'reddish brown'),(10,-90,'dark brown'),(130,10,'reddish brown')]:
        put('6141',x,-48 if (x,z)==(90,-50) else -24,z,c)

    # Rounded toes, short greaves, and a one-brick-high step.
    for x,z,floor in [(-40,-10,-16),(40,-30,-48)]:
        put('3021',x,floor-8,z,DARK,spin(UP,90))
        boot=put('3002',x,floor-32,z,BLUE,spin(UP,90))
        # Attach the front of the curve to the front row of the boot.
        join('15068',boot.stud.near((x-10,floor-32,z-20)),('hole',2),BLUE)
        put('3023',x,floor-40,z+20,BLUE)
    put('3004',-40,-80,10,DARK)
    put('3023',-40,-88,10,BLUE)
    put('3023',-40,-96,10,BLUE)
    put('3023',40,-96,-10,BLUE)
    put('3022',-40,-104,0,DARK)
    put('3022',40,-104,-20,DARK)
    put('3032',0,-112,0,DARK)

    # Pelvis and breastplate core.
    put('3001',0,-136,0,DARK)
    put('3004',-20,-136,30,DARK)
    put('3004',20,-136,30,DARK)
    belly=put('30414',0,-136,-30,BLUE)
    for x in (-30,10):
        join('85984',belly.open[(x+30)//20],('hole',0),BLUE,FRONT)
    # Broad upper chest. Side-facing studs carry the shoulders.
    for y in (-160,):
        for x in (-40,0,40):
            band=put('11211',x,y,-30,BLUE)
            join('3069b',band.open[0],('hole',0),BLUE,FRONT)
        put('2456',0,y,0,BLUE)
        for x in (-40,0,40):
            rear=put('11211',x,y,30,BLUE,spin(UP,180))
            join('3069b',rear.open[0],('hole',0),BLUE,BACK)
    # Front curved chest panels sit entirely ahead of the brick core.
    for x in (-40,0,40):
        holder=put('11211',x,-184,-30,BLUE)
        join('15068',holder.open[0],('hole',2),BLUE,FRONT)
    # This top course is the collar and the shoulder attachment level.
    put('3001',0,-184,0,BLUE)
    shoulders=[]
    for sign in (-1,1):
        shoulders.append(put('87087',sign*50,-184,10,BLUE,spin(UP,sign*90)))
    for x in (-40,0,40):
        rear=put('11211',x,-184,30,BLUE,spin(UP,180))
        join('15068',rear.open[0],('hole',2),BLUE,BACK)
    put('3032',0,-192,0,DARK)

    # Chunky arms: Technic side holes fit the shoulder studs, while regular
    # stud courses tie the elbow and hand together.
    for sign, shoulder in zip((-1,1),shoulders):
        join('6541',shoulder.open[0],('hole',0),BLUE,spin(UP,-sign*90))
        # Body frame coordinates are deliberately integral LEGO dimensions.
        x=sign*80
        put('3005',sign*90,-184,10,BLUE)
        armor=put('11211',x,-184,-10,BLUE)
        join('15068',armor.open[0],('hole',2),BLUE,FRONT)
        put('3003',x,-160,0,BLUE)
        
        if sign==1: put('3022',x,-136,0,DARK)
        if sign==1:
            put('3941',x,-128,0,BLUE)
            cap=put('3022',x,-192,0,BLUE)
            join('15068',cap.stud[0],('hole',2),BLUE)
        else:
            # Bent forearm: the gauntlet reaches outward to the shovel hilt.
            put('3020',-100,-136,0,BLUE)
            hand=put('87087',-130,-160,-10,BLUE)
            fingers=put('87087',-110,-160,-10,BLUE)
            join('3070b',fingers.open[0],('hole',0),BLUE,FRONT)
            put('3004',-120,-160,10,BLUE)
            put('3068b',-120,-168,0,BLUE)
            cap=put('3022',-80,-192,0,BLUE)
            join('15068',cap.stud[0],('hole',2),BLUE)
            grip=join('15712',hand.open[0],('hole',0),BLUE,FRONT)
            shaft=join('87618',grip.clip[0],('bar',0),'reddish brown',spin(UP,90))
            # The silver socket fits the upper portion of the wooden shaft.
            socket=join('23443',shaft.bar[0],('clip',0),'dark bluish gray',spin((1,0,0),180) @ spin(UP,90),slide=46.5)
            neck=join('5264',socket.bar[0],('clip',1),'light bluish gray',FRONT)
            bladeorient=FRONT @ spin(UP,180)
            boss=join('85861',neck.open[0],('tube',0),'light bluish gray',bladeorient)
            spacer=join('85861',boss.open[0],('tube',0),'light bluish gray',bladeorient)
            root=join('3023',spacer.open[0],('post',0),'light bluish gray',bladeorient)
            blade=join('45677',root.stud[0],('hole',0),'light bluish gray',bladeorient)
            join('3069b',blade.stud[0],('hole',0),'flat silver',bladeorient)

    # Oversized helmet, dark face slit, blue cheek guards, and a rounded crown.
    put('3032',0,-200,0,BLUE)
    for y in (-224,-248):
        visor=put('30414',0,y,-30,'black' if y==-248 else BLUE)
        for x in (-50,50):
            cheek=put('87087',x,y,-30,BLUE)
            if y==-224:
                join('11477',cheek.open[0],('hole',1),BLUE,FRONT)
        put('3001',0,y,0,BLUE)
        for x in (-40,0,40):
            put('3004',x,y,30,BLUE)
        if y==-224:
            join('2431',visor.open[0],('hole',0),BLUE,FRONT)
        else:
            join('2431',visor.open[0],('hole',0),'black',FRONT)
        for sign in (-1,1):
            side=put('87087',sign*50,y,10,BLUE,spin(UP,sign*90))
            if y==-248:
                join('40379',side.open[0],('post',0),'white',spin(UP,-sign*90))
    # Brow course and cap make a closed helmet shell.
    for x in (-40,0,40):
        brow=put('11211',x,-272,-30,BLUE)
        join('15068',brow.open[0],('hole',2),BLUE,FRONT)
        put('3004',x,-272,-10,BLUE)
    put('2456',0,-272,20,BLUE)
    for x in (-40,0,40):
        cap=put('3022',x,-280,-20,BLUE)
        join('15068',cap.stud[0],('hole',2),BLUE)
        back=put('3022',x,-280,20,BLUE)
        join('15068',back.stud[3],('hole',2),BLUE,spin(UP,180))

    # A few flat earth fragments keep the terrain quiet and make the mound legible.
    for x,z,c in [(-100,-70,'tan'),(-80,70,'tan'),(100,70,'reddish brown'),(-100,50,'reddish brown'),(40,90,'tan')]:
        put('3069b',x,-24,z,c)
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    folder = Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model, folder / 'preview.png', az=25, el=18)
    view(model, folder / 'back.png', az=205, el=22)

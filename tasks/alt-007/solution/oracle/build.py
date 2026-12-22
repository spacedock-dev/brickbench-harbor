from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, Pose

SILVER = 'light bluish gray'
STONE = 'dark bluish gray'

def build():
    scene = Assembly('The Sword in the Stone')
    ground = scene.add('91405', color='bright green')

    def put(a, p, c, x, y, z, r=ID):
        return a.add(p, color=c, pose=move(x,y,z) @ r)
    def seat(a,p,c,support,point,by=0,r=ID):
        return a.attach(p,to=support.stud.near(point),by=('hole',by),orient=r,color=c)

    # Silver-and-blue knight: broad boots, separated greaves, a belted tunic.
    knight = Assembly('Sir Galahad')
    for x in (-130,-90):
        boot = put(knight,'3002','black',x+10,-24,-30,spin(UP,90))
        shin = seat(knight,'3245c',SILVER,boot,((x if x == -130 else x+20),-24,-30),r=spin(UP,90))
        seat(knight,'3245c',SILVER,shin,(x+10,-72,-20),r=spin(UP,90))
    for y,c in ((-144,'blue'),(-168,'blue'),(-192,SILVER),(-216,'blue')):
        put(knight,'3001',c,-100,y,-20)
    # Blue surcoat with a white heraldic stripe.
    chest = put(knight,'44728','white',-100,-224,-30)
    face = knight.attach('3003',to=chest.open[0],by=('hole',0),orient=spin((1,0,0),90),color='blue')
    knight.attach('3069b',to=face.stud[1],by=('hole',0),orient=spin((1,0,0),90),color='white')
    # Helmet: dark eye slit between metal courses, topped with a white crest.
    put(knight,'3005',SILVER,-90,-240,-10)
    for z in (-30,-10):
        put(knight,('2877' if z == -30 else '3004'),('white' if z == -30 else SILVER),-100,-264,z)
        put(knight,'3023b','dark azure',-100,-272,z)
        put(knight,'3004',SILVER,-100,-296,z)
    put(knight,'30367c','white',-100,-320,-20)
    crest = put(knight,'6141','red',-100,-328,-20)
    knight.attach('33291',to=crest.stud[0],by=('tube',0),orient=ID,color='bright light orange')
    # Shoulder armor and a horizontal reaching forearm.
    shoulder = put(knight,'47905','black',-70,-240,-30,spin(UP,90))
    arm = knight.attach('3245c',to=shoulder.open[0],by=('hole',0),orient=spin((0,0,1),90),color=SILVER)
    hand = knight.attach('61252',to=arm.stud[0],by=('hole',0),orient=spin((0,0,1),90),color=SILVER)
    left = put(knight,'47905','black',-130,-240,-30)
    knight.attach('2431',to=left.open[0],by=('hole',3),orient=spin((1,0,0),90) @ spin(UP,90),color=SILVER)
    # Sword assembled upright; the clip actually holds its cylindrical grip.
    sword = Assembly('Excalibur')
    blade = sword.add('3245c',color=SILVER)
    upper = sword.attach('3245c',to=blade.stud[0],by=('hole',0),orient=ID,color=SILVER)
    guard = sword.attach('3010',to=upper.stud[0],by=('hole',1),orient=ID,color=SILVER)
    grip = sword.attach('3957b',to=guard.stud[1],by=('tube',0),orient=ID,color=SILVER)
    # Leather sleeve around the lower section of the grip.
    leather = sword.attach('3062b',to=grip.bar[0],by=('clip',0),orient=ID,slide=7.5,color='reddish brown')
    sword.attach('3062b',to=leather.open[0],by=('tube',0),orient=ID,color='reddish brown')
    # The rod continues through the hollow round brick.
    knight.attach(sword,to=hand.clip[0],by=grip.bar[0],orient=ID,slide=23.5)
    scene.add(knight)

    # A large, weathered boulder, with faceted lower corners and a rounded crown.
    rock = Assembly('Ancient stone')
    for z in (-20,20):
        put(rock,'3001',STONE,0,-24,z)
    for x,r in ((-10,-90),(10,0)):
        put(rock,'85080',SILVER,x,-24,-50,spin(UP,r))
    put(rock,'3003','dark tan',0,-48,-20)
    for x,z,r in ((-30,-50,-90),(30,-50,0),(-30,10,180),(30,10,90)):
        put(rock,'3676',STONE,x,-48,z,spin(UP,r))
    for z in (-70,30):
        put(rock,'3004',STONE,0,-48,z)
    for z in (-40,0):
        put(rock,'3001',SILVER,0,-72,z)
    put(rock,'3010',SILVER,0,-72,-70)
    for x,z,r in ((-10,-10,180),(10,-10,90)):
        put(rock,'85080',SILVER,x,-96,z,spin(UP,r))
    put(rock,'14769',STONE,0,-80,-60)
    scene.add(rock)

    # Oak on the far side: textured trunk, spreading roots, staggered foliage.
    tree = Assembly('The old oak')
    for x,z,r in ((90,70,-90),(150,70,90),(110,50,0),(130,90,180)):
        put(tree,'3040b','tan',x,-24,z,spin(UP,r))
    for y in (-24,-48,-72,-96,-120,-144,-168,-192):
        put(tree,'30136','dark orange',120,y,70)
    for y in (-216,-240):
        put(tree,'3010','reddish brown',120,y,70)
    put(tree,'3795','reddish brown',120,-248,80)
    for x,z in ((80,60),(160,60),(80,100),(160,100)):
        put(tree,'3001','dark green',x,-272,z)
    for x,z in ((60,60),(180,60),(60,100),(180,100)):
        put(tree,'3003','green',x,-296,z)
    for x,z,r in ((60,50,0),(180,50,0),(60,110,180),(180,110,180)):
        put(tree,'3039','green',x,-320,z,spin(UP,r))
    for x,z in ((100,50),(100,70),(140,90),(140,110)):
        put(tree,'3004','bright green',x,-296,z)
    for x,z in ((100,60),(140,100)):
        put(tree,'3003','lime',x,-320,z)
    for x in (60,180):
        put(tree,'3003','lime',x,-320,80)
    put(tree,'3001','lime',120,-344,80)
    for x,z,r in ((70,80,-90),(170,80,90)):
        put(tree,'3039','lime',x,-344,z,spin(UP,r))
    for x,z in ((110,90),(130,90)):
        put(tree,'3040b','green',x,-368,z)
    scene.add(tree)

    # The round shield rests on a paving stone and leans against the boulder.
    # Its small roll and yaw seat the circular rim against the uneven stone.
    shield = Assembly('Galahads shield')
    board = shield.add('87081',color='black')
    for z in (-10,10):
        put(shield,'3710','blue',0,-8,z)
    boss = put(shield,'30367c','white',0,-32,0)
    shield.attach('33291',to=boss.open[0],by=('tube',0),orient=ID,color='bright light orange')
    put(scene,'3068b','dark tan',0,-8,-120)
    scene.add(shield,pose=Pose((0.9955736720459567,-0.09398298401987451,0.0005120973053628168,0.05431350887098656,0.5708860398650483,-0.8192308418518702,0.0767014099156685,0.8156324712773044,0.5734636566645056),(2.275231094324104,-54.41309397999198,-122.51707128424802)))

    # Woodland path, scattered moss and blossoms.
    for x,z in ((-120,-140),(40,-140),(100,-120)):
        put(scene,'3068b','dark tan',x,-8,z)
    for x,z in ((-130,100),(-90,140)):
        put(scene,'3021','green',x,-8,z)
    for x,z in ((-150,110),(-70,130),(150,-110)):
        stem = put(scene,'4727','bright green',x,(-32 if x<0 else -24),z)
        scene.attach('33291',to=stem.open[0],by=('tube',0),orient=ID,color='dark pink')
    return scene

if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=22)

from brickagent import Assembly, ID, UP, move, spin, check, view


def build():
    scene = Assembly('The Vermilion Gate')
    def put(stem, color, x, y, z, rot=ID):
        return scene.add(stem, color=color, pose=move(x,y,z) @ rot)
    # A joined, stepped garden base gives the warrior room beside the gateway.
    put('91405','bright green',40,0,0)
    put('3028','bright green',-180,0,0,spin(UP,90))
    for z in (-80,80):
        put('3021','green',-110,-8,z)
    put('3029','dark bluish gray',80,-8,0,spin(UP,90))
    for z in (-80,80):
        put('87079','light bluish gray',80,-16,z,spin(UP,90))
    for x in (70,90):
        put('2431','light bluish gray',x,-16,0,spin(UP,90))
    for x,z in ((20,-100),(140,100),(-60,60),(-200,80)):
        put('3068b','dark tan',x,-8,z)
    # Torii: stout feet, tapering posts, lower tie beam and projecting upper lintel.
    for x in (0,160):
        put('3002','black',x,-24,30,spin(UP,90))
        for i in range(4):
            put('3001','red',x,-48-24*i,40,spin(UP,90))
        for i in range(2):
            put('3003','red',x,-144-24*i,40)
        put('3004','red',x,-192,30)
        put('3004','red',x,-216,30)
    for x in (20,140):
        put('3009','red',x,-240,30)
    # Finish each post above the tie beam.
    for x in (0,160):
        put('3004','red',x,-264,30)
        put('3004','red',x,-288,30)
    for x in (20,140):
        for z in (30,50):
            put('3659','red',x,-312,z)
        put('2456','black',x,-336,40)
    # Central gakuzuka brace and a pale shrine plaque.
    for y in (-264,-288):
        brace=put('47905','red',70,y,30)
    put('3003','trans red',80,-312,40)
    scene.attach('3069b',to=brace.open[0],by=('hole',0),
                 orient=spin((1,0,0),90) @ spin(UP,90),color='white')
    # A bridge over the lintel seam keeps both halves locked together.
    put('3795','reddish brown',80,-344,40)
    for x,angle in ((-30,90),(190,-90)):
        put('3040b','black',x,-360,30,spin(UP,angle))
    # Low stone lantern with a warm, transparent core and a broad pagoda cap.
    put('11212','dark bluish gray',150,-8,-70)
    put('3005','light bluish gray',150,-32,-70)
    put('3941','trans orange',150,-56,-70)
    put('11212','dark bluish gray',150,-64,-70)
    put('3005','light bluish gray',150,-88,-70)
    put('14769','dark bluish gray',150,-96,-70)
    # Sparse leaves and flowers at the edges preserve a clear path.
    for x,z in ((-70,110),(190,110),(190,-130)):
        p=put('4727','bright green',x,-24,z)
        scene.attach('33291',to=p.open[0],by=('tube',0),color='dark pink')
    # Brick-built samurai. Local front is -Z.
    def fig(stem,color,x,y,z,rot=ID):
        return put(stem,color,x-160,y,z-20,rot)
    for x in (-40,40):
        fig('3002','black',x,-24,-10,spin(UP,90))
    for x in (-30,30):
        for y in (-48,-72):
            fig('3005','dark red',x,y,-10)
    fig('2456','dark red',0,-96,0)
    # Studs facing forward carry the red lacquered breastplate.
    for y in (-120,-144):
        for x in (-20,20):
            fig('30136','black',x,y,10)
        holder=fig('30414','blue',0,y,-10)
        for index in (0,2):
            scene.attach('85984',to=holder.open[index],by=('hole',0),orient=spin((1,0,0),90),color='red')
    fig('2456','dark red',0,-168,0)
    # Both arms reach forward, and both yellow fists seat under the sword hilt.
    for x in (-50,50):
        fig('3710','blue',x,-104,-40,spin(UP,90))
        fig('3004','dark blue',x,-128,-60,spin(UP,90))
        fig('3002','black',x,-152,-60)
    for x in (-30,30):
        fig('3005','yellow',x,-176,-70)
    fig('3710','tan',0,-184,-70)
    fig('3034','light bluish gray',100,-192,-60)
    for x in (60,140):
        fig('87079','light bluish gray',x,-200,-60)
    # Small guard at the blade's root.
    fig('6141','dark bluish gray',10,-192,-70)
    fig('3001','tan',0,-192,0)
    face=fig('30414','tan',0,-216,-10)
    for x in (-20,20):
        fig('3004','tan',x,-216,10)
    for index in (1,2):
        scene.attach('98138p07',to=face.open[index],by=('tube',0),color='white')
    fig('87081','black',0,-240,0)
    for x in (-20,20):
        for z in (-10,10):
            fig('3004','black',x,-264,z)
    for x in (-10,10):
        fig('3040b','black',x,-288,-10)
    for x,angle in ((-30,90),(30,-90)):
        fig('60481a','white',x,-312,10,spin(UP,angle))
    return scene

if __name__ == '__main__':
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=10,el=22,width=1600,height=1100)

"""The Infinite Aisle: a brick-built space ranger meets his retail copies."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

WHITE='white'
GREEN='lime'
PURPLE='dark purple'

def put(a, stem, x, y, z, c, rot=ID):
    return a.add(stem, pose=move(x,y,z) @ rot, color=c)

def ranger(raised=False):
    a=Assembly('ranger_raised_visor' if raised else 'ranger_in_box')
    # Two independent boots are tied together by the hip plate and shoulder yoke.
    for x in (-30,30):
        put(a,'3623',x,-8,-10,GREEN,spin(UP,90))
        put(a,'3004',x,-32,0,WHITE,spin(UP,90))
        put(a,'3004',x,-56,0,WHITE,spin(UP,90))
    put(a,'3020',0,-64,0,PURPLE)
    put(a,'3001',0,-88,0,WHITE)
    for x in (-20,20):
        chest=put(a,'11211',x,-112,-10,GREEN)
        for i,col in enumerate((GREEN,'red') if x<0 else ('blue',GREEN)):
            a.attach('6141',to=chest.open[i],by=('tube',0),color=col)
    put(a,'3010',0,-112,10,WHITE)
    for x in (-50,50):
        put(a,'3024',x,-56,10,WHITE)
        put(a,'3024',x,-64,10,PURPLE)
        put(a,'3062b',x,-88,10,WHITE)
        put(a,'3062b',x,-112,10,WHITE)
    put(a,'3795',0,-120,0,WHITE)
    for x in (-50,50):
        put(a,'11477',x,-120,0,GREEN)
    # Broad collar and purple hood, a characteristic white/green/purple silhouette.
    put(a,'3031',0,-128,0,GREEN)
    neck=put(a,'87580',0,-136,-20,PURPLE)
    head=Assembly('purple_hood_and_face')
    headbase=put(head,'3022',0,-8,0,PURPLE)
    lower=put(head,'11211',0,-32,-10,'light nougat')
    head.attach('3069bp69',to=lower.open[0],by=('hole',0),color='light nougat')
    put(head,'3004',0,-32,10,PURPLE)
    eyes=put(head,'11211',0,-56,-10,'light nougat')
    for i in range(2):
        head.attach('98138p0b',to=eyes.open[i],by=('tube',0),color=WHITE)
    put(head,'3004',0,-56,10,PURPLE)
    put(head,'30602',0,-56,0,PURPLE)
    a.attach(head,to=neck.open[0],by=headbase.tube[0],orient=spin(UP,-30) if raised else ID)
    # Rear helmet pivot on a real horizontal clip; the transparent canopy swings up.
    put(a,'3004',0,-152,30,WHITE)
    put(a,'3023',0,-160,30,WHITE)
    holder=put(a,'11476',0,-168,30,PURPLE,spin(UP,180))
    a.attach('18990',to=holder.clip[0],by=('bar',0),orient=spin((1,0,0),-100) if raised else spin((1,0,0),-45),color='trans clear')
    return a


def package(figure):
    a=Assembly('white_and_green_retail_package')
    put(a,'41539',0,-8,0,WHITE)
    a.add(figure,pose=move(0,-8,0))
    for x in (-70,70):
        for z in (-70,70):
            for y in (-80,-152,-224,-296):
                put(a,'14716',x,y,z,WHITE)
    # A transparent retail window, rather than an open-front display cubby.
    for y in (-152,-272):
        put(a,'59349',0,y,-70,'trans clear')
        put(a,'59349',0,y,70,WHITE,spin(UP,180))
    for z in (-70,70):
        put(a,'3009',0,-32,z,GREEN)
    put(a,'3009',0,-296,70,GREEN)
    for x in (-40,0,40):
        band=put(a,'11211',x,-296,-70,GREEN)
        if x==0:
            a.attach('3069bp25',to=band.open[0],by=('hole',0),color=WHITE)
        elif x<0:
            a.attach('3070bpx0',to=band.open[0],by=('hole',0),color=PURPLE)
            a.attach('3070b',to=band.open[1],by=('hole',0),color=WHITE)
        else:
            a.attach('3069bp80',to=band.open[0],by=('hole',0),color=WHITE)
    put(a,'41539',0,-304,0,WHITE)
    return a


def shelf_row(box):
    a=Assembly('two_tiers_of_identical_boxed_rangers')
    # Posts fill the one-stud gaps between boxes; continuous boards lock all bays.
    for y in (-8,-320,-632):
        for x in range(-260,261,40):
            put(a,'3832',x,y,0,'dark bluish gray',spin(UP,90))
    for x in (-270,-90,90,270):
        for z in (-90,90):
            for base in (-8,-320):
                for level in range(12):
                    put(a,'3005',x,base-24*(level+1),z,'light bluish gray')
                put(a,'3024',x,base-296,z,'light bluish gray')
                put(a,'3024',x,base-304,z,'light bluish gray')
    for x in (-180,0,180):
        for y in (-8,-320):
            a.add(box,pose=move(x,y,0))
    return a


FONT={
    'R':('110','101','110','101','101'),
    'A':('010','101','111','101','101'),
    'N':('101','111','111','111','101'),
    'G':('111','100','101','101','111'),
    'E':('111','100','110','100','111'),
    'S':('111','100','111','001','111'),
}


def store_header(a):
    panels=[]
    for x in (-240,-80,80,240):
        # Three stacked support bricks and a side-facing upper stud.
        for y in (-656,-680):
            put(a,'3005',x+10,y,10,PURPLE)
        holder=put(a,'87087',x+10,-704,10,PURPLE)
        # Native z=-10 becomes +Y=10 on the sign face.
        panel=a.attach('3036',to=holder.open[0],by=('hole',26),orient=spin((1,0,0),90),color=PURPLE)
        panels.append(panel)
    # Locate the actual grid in the mounted panels, keeping every letter seated.
    studs=[s for p in panels for s in p.stud]
    xs=sorted(set(round(s.at[0],6) for s in studs))
    ys=sorted(set(round(s.at[1],6) for s in studs))
    word='RANGERS'
    for n,letter in enumerate(word):
        for row,line in enumerate(FONT[letter]):
            for col,bit in enumerate(line):
                if bit=='1':
                    target=(xs[2+n*4+col],ys[row],studs[0].at[2])
                    stud=min(studs,key=lambda s:sum((s.at[k]-target[k])**2 for k in range(3)))
                    a.attach('3070b',to=stud,by=('hole',0),color=WHITE)


def shop_floor():
    a=Assembly('tiled_toy_store_floor')
    for x in (-400,-240,-80,80,240,400):
        for z in (-320,-160,0,160,320):
            put(a,'41539',x,0,z,'dark bluish gray')
    # The staggered second layer bridges the base's X seams.
    for x in (-460,-400,-320,-240,-160,-80,0,80,160,240,320,400,460):
        for z in (-320,-160,0,160,320):
            stem='3034' if abs(x)==460 else '3035'
            put(a,stem,x,-8,z,'light bluish gray',spin(UP,90))
    # Half tiles at the ends shift the checkerboard across the Z seams.
    for x in range(-460,461,40):
        for z in range(-360,361,40):
            # Expose studs under the shelving, so it locks into the display base.
            under_side = abs(x)>=260 and -400 < z <= 200
            under_back = abs(x)<280 and z>=200
            if under_side or under_back:
                continue
            edge=abs(x)>400 or abs(z)>320
            shade='dark bluish gray' if edge else ('white' if ((x+460)//40+(z+360)//40)%2==0 else 'light bluish gray')
            put(a,'3068b',x,-16,z,shade)
        for z in (-390,390):
            if abs(x)>=280 or z<0:
                put(a,'3069b',x,-16,z,'dark bluish gray')
    return a


def build():
    scene=Assembly('The_Infinite_Aisle')
    scene.add(shop_floor())
    boxed_figure=ranger(False)
    box=package(boxed_figure)
    row=shelf_row(box)
    # The two side banks face into the aisle. A third bank closes its far end.
    scene.add(row,pose=move(-360,-8,-100) @ spin(UP,90))
    scene.add(row,pose=move(360,-8,-100) @ spin(UP,-90))
    back=shelf_row(box)
    store_header(back)
    scene.add(back,pose=move(0,-8,300))
    # Clear foreground staging: an unboxed toy looks toward the left-hand copies.
    scene.add(ranger(True),pose=move(-70,-16,-250) @ spin(UP,-60))
    return scene

if __name__=='__main__':
    model=build()
    validated = check(model)
    assert 400 <= len(validated) <= 4000
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=0, el=17, width=1600, height=1300)
    view(model, output / 'three_quarter.png', az=-25, el=24, width=1600, height=1300)

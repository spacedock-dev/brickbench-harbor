from brickagent import Assembly, ID, UP, move, spin, check, view


def build():
    model = Assembly('The Walnut Guard')
    turn = spin(UP, 90)
    front = spin((1, 0, 0), 90)
    def put(stem, color, x, y, z, rotation=ID):
        return model.add(stem, color=color, pose=move(x, y, z) @ rotation)

    # A square timber pedestal with a gold foundation and stone inlay.
    put('3032', 'yellow', 0, -8, -20)
    put('3795', 'reddish brown', 0, -8, 40)
    for x in (-30, 30):
        for z in (-40, 0):
            put('3002', 'reddish brown', x, -32, z)
    put('2456', 'black', 0, -32, 40)
    for z in (-40, 40):
        put('87079', 'light bluish gray', 0, -40, z)
    for x in (-50, 50):
        put('2431', 'light bluish gray', x, -40, 0, turn)

    # Separate pointed boots and long, straight navy trousers.
    for x in (-30, 30):
        put('3004', 'black', x, -56, 0, turn)
        put('3040b', 'black', x, -80, 10)
        for y in (-104, -128, -152):
            put('3004', 'dark blue', x, y, 0, turn)

    # Red tunic, a broad black belt, and gold epaulettes.
    put('3001', 'red', 0, -176, 0)
    for x in (-20, 20):
        put('3002', 'black', x, -200, 10, turn)
    for y in (-224, -248):
        put('3001', 'red', 0, y, 0)
    for z in (-10, 10):
        put('3009', 'red', 0, -272, z)
    collar_support = put('3003', 'red', 0, -296, 0)
    for x in (-40, 40):
        put('3003', 'yellow', x, -296, 0)
    for x in (-50, 50):
        for y in (-248, -224):
            put('3004', 'red', x, y, 0, turn)
        put('3004', 'white', x, -200, 0, turn)
        put('3004', 'medium nougat', x, -176, 0, turn)

    # White chest braid and two metal buttons.
    chest = model.attach('44728', to=collar_support.stud[0], by=('hole', 0), orient=ID, color='white')
    for i in (0, 1):
        model.attach('6141', to=chest.open[i], by=('tube', 0), orient=front, color='dark bluish gray')
    model.attach('3069b', to=chest.open[2], by=('hole', 0), orient=front, color='white')

    # Head foundation and rear lever mounting point.
    put('3795', 'reddish brown', 0, -304, 20)
    for x in (-30, 10, 30):
        put('3005', 'medium nougat', x, -328, 10)
    rear = put('47905', 'black', -10, -328, 30)
    jaw = put('3010', 'light bluish gray', 0, -328, -10)
    for x in (-30, 30):
        for y in (-352, -376):
            put('3005', 'medium nougat', x, y, -10)
    for y in (-352, -376):
        put('3010', 'bright light yellow', 0, y, 10)
    nut = model.attach('3005', to=jaw.stud[1], by=('hole', 0), orient=ID, color='yellow')
    model.attach('6141', to=nut.stud[0], by=('tube', 0), orient=ID, color='reddish brown')

    # A white moustache backing hangs over the open mouth.
    roof = put('3010', 'bright light yellow', 0, -400, -10)
    put('3010', 'bright light yellow', 0, -400, 10)
    bracket = model.attach('44728', to=roof.stud[1], by=('hole', 0), orient=ID, color='white')
    model.attach('85984', to=bracket.open[2], by=('hole', 1), orient=front, color='black')
    model.attach('85984', to=bracket.open[3], by=('hole', 0), orient=front, color='black')
    nose = model.attach('3023b', to=bracket.open[0], by=('hole', 0), orient=front, color='tan')
    model.attach('3023b', to=nose.stud[0], by=('hole', 0), orient=front, color='tan')
    eyes = put('30414', 'tan', 0, -432, -10)
    put('3010', 'bright light yellow', 0, -424, 10)
    put('3710', 'tan', 0, -432, 10)
    for i in (0, 3):
        model.attach('98138p07', to=eyes.open[i], by=('tube', 0), orient=front, color='white')

    model.attach('3023b', to=eyes.open[1], by=('hole', 0), orient=front, color='tan')

    # A tall black shako and its wider brim.
    put('2456', 'black', 0, -456, 0)
    for y in (-480, -528):
        for x in (-20, 20):
            put('3002', 'black', x, y, 10, turn)
    # Side-stud bricks in the middle course carry the curved gold braid.
    mounts = [put('47905', 'black', x, -504, -10) for x in (-10, 10)]
    for x in (-30, 30):
        put('30136', 'black', x, -504, 0, turn)
    for x in (-20, 20):
        put('30136', 'black', x, -504, 30)
    band_plate = model.attach('3023b', to=mounts[0].open[0], by=('hole', 0), orient=front, color='tan')
    model.attach('93273', to=band_plate.stud[0], by=('hole', 0),
                 orient=spin((0, 0, 1), 90) @ front, color='yellow')

    # The long rear lever has a narrow shaft and a black grip.
    lever_rotation = spin((0, 0, 1), 90) @ spin((1, 0, 0), -90)
    end = rear.open[1]
    for color in ['light bluish gray'] * 4 + ['black']:
        lever = model.attach('3004', to=end, by=('hole', 0), orient=lever_rotation, color=color)
        end = lever.stud[0]
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=30, el=15, width=1200, height=1400)
    view(model, '/work/back.png', az=210, el=20, width=1200, height=1400)

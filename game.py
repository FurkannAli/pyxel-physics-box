import pyxel

x = 40
y = 40

_gravityVal = 0.4
_rightWallPos = 112
_floorPos = 112
_massValue = 1
_frictionValueFloor = 0.1
_frictionValueAir = 0.01

gravity = _gravityVal
velo_y = 0
velo_x = 0
onAir = True
isTouchingWall = False
wasTouchingWall = False
bouncyModeOn_x = False
bouncyModeOn_y = False
statusMessage = ""
objectMassValue = _massValue
frictionValue = _frictionValueFloor
freakyctionOn = True
jetpack = True

#N = mass * gravity
#Freakyction = frictionValue * N

def update():
    global x
    global y
    global gravity
    global velo_y
    global velo_x
    global onAir
    global isTouchingWall
    global wasTouchingWall
    global bouncyModeOn_x
    global bouncyModeOn_y
    global statusMessage
    global jetpack

    global objectMassValue
    global frictionValue

    if(pyxel.btn(pyxel.KEY_D)):
        velo_x += 0.1

    if(pyxel.btn(pyxel.KEY_A)):
        velo_x -= 0.1

    if(pyxel.btn(pyxel.KEY_SPACE)):
        if(jetpack):   
            pyxel.play(0,3)
            velo_y -= 0.5
            onAir = True
        elif(not onAir):
            velo_y -= 5
            onAir = True
            pyxel.play(0,0)
            

    if(pyxel.btn(pyxel.KEY_0)):
        velo_x = 0
        velo_y = 0

    if(pyxel.btn(pyxel.KEY_LEFTBRACKET)):
        gravity -= 0.01
        gravity = round(gravity, 2)
        statusMessage = f"gravity: {gravity}"
    
    if(pyxel.btn(pyxel.KEY_RIGHTBRACKET)):
        gravity += 0.01
        gravity = round(gravity, 2)
        statusMessage = f"gravity: {gravity}"

    if(pyxel.btnp(pyxel.KEY_LEFTBRACKET) and pyxel.btnp(pyxel.KEY_RIGHTBRACKET)):
        gravity = _gravityVal
        statusMessage = f"gravity: {gravity}"

    if(pyxel.btn(pyxel.KEY_SHIFT) and pyxel.btnp(pyxel.KEY_B)):
        bouncyModeOn_y = not bouncyModeOn_y
        print(f"bouncyModeOn_y: {bouncyModeOn_y}")
        statusMessage = f"b_x: {bouncyModeOn_x}, b_y: {bouncyModeOn_y}"
    else:
        if(pyxel.btnp(pyxel.KEY_B)):
            bouncyModeOn_x = not bouncyModeOn_x
            print(f"bouncyModeOn_x: {bouncyModeOn_x}")
            statusMessage = f"b_x: {bouncyModeOn_x}, b_y: {bouncyModeOn_y}"
        
    if(pyxel.btnp(pyxel.KEY_J)):
        jetpack = not jetpack
        statusMessage = f"jetpack: {jetpack}"

    if(pyxel.btnp(pyxel.KEY_Q)):
        quit()


    #what if you add a platform or something......?
    if(y<_floorPos):
        onAir = True

    velo_y += gravity
    y += velo_y

    x += velo_x

    print(f"bouncyModeOn_x: {bouncyModeOn_x}, bouncyModeOn_y: {bouncyModeOn_y}")
    print(f"velo_x: {velo_x:2f}, x: {x:2f}, isTouchingWall: {isTouchingWall}, wasTouchingWall: {wasTouchingWall}")
    print(f"velo_y: {velo_y:2f}, y: {y:2f}, onAir: {onAir}")

    x = min(x, _rightWallPos)
    x = max(0, x)
    y = min(y, _floorPos)
    y = max(0, y)
    
    if((x <= 0) or (x >= _rightWallPos)):
        if(bouncyModeOn_x):
            velo_x = velo_x * -1
        else:
            velo_x = 0

        isTouchingWall = True
    else:
        isTouchingWall = False
        wasTouchingWall = False

    if((y>=_floorPos)):
        if(bouncyModeOn_y):
            velo_y = velo_y * -1
        else:
            velo_y=0

        if(onAir):
            pyxel.play(0, 2)
            onAir = False

    if(y==0):
        if(bouncyModeOn_y):
            velo_y = velo_y * -1
            pyxel.play(0,2)
        else:
            velo_y=0

    if(isTouchingWall and not wasTouchingWall):
        pyxel.play(0,2)
        wasTouchingWall = True


    freakyction = frictionValue * objectMassValue * gravity
    freakyction_Air = _frictionValueAir
    #friction bullshit
    if(freakyctionOn):
        print(f"FrictionValue: {frictionValue}, Friction: {freakyction:2f}")

        #mandotary air friction calculation...
        #yeah we dont ignore the air friction here
        #because they get value 0 "friction calculation if function"s doesnt work on them
        if(abs(velo_x) < freakyction_Air):
            velo_x = 0
        if(abs(velo_y) < freakyction_Air):
            velo_y = 0
        if(velo_x>0):
            velo_x -= freakyction_Air
        if(velo_x<0):
            velo_x += freakyction_Air
        if(velo_y<0):
            velo_y += freakyction_Air
        if(velo_y>0):
            velo_y -= freakyction_Air

        if(not onAir):
            if(abs(velo_x) < freakyction):
                velo_x = 0
            else:
                if(velo_x > 0):
                    velo_x -= freakyction
                elif(velo_x < 0):
                    velo_x += freakyction


    

def draw():
    global statusMessage

    pyxel.cls(0)
    pyxel.blt(x,y,0,0,0,16,16)
    pyxel.text(1, 1, statusMessage, 9)



pyxel.init(128, 128, title="Test Game")
pyxel.load("game_resource.pyxres")
pyxel.run(update, draw)


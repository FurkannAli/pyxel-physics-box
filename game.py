import pyxel
import random

_startingPosX = 40
_startingPosY = 40

_gravityVal = 0.4
_rightWallPos = 112
_floorPos = 112
_massValue = 1
_frictionValueFloor = 0.1
_frictionValueAir = 0.01

_particleLife = 10
_particleVelo = 5

#N = mass * gravity
#Freakyction = frictionValue * N

class Game():
    def __init__(self, gravity, bouncyModeOn_x, bouncyModeOn_y, statusMessage, freakyctionOn):
        pyxel.init(128, 128, title="Test Game")
        pyxel.load("game_resource.pyxres")

        self.gravity = gravity
        self.bouncyModeOn_x = bouncyModeOn_x
        self.bouncyModeOn_y = bouncyModeOn_y
        self.statusMessage = statusMessage
        self.freakyctionOn = freakyctionOn

        self.particles = []
        self.boulders = []

        self.player = Player(self, _startingPosX, _startingPosY, 0, 0, 0, 0, 16, 16, True, False, False, _massValue, True, True, 2)
        self.boulder = MiscObject(self, _startingPosX+30, _startingPosY+30, 5, -10, 16, 0, 16, 16, True, False, False, _massValue, False, 4)

        pyxel.run(self.update, self.draw)

    def update(self):
        if(pyxel.btn(pyxel.KEY_LEFTBRACKET)):
            self.gravity -= 0.01
            self.gravity = round(self.gravity, 2)
            self.statusMessage = f"gravity: {self.gravity}"

        if(pyxel.btn(pyxel.KEY_RIGHTBRACKET)):
            self.gravity += 0.01
            self.gravity = round(self.gravity, 2)
            self.statusMessage = f"gravity: {self.gravity}"

        if(pyxel.btnp(pyxel.KEY_LEFTBRACKET) and pyxel.btnp(pyxel.KEY_RIGHTBRACKET)):
            self.gravity = _gravityVal
            self.statusMessage = f"gravity: {self.gravity}"

        if(pyxel.btn(pyxel.KEY_SHIFT) and pyxel.btnp(pyxel.KEY_B)):
            self.bouncyModeOn_y = not self.bouncyModeOn_y
            print(f"bouncyModeOn_y: {self.bouncyModeOn_y}")
            self.statusMessage = f"b_x: {self.bouncyModeOn_x}, b_y: {self.bouncyModeOn_y}"
        else:
            if(pyxel.btnp(pyxel.KEY_B)):
                self.bouncyModeOn_x = not self.bouncyModeOn_x
                print(f"bouncyModeOn_x: {self.bouncyModeOn_x}")
                self.statusMessage = f"b_x: {self.bouncyModeOn_x}, b_y: {self.bouncyModeOn_y}"
        print(f"bouncyModeOn_x: {self.bouncyModeOn_x}, bouncyModeOn_y: {self.bouncyModeOn_y}")

        if(pyxel.btnp(pyxel.KEY_F)):
            self.freakyctionOn = not self.freakyctionOn
            print(f"Friction: {self.freakyctionOn}")
            self.statusMessage = f"Friction: {self.freakyctionOn}"

        if(pyxel.btnp(pyxel.KEY_Q)):
            quit()

        update_entities(self.particles)
        cleanup_entities(self.particles)
        update_entities(self.boulders)

        self.player.update()

    def draw(self):
        pyxel.cls(0)
        pyxel.text(1, 1, self.statusMessage, 9)

        draw_entities(self.particles)
        draw_entities(self.boulders)

        self.player.draw()

def update_entities(entities):
    for e in entities:
        e.update()

def draw_entities(entities):
    for e in entities:
        e.draw()

def cleanup_entities(entities):
    alive = []
    for e in entities:
        if e.life > 0:
            alive.append(e)
    entities[:] = alive

def calculateFriction(game, log, vx, vy, objectMassValue, onAir):
    freakyction = _frictionValueFloor * objectMassValue * game.gravity
    freakyction_Air = _frictionValueAir

    if(game.freakyctionOn):
        if(log):
            print(f"FrictionValue: {_frictionValueFloor}, Friction: {freakyction:.2f}")

        #mandotary air friction calculation...
        #yeah we dont ignore the air friction here
        #because they get value 0 "friction calculation if function"s doesnt work on them
        if(abs(vx) < freakyction_Air):
            vx = 0
        if(abs(vy) < freakyction_Air):
            vy = 0
        if(vx>0):
            vx -= freakyction_Air
        if(vx<0):
            vx += freakyction_Air
        if(vy<0):
            vy += freakyction_Air
        if(vy>0):
            vy -= freakyction_Air

        if(not onAir):
            if(abs(vx) < freakyction):
                vx = 0
            else:
                if(vx > 0):
                    vx -= freakyction
                elif(vx < 0):
                    vx += freakyction

    return vx, vy


class Particle:
    def __init__(self, game, x, y, vx, vy, life, color):
        self.game = game
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.life = life
        self.color = color

        self.game.particles.append(self)

    def update(self):
        self.x += self.vx
        self.vy += self.game.gravity
        self.y += self.vy

        self.life -= 1

    def draw(self):
        pyxel.rect(self.x,self.y,2,2,self.color)

def ParticleCreate(game, x, y):
    Particle(game, x, y, random.randint(-_particleVelo, _particleVelo), random.randint(-_particleVelo, _particleVelo), _particleLife, 10)

# TODO: collisions!!!
class MiscObject:
    def __init__(self, game, x, y, vx, vy, u, v, w, h, onAir, isTouchingWall, wasTouchingWall, objectMassValue, isPlayer, bounceSound=4):
        self.game = game

        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

        self.u = u
        self.v = v
        self.w = w
        self.h = h

        self.bounceSound = bounceSound

        self.onAir = onAir
        self.isTouchingWall = isTouchingWall
        self.wasTouchingWall = wasTouchingWall
        self.objectMassValue = objectMassValue
        self.isPlayer = isPlayer

        if(not isPlayer):
            self.game.boulders.append(self)

    def update(self):
        #what if you add a platform or something......?
        if(self.y<_floorPos):
            self.onAir = True

        self.vy += self.game.gravity
        self.y += self.vy
        self.x += self.vx

        self.x = min(self.x, _rightWallPos)
        self.x = max(0, self.x)
        self.y = min(self.y, _floorPos)
        self.y = max(0, self.y)

        if(self.x <= 0 or self.x >= _rightWallPos):
            if(self.game.bouncyModeOn_x):
                self.vx *= -1
                ParticleCreate(self.game, self.x, self.y)
            else:
                self.vx = 0
            self.isTouchingWall = True
        else:
            self.isTouchingWall = False
            self.wasTouchingWall = False
        
        if(self.y>=_floorPos):
            if(self.game.bouncyModeOn_y):
                self.vy *= -1
                if(abs(self.vy) > 1):
                    ParticleCreate(self.game, self.x, self.y)
            else:
                self.vy = 0
            if(self.onAir):
                pyxel.play(0, self.bounceSound)
                self.onAir = False
        
        if(self.y == 0):
            if(self.game.bouncyModeOn_y):
                self.vy *= -1
                ParticleCreate(self.game, self.x, self.y)
                pyxel.play(0, self.bounceSound)
            else:
                self.vy = 0
        
        if(abs(self.vx) > 2 and not self.onAir):
            ParticleCreate(self.game, self.x + 8, self.y + 10)
        
        if(self.isTouchingWall and not self.wasTouchingWall):
            pyxel.play(0, self.bounceSound)
            self.wasTouchingWall = True

        self.vx, self.vy = calculateFriction(self.game, False, self.vx, self.vy, self.objectMassValue, self.onAir)

    def draw(self):
        pyxel.blt(self.x, self.y, 0, self.u, self.v, self.w, self.h, 0)
    
# TODO: modular sound effects. player originally had different sound effects but since functions are getting inherited now its using the same sound stuff from MiscObject. Maybe can create a sound array something..?
class Player(MiscObject):
    def __init__(self, game, x, y, vx, vy, u, v, w, h, onAir, isTouchingWall, wasTouchingWall, objectMassValue, isPlayer, jetpack, bounceSound):
        self.jetpack = jetpack
        #isPlayer True
        super().__init__(game, x, y, vx, vy, u, v, w, h, onAir, isTouchingWall, wasTouchingWall, objectMassValue, isPlayer, bounceSound)

    def update(self):
        if(pyxel.btn(pyxel.KEY_D)):
            self.vx += 0.1

        if(pyxel.btn(pyxel.KEY_A)):
            self.vx -= 0.1

        if(pyxel.btn(pyxel.KEY_SPACE)):
            if(self.jetpack):   
                pyxel.play(0,3)
                self.vy -= 0.5
                self.onAir = True
            elif(not self.onAir):
                self.vy -= 5
                self.onAir = True
                pyxel.play(0,0)

        print(f"velo_x: {self.vx:.2f}, x: {self.x:.2f}, isTouchingWall: {self.isTouchingWall}, wasTouchingWall: {self.wasTouchingWall}")
        print(f"velo_y: {self.vy:.2f}, y: {self.y:.2f}, onAir: {self.onAir}")

        if(pyxel.btn(pyxel.KEY_0)):
            self.vx = 0
            self.vy = 0

        if(pyxel.btnp(pyxel.KEY_J)):
            self.jetpack = not self.jetpack
            self.game.statusMessage = f"jetpack: {self.jetpack}"

        super().update()


Game(_gravityVal, False, False, "", True)
import pygame, math, pathlib, os, datetime
import pygame._sdl2 as sdl2

os.chdir(pathlib.Path(__file__).parent) # run in main.py

# I suck at this
# Example file showing a basic pygame "game loop"

# pygame setup
pygame.init()

# just saying, I could possibly use opengl or SDL2 rendering to speed up the game.
# right now its lots to do w cpu so its not too fast and it lags a lot
# so yeah I am thinking this could definitely change
# but the rendering code would have to be rewritten. at least physics wise its good because thats more annoying lol

# 11/26/2026: Convert to SDL2 (Good)
# 11/26/2026: Remove non-sdl functions
# sdl2 = pygame._sdl2

# 11/27/2026: Goal is to convert the game from...
# Only supporting 1280 x 720
# To supporting a range of window modes!!!
# Like 1600x900

# set game heights an shieeeet
g_width = 1600
g_height = 900


# half widths for easines
hg_width = g_width/2
hg_height = g_height/2

window = sdl2.Window("PyDash (SDL2)", size=(g_width,g_height))

# maybe support multi window drawing for some retarded reason. I know, it's stupid. Fuck you.
# Yeah do NOT do that. That's bad. That's not gonna work.

render = sdl2.Renderer(window)
render.draw_blend_mode = 1 # enable support for drawing transparent shit, legit only for hitboxes doe
clock = pygame.time.Clock()
running = True

# pygame.display.set_caption("PyDash")

class Player(): # Most likely will be a shell, with a function called "tickPlayer" to actually tick the physics.
    # actually nevermind that comment. I want to do many, many things with this?
    def __init__(self):
        #GAMEPLAY
        #use center to position rects
        self.x = -Game.gridSizeInPixels*8
        self.y = 40
        self.yVelocity = 0 # there is no x velocity dum dum
        self.gamemode = "cube"
        self.grounded = False
        # self.ceilinged = False # not as grounded as grounded :D
        self.mini = False
        self.gravity = 1 # 1 = normal gravity, -1 = flipped gravity, 0 = wuttttt
        self.gamemodeGravity = 1
        #self.gamemodeOrbForce = 1
        #self.gamemodePadForce = 1
        #self.gamemodeJumpForce = 1
        self.speed = (Game.gridSizeInPixels*10.3761348898)/60 # adjust later
        self.rotation = 90 # in degrees
        # self.editorTrailPositionTestingThing = [] #delete ts soon bruh lol
        #self.orbBuffer = False # If can orb buffer
        self.clickBuffer = False #if click can buffer deprecates orb bufferrr
        # \|/ change these based on gamemode
        self.maxYVel = 100
        self.minYVel = -100

        # Gamemode dependent variables
        # self.terminalVelocity = 100 # cube terminal velocity

        #LOCKED
        self.cubeSize = Game.gridSizeInPixels

        #### EXPLAINING GRAVITIES!!!!
        # self.gravity <- trigger changable gravity/portal and orb gravity
        # self.gamemodeGravity <- gamemode-depended gravity multiplier
        # self.baseGravity <- CONSTANT!! DO NOT CHANGE UNLESS YOU ARE MODIFYING GAME-WIDE GRAVITY!!!

        # TODO: Move these into gameplay constants class possibly?
        # Probably not
        self.baseGravity = 2.1 #adjusttt
        self.jumpForce = 26.5 #adjust

        # cool
        self.noclip = False

        # wave trail points, no  other place to put these SORRY!
        self.wavePoints = []

        #Hitboxrects
        self.damageHitboxRect = pygame.Rect(0,0,self.cubeSize,self.cubeSize)
        self.dhrOffsets = [0,0] #hitbox offset. Like when I move it to current (in updatehitbox) it does that.
        
        self.specialHitboxRect = pygame.Rect(0,0,self.cubeSize,self.cubeSize)
        self.shrOffsets = [0,0]

        self.blockHurtHitboxRect = pygame.Rect(0,0,self.cubeSize*0.3,self.cubeSize*0.3)
        self.bhhrOffsets = [0,0]

        self.floorHitboxRect = pygame.Rect(0,0,self.cubeSize,2)
        self.fhrOffsets = [0,(self.cubeSize*0.5)-1]

        self.ceilingHitboxRect = pygame.Rect(0,0,self.cubeSize,2)
        self.chrOffsets = [0,1-(self.cubeSize*0.5)]
        
        #self.sprite = pygame.sprite.Sprite()
        #pygame.sprite.Sprite.__init__(self.sprite)
        #self.sprite.add(spriteGroup)
        self.imageIdiot = pygame.image.load("./resources/icons/missing.png")#.convert_alpha() # surface
        self.imageIdiotSDL = sdl2.Texture.from_surface(render, self.imageIdiot) # only runs once
        return
    def update(self):
        #Stupid sprite
        return
    def resetGameplayVariables(self):
        self.x = -Game.gridSizeInPixels*8
        self.y = 40
        self.yVelocity = 0
        self.gamemode = "cube"
        self.grounded = False
        self.mini = False
        self.gravity = 1
        self.speed = (Game.gridSizeInPixels*10.3761348898)/60
        self.rotation = 90
    def die(self):
        #print("I'm dead!")
        if self.noclip:
            return
        self.resetGameplayVariables()
        currentGame.resetLevel() # cus classes
    def updateHitbox(self): # kinda like scratch gd (NOT PHYSICS)
        # bean

        # Okay so we're presented with LE BIG ISSUE: Wave hitboxes are smaller.
        # So I think what I will do is this:
        # I'm going to check if you're a wave currently and also just re-size the hitboxes too
        # It should work guys. It should work
        
        # (I can't grab currentGamemode)
        miniMult = 1
        if self.mini:
            miniMult = 0.5
        if self.gamemode != "wave":
            self.damageHitboxRect.size = (self.cubeSize *miniMult,self.cubeSize *miniMult)

            self.blockHurtHitboxRect.size = (self.cubeSize*0.3 *miniMult,self.cubeSize*0.3 *miniMult)
    
            self.floorHitboxRect.size = (self.cubeSize *miniMult,2/miniMult)
    
            self.ceilingHitboxRect.size = (self.cubeSize *miniMult,2/miniMult)

            self.damageHitboxRect.center = (self.x + self.dhrOffsets[0]*miniMult, -self.y + self.dhrOffsets[1]*miniMult)
            self.specialHitboxRect.center = (self.x + self.shrOffsets[0]*miniMult, -self.y + self.shrOffsets[1]*miniMult)
            self.blockHurtHitboxRect.center = (self.x + self.bhhrOffsets[0]*miniMult, -self.y + self.bhhrOffsets[1]*miniMult)
            self.floorHitboxRect.center = (self.x + self.fhrOffsets[0]*miniMult, -self.y + self.fhrOffsets[1]*miniMult)
            self.ceilingHitboxRect.center = (self.x + self.chrOffsets[0]*miniMult, -self.y + self.chrOffsets[1]*miniMult)
        else:
            #yanderedev coding
            self.damageHitboxRect.size = (self.cubeSize * 0.4 *miniMult,self.cubeSize *0.4 *miniMult)
            
            self.blockHurtHitboxRect.size = (self.cubeSize*0.3*0.5 *miniMult,self.cubeSize*0.3*0.5 *miniMult)
    
            self.floorHitboxRect.size = (self.cubeSize*0.4 *miniMult,2)
    
            self.ceilingHitboxRect.size = (self.cubeSize*0.4 *miniMult,2)

            self.damageHitboxRect.center = (self.x + self.dhrOffsets[0]*0.4 *miniMult, -self.y + self.dhrOffsets[1]*0.4 *miniMult)
            self.specialHitboxRect.center = (self.x + self.shrOffsets[0]*0.4 *miniMult, -self.y + self.shrOffsets[1]*0.4 *miniMult)
            self.blockHurtHitboxRect.center = (self.x + self.bhhrOffsets[0]*0.5 *miniMult, -self.y + self.bhhrOffsets[1]*0.5 *miniMult)
            self.floorHitboxRect.center = (self.x + self.fhrOffsets[0]*0.4 *miniMult, -self.y + self.fhrOffsets[1]*0.4 *miniMult)
            self.ceilingHitboxRect.center = (self.x + self.chrOffsets[0]*0.4 *miniMult, -self.y + self.chrOffsets[1]*0.4 *miniMult)
        return
    def blitWaveTrailSDL(self): # no clue how to do this, it uses surfaces far too much
        spans = self.wavePoints
        # print(spans)
        
        # okay, we have the spans so it's time to make the image
        # also I will consider DELETING (not ignoring like rn) points that are offscreen, because its optimal
        # update DEFINITELY GOING TO DO THAT
        if spans.__len__() > 10:
            spans.remove(spans[0])
        for span in spans:
            if span[1][0] == False:
                continue
            fakeBlock = Block(span[1][0],span[1][1],"blueRing",blockTypeTexture["blueRing"],0,1)
            if not fakeBlock.getOnScreen():
                spans.remove(span)
                continue
            span_start = span[0]
            span_end = span[1]

            span_width = abs(span_end[0]-span_start[0])
            span_height = abs(span_end[1]-span_start[1])
            span_slope = getSlope(span[0],span[1])

            hypotenuse_length = math.sqrt( abs ( span_width*span_width + span_height*span_height ) )

            if hypotenuse_length < 0:
                hypotenuse_length = abs(hypotenuse_length) # default value cus of one random valuerror that SCARE me
            if hypotenuse_length == 0:
                hypotenuse_length = 1

            rectLeft = span_start[0]-currentGame.cameraX
            rectTop = -span_start[1]+currentGame.cameraY
            if span_slope > 0:
                rectTop = -span_end[1]+currentGame.cameraY

            # rectTop-= 60
            # i fuckijn hate coding
            # rectTop-= 60 / (currentGame.cameraZoom/0.85) # built for 0.85
            
            def zoomFixPoint(x1,y1):
                return ((x1-640)*currentGame.cameraZoom+640,(y1-360)*currentGame.cameraZoom+360)
            
            rectLeft = zoomFixPoint(rectLeft,0)[0]
            # rectTop = zoomFixPoint(rectTop,0)[0]
            rectTop = zoomFixPoint(0,rectTop)[1] # Im so fucking stupid

            # TRIG I KNOW TRIG I KNOW TRIG
            stupid_rise = (span[1][1]-span[0][1])
            stupid_run = (span[1][0]-span[0][0])
            pretty_degrees = math.degrees(math.atan(stupid_rise/stupid_run))

            hypotenuse_length *= currentGame.cameraZoom

            spanRect = pygame.Rect(rectLeft,rectTop,span_width*currentGame.cameraZoom,span_height*currentGame.cameraZoom)
            goody2Tex = sdl2.Texture(render,(hypotenuse_length,int(20*(currentGame.cameraZoom/0.85))),target=True)

            betterErect = pygame.Rect(0,0,hypotenuse_length,int(20*(currentGame.cameraZoom/0.85)))
            betterErect.center = spanRect.center

            betterErect.topleft = (betterErect.left,betterErect.top+10)

            render.target = goody2Tex
            render.draw_color = (255,255,255,round(255*(3/4)))
            render.clear()
            render.target = None

            newImaje = sdl2.Image(goody2Tex)
            newImaje.angle = 360-pretty_degrees
            newImaje.draw(dstrect=betterErect)
    def blitIconSDL(self): # i need it separate, sorry
        tempImage = sdl2.Image(self.imageIdiotSDL)
        # it automatically scales, I think?
        imageSize = [self.cubeSize*currentGame.cameraZoom,self.cubeSize*currentGame.cameraZoom]
        match self.gamemode:
            case "ufo" | "ship" | "spider":
                tempImage.flip_y = int2bool(-((self.gravity/abs(self.gravity)-1)/2))
            case "wave":
                tempImage.flip_y = int2bool(-((self.gravity/abs(self.gravity)-1)/2)) # flip wave 2
                imageSize[0] *= 0.7
                imageSize[1] *= 0.5
        if self.mini:
            imageSize[0] *= 0.5
            imageSize[1] *= 0.5
        tempImage.angle = (self.rotation-90)%360
        coolRect = pygame.Rect(0,0,imageSize[0],imageSize[1])
        coolRect.center = (self.x - currentGame.cameraX, -self.y + currentGame.cameraY)
        coolRect.center = ((coolRect.centerx-640)*currentGame.cameraZoom+640,(coolRect.centery-360)*currentGame.cameraZoom+360)

        if self.gamemode == "wave":
            self.blitWaveTrailSDL()
        
        tempImage.draw(dstrect=coolRect)
        return
    def updateGamemodeDependentVariables(self,gamemode):
        # basically just update max velocities and gravity values based on gamemode
        # match case time
        match gamemode:
            case "cube":
                self.maxYVel = 100
                self.minYVel = -100
                self.gamemodeGravity = 1
            case "ball" | "spider":
                self.maxYVel = 30
                self.minYVel = -30
                self.gamemodeGravity = 0.7
            case "ufo": # ufo values
                self.maxYVel = 50
                self.minYVel = -15
                self.gamemodeGravity = 0.5
            case "ship":
                self.maxYVel = 18
                self.minYVel = -self.maxYVel * (1.1/1.4) # real math
                self.gamemodeGravity = 0.38
            case "wave":
                self.maxYVel = self.speed
                self.minYVel = -self.speed
                self.gamemodeGravity = 0
        return
    def physicsTick(self): # physicstick
        #for block in blocksInLevel:
            #block.updateHitbox()
        # tick velocity
        currentGamemode = self.gamemode
        self.updateGamemodeDependentVariables(currentGamemode)

        # self.physicsTickInput(currentGamemode)
        
        if Game.velocityUpdate == "pre":
            self.y += self.yVelocity*dMult # DO NOT PUT A DELTA MULTIPLIER ON THIS DO NOT PUT IT ON THERE PLEASE
            self.x += self.speed*dMult
            self.updateHitbox() #update hitbox because ye

        #orb bufferism
        # Also make sure this stays up here, not after the block check because it causes the next orb to buffer
        # Also problem with the next block of code because "self.grounded = False"
        if currentGame.mouseClick and not self.grounded:
            #print("orb buffer enabled")
            #self.orbBuffer = True
            self.clickBuffer = True
        if (not currentGame.mouseHeld) or self.grounded:
            #print("orb buffer disabled roses")
            #self.orbBuffer = False
            self.clickBuffer = False

        floorHitbox = self.floorHitboxRect
        ceilingHitbox = self.ceilingHitboxRect
        if (self.gravity/abs(self.gravity)) == -1:
            floorHitbox = self.ceilingHitboxRect
            ceilingHitbox = self.floorHitboxRect

        theFloorSon = currentGame.floorY
        theCeilingSon = currentGame.ceilingY
        if self.gravity/abs(self.gravity) == -1:
            theFloorSon = currentGame.ceilingY
            theCeilingSon = currentGame.floorY

        if floorHitbox.centery*(self.gravity/abs(self.gravity)) >= -theFloorSon*(self.gravity/abs(self.gravity)):
            self.grounded = True
            self.y += ((floorHitbox.centery+theFloorSon)-self.gravity/abs(self.gravity))
        else:
            self.grounded = False

        if currentGamemode == "ball" or currentGamemode == "ufo" or currentGamemode == "wave" or currentGamemode == "ship":
            if ceilingHitbox.centery*(self.gravity/abs(self.gravity))<= -theCeilingSon*(self.gravity/abs(self.gravity)):
                self.y += ceilingHitbox.centery+theCeilingSon-self.gravity/abs(self.gravity)
                self.yVelocity = 0

        # emulate ground and ceiling rects
        groundRect = pygame.Rect(0,0,g_width,400)
        groundRect.topleft = (self.x-300,-currentGame.floorY)
        ceilingRect = pygame.Rect(0,0,g_width,400)
        ceilingRect.bottomleft = (self.x-300,-currentGame.ceilingY)
        #pygame.draw.rect(display,(0,255,0),groundRect)
        self.updateHitbox()
        # if wave is buggy disable this ONLY FOR WAVE
        if self.blockHurtHitboxRect.colliderect(groundRect) or self.blockHurtHitboxRect.colliderect(ceilingRect):
            self.die()
            if not self.noclip:
                return

        # TODO: make this the sort goodness
        collidableBlocks = []
        for block in currentGame.blocksInLevel:
            if abs(block.x-self.x) < 80*3 and abs(block.y-self.y) < 80*3:
                collidableBlocks.append(block)
        
        for block in collidableBlocks:
            if block.blockHitboxRect != False:
                f = abs(floorHitbox.centery-block.blockHitboxRect.top)
                c = abs(ceilingHitbox.centery-block.blockHitboxRect.bottom)
                if (self.gravity/abs(self.gravity)) == -1:
                    f = abs(floorHitbox.centery-block.blockHitboxRect.bottom)
                    c = abs(ceilingHitbox.centery-block.blockHitboxRect.top)
                isInHitrangeFloor = f < 20+abs(self.yVelocity)
                isInHitrangeCeiling = c < 20+abs(self.yVelocity)
                #if not pygame.Rect(floorHitbox.x,floorHitbox.y,floorHitbox.width,floorHitbox.height).colliderect(block.blockHitboxRect) and abs(self.yVelocity) > 10:
                    #isInHitrange = True
                if floorHitbox.colliderect(block.blockHitboxRect) and isInHitrangeFloor and self.yVelocity*(self.gravity/abs(self.gravity)) <= 0:
                    self.grounded = True
                    exit = False
                    #originalY = self.y
                    while not exit:
                        self.y += (self.gravity/abs(self.gravity))
                        self.updateHitbox()
                        if not floorHitbox.colliderect(block.blockHitboxRect):
                            exit = True
                            self.y -= (self.gravity/abs(self.gravity))
                            self.updateHitbox() # hopefully will counteract the jittering in wave gamemode
                            #if abs(originalY-self.y) > 20:
                                #self.y = originalY
                if currentGamemode == "ball" or currentGamemode == "ufo" or currentGamemode == "wave" or currentGamemode == "ship": # ceiling only hits with ball LIAR
                    if ceilingHitbox.colliderect(block.blockHitboxRect) and isInHitrangeCeiling and self.yVelocity*(self.gravity/abs(self.gravity)) >= 0: # more than zero this time
                        self.yVelocity = 0
                        exit = False
                        while not exit:
                            self.y -= (self.gravity/abs(self.gravity))
                            self.updateHitbox()
                            if not ceilingHitbox.colliderect(block.blockHitboxRect):
                                exit = True
                                self.y += (self.gravity/abs(self.gravity))
                                self.updateHitbox() # hopefully will counteract the jittering in wave gamemode
                if self.blockHurtHitboxRect.colliderect(block.blockHitboxRect):
                    self.die()
                    if not self.noclip:
                        return
            if block.damageHitboxRect != False:
                if self.damageHitboxRect.colliderect(block.damageHitboxRect) == True:
                    self.die()
                    if not self.noclip:
                        return
            if block.specialHitboxRect != False:
                touchingCase = self.specialHitboxRect.colliderect(block.specialHitboxRect)
                orbCase = touchingCase and (currentGame.mouseClick == True or self.clickBuffer == True)
                def disableOrb():
                    #self.orbBuffer = False
                    self.clickBuffer = False
                    currentGame.mouseClick = False
                    self.grounded = False
                    block.specialHitboxRect = False
                    return
                match currentGamemode:
                    case "cube":
                        blueRingForce = 1
                        yellowRingForce = 1
                        pinkRingForce = 1
                        greenRingForce = 1

                        blackRingForce = 1

                        bluePadForce = 1
                        pinkPadForce = 1
                        yellowPadForce = 1
                    case "ball" | "spider":
                        blueRingForce = 0.8
                        yellowRingForce = 0.8
                        pinkRingForce = 0.8
                        greenRingForce = 0.8

                        blackRingForce = 0.8

                        bluePadForce = 0.7
                        pinkPadForce = 0.7
                        yellowPadForce = 0.7
                    case "ufo":
                        blueRingForce = 1.2
                        yellowRingForce = 0.75
                        pinkRingForce = 0.6
                        greenRingForce = 1.2


                        blackRingForce = 1

                        bluePadForce = 1.2
                        pinkPadForce = 0.6
                        yellowPadForce = 0.5
                    case "ship":
                        blueRingForce = 0.7
                        yellowRingForce = 0.7
                        pinkRingForce = 0.7
                        greenRingForce = 0.7


                        blackRingForce = 0.7

                        bluePadForce = 0.7
                        pinkPadForce = 0.7
                        yellowPadForce = 0.7
                    case "wave": # NO MUSIC
                        blueRingForce = 0
                        yellowRingForce = 0
                        pinkRingForce = 0
                        greenRingForce = 0

                        blackRingForce = 0
                        
                        bluePadForce = 0
                        pinkPadForce = 0
                        yellowPadForce = 0
                # fix portal block height shit
                def reseatBounds(size,y):
                    # what does this actually do
                    # first mistake, why are we not modifying the floor Y directly? What makes this special?
                    currentGame.floorY = round((y-40)/80)*80 - (size/2)*80
                    if currentGame.floorY < 0:
                        currentGame.floorY = 0
                    currentGame.ceilingY = currentGame.floorY + size*80
                    return
                match block.blockType:
                    case "blueRing":
                        if orbCase:
                            disableOrb()
                            self.gravity *= -1
                            self.yVelocity = -10*(self.gravity/abs(self.gravity)) * blueRingForce # IMPORTANT: Not sure if this is good
                    case "yellowRing":
                        if orbCase:
                            disableOrb()
                            self.yVelocity = self.jumpForce*(self.gravity/abs(self.gravity)) * yellowRingForce # IMPORTANT: Not sure if this is good
                    case "pinkRing":
                        if orbCase:
                            disableOrb()
                            #17-20 range
                            self.yVelocity = 19*(self.gravity/abs(self.gravity)) * pinkRingForce # IMPORTANT: Not sure if this is good
                    case "blackRing":
                        if orbCase:
                            disableOrb()
                            #idfk
                            self.yVelocity = -30*(self.gravity/abs(self.gravity)) * blackRingForce
                    case "greenRing":
                        if orbCase:
                            disableOrb()
                            self.gravity *= -1
                            self.yVelocity = self.jumpForce*(self.gravity/abs(self.gravity)) * greenRingForce
                    case "portalBall":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.gamemode = "ball"
                            reseatBounds(8,block.y)
                    case "portalUfo":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.gamemode = "ufo"
                            reseatBounds(10,block.y)
                    case "portalWave":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.gamemode = "wave"
                            reseatBounds(10,block.y)
                    case "portalShip":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.gamemode = "ship"
                            reseatBounds(10,block.y)
                    case "portalCube": # no reseat bounds becasuse it's manual here
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.gamemode = "cube"
                            currentGame.floorY = 0
                            currentGame.ceilingY = Game.gridSizeInPixels*500
                    case "portalSpider":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.gamemode = "spider"
                            reseatBounds(10,block.y)
                    case "portalNormalGrav":
                        if touchingCase:
                            block.specialHitboxRect = False
                            if self.gravity/abs(self.gravity) == -1:
                                self.gravity *= -1
                                self.yVelocity *= 0.5
                    case "portalFlippedGrav":
                        if touchingCase:
                            block.specialHitboxRect = False
                            if self.gravity/abs(self.gravity) == 1:
                                self.gravity *= -1
                                self.yVelocity *= 0.5
                    case "portalMini":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.mini = True
                    case "portalBig":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.mini = False
                    # https://gdforum.freeforums.net/thread/55538/easy-speed-maths-numbers-speeds
                    case "speed0":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.speed = (Game.gridSizeInPixels*8.36820083682)/60
                    case "speed1":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.speed = (Game.gridSizeInPixels*10.3761348898)/60
                    case "speed2":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.speed = (Game.gridSizeInPixels*12.9032258065)/60
                    case "speed3":
                        if touchingCase:
                            block.specialHitboxRect = False
                            self.speed = (Game.gridSizeInPixels*15.5945419103)/60
                    case "bluePad":
                        if touchingCase: 
                            block.specialHitboxRect = False
                            self.grounded = False # VERY IMPORTANT
                            # why did I write it like this
                            rot = round(((block.rotation-90)%360)/90)
                            if -self.gravity/abs(self.gravity)+1 == rot or round(rot/2)!=rot/2:
                                self.gravity *= -1
                                self.yVelocity = -10*(self.gravity/abs(self.gravity)) * bluePadForce
                    case "pinkPad":
                        if touchingCase: 
                            block.specialHitboxRect = False
                            self.grounded = False # VERY IMPORTANT
                            # less than self.jumpForce but more than pinkOrb okeee
                            self.yVelocity = 25*(self.gravity/abs(self.gravity)) * pinkPadForce # IMPORTANT: Not sure if this is good
                    case "yellowPad":
                        if touchingCase: 
                            block.specialHitboxRect = False
                            self.grounded = False # VERY IMPORTANT
                            # beats me
                            self.yVelocity = 38*(self.gravity/abs(self.gravity)) * yellowPadForce # IMPORTANT: Not sure if this is good

        
        if not self.grounded: # tick gravity
            self.yVelocity -= self.gravity*self.baseGravity*self.gamemodeGravity*dMult
        else: # if it's grounded set the velocity to be a minimum of 0 (so u dont go in the ground)
            #manual minimum fucking retard
            if self.yVelocity*(self.gravity/abs(self.gravity)) < 0:
                self.yVelocity = 0
        
        match currentGamemode:
            case "cube":
                if not self.grounded:
                    self.rotation += 7*self.gravity*dMult
                else:
                    self.rotation = (round(self.rotation/90)*90)%360
            case "ball":
                self.rotation += 7*(self.speed/((Game.gridSizeInPixels*10.3761348898)/60))*self.gravity*(self.grounded*2-1)*dMult
            case "spider":
                self.rotation = 90
            case "ufo":
                self.rotation = 90 + abs(self.yVelocity)/2
            case "ship":
                bigFatDumb = self.speed/((Game.gridSizeInPixels*10.3761348898)/60)
                self.rotation = 90 - 2.5*self.yVelocity/bigFatDumb
            case "wave":
                #lazycoding 11/22/2026
                if self.yVelocity == 0:
                    sign = 0
                else:
                    sign = (self.yVelocity/abs(self.yVelocity))
                goal = 90-45*sign
                # self.rotation = goal
                bigFatDumb = self.speed/((Game.gridSizeInPixels*10.3761348898)/60)
                self.rotation = lerp(self.rotation,goal,0.9*dMult*bigFatDumb)
            
        # gravity dependent terminal velocity

        if self.yVelocity*(self.gravity/abs(self.gravity)) > self.maxYVel:
            self.yVelocity = self.maxYVel*(self.gravity/abs(self.gravity))
        if self.yVelocity*(self.gravity/abs(self.gravity)) < self.minYVel:
            self.yVelocity = self.minYVel*(self.gravity/abs(self.gravity))

        self.physicsTickInput(currentGamemode)

        if Game.velocityUpdate == "post":
            self.y += self.yVelocity*dMult
            self.x += self.speed*dMult
            self.updateHitbox()
        
        def shitester(): #idk
            if currentGamemode == "wave":
                if self.wavePoints.__len__() == 0:
                    self.wavePoints.append([ [self.x,self.y], [False,False] ]) # False False makes it so that it doesn't work like that blud
                    return
                workingSpan = self.wavePoints[self.wavePoints.__len__()-1]
                ws_start = workingSpan[0]
                ws_end = workingSpan[1]
                if ws_end[0] == False:
                    self.wavePoints[self.wavePoints.__len__()-1][1] = [self.x,self.y] # update span end
                    # safe coding
                    return
                slope1 = round(getSlope(ws_start,ws_end)*1)/1
                slope2 = round(getSlope(ws_end,[self.x,self.y])*1)/1
                if slope1 == slope2:
                    self.wavePoints[self.wavePoints.__len__()-1][1] = [self.x,self.y] # update span end
                    return
                #else:
                    #print(getSlope(ws_start,ws_end))
                    #print(getSlope(ws_start,[self.x,self.y]))

                # okay so if it doesn't match, make a new span
                self.wavePoints.append([ [self.x,self.y], [False,False] ]) # mark old span, say to work on it
            else: #reset wave points cus yeah
                self.wavePoints = []
        
        shitester()
        #print(self.grounded)
        return
    def physicsTickInput(self,currentGamemode): # I'm making this separate because it's important to tick the input at the START of the frame, rather the end!!!
        if currentGame.mouseHeld and self.grounded and currentGamemode == "cube":
            #jump
            self.yVelocity = self.jumpForce*(self.gravity/abs(self.gravity))
            pass

        # ship physics
        if currentGame.mouseHeld and currentGamemode == "ship":
            #jump
            # veladd = 1.5*(self.gravity/abs(self.gravity)) # 1.5 = too low # 1.6 = too high on le 144hz (0.3 grav)
            veladd = 1.7 * (self.gravity/abs(self.gravity))
            # print(dMult)
            self.yVelocity += veladd*dMult
            pass
        
        if currentGame.mouseClick and currentGamemode == "ufo":
            # ufo jump
            self.yVelocity = 15.5*(self.gravity/abs(self.gravity))
            pass

        if (currentGame.mouseClick or self.clickBuffer) and self.grounded and currentGamemode == "ball":
            self.gravity *= -1
            self.yVelocity = -8*(self.gravity/abs(self.gravity))
            self.clickBuffer = False
        
        if (currentGame.mouseClick or self.clickBuffer) and self.grounded and currentGamemode == "spider":
            self.gravity *= -1
            self.yVelocity = 0
            self.clickBuffer = False

            direction = -self.gravity/abs(self.gravity)
            quality = 5
            mover = direction*quality
            I_hit_GOLD = False
            while not I_hit_GOLD:
                self.y += mover
                self.updateHitbox()

                I_hit_LAVA = False

                # ALL THIS CODE IS COPIED
                # IF YOU CHANGE THE OTHER ONE
                # CHANGE THIS TOO
                floorHitbox = self.floorHitboxRect
                ceilingHitbox = self.ceilingHitboxRect
                if (self.gravity/abs(self.gravity)) == -1:
                    floorHitbox = self.ceilingHitboxRect
                    ceilingHitbox = self.floorHitboxRect

                theFloorSon = currentGame.floorY
                theCeilingSon = currentGame.ceilingY
                if self.gravity/abs(self.gravity) == -1:
                    theFloorSon = currentGame.ceilingY
                    theCeilingSon = currentGame.floorY

                if floorHitbox.centery*(self.gravity/abs(self.gravity)) >= -theFloorSon*(self.gravity/abs(self.gravity)):
                    self.grounded = True
                    self.y += ((floorHitbox.centery+theFloorSon)-self.gravity/abs(self.gravity))
                else:
                    self.grounded = False

                # Citation break

                collidableBlocks = []
                for block in currentGame.blocksInLevel:
                    if abs(block.x-self.x) < 80*3 and abs(block.y-self.y) < 80*3:
                        collidableBlocks.append(block)
                
                for block in collidableBlocks:
                    if block.blockHitboxRect != False:
                        f = abs(floorHitbox.centery-block.blockHitboxRect.top)
                        c = abs(ceilingHitbox.centery-block.blockHitboxRect.bottom)
                        if (self.gravity/abs(self.gravity)) == -1:
                            f = abs(floorHitbox.centery-block.blockHitboxRect.bottom)
                            c = abs(ceilingHitbox.centery-block.blockHitboxRect.top)
                        isInHitrangeFloor = f < 20+abs(self.yVelocity)
                        isInHitrangeCeiling = c < 20+abs(self.yVelocity)
                        #if not pygame.Rect(floorHitbox.x,floorHitbox.y,floorHitbox.width,floorHitbox.height).colliderect(block.blockHitboxRect) and abs(self.yVelocity) > 10:
                            #isInHitrange = True
                        if floorHitbox.colliderect(block.blockHitboxRect) and isInHitrangeFloor and self.yVelocity*(self.gravity/abs(self.gravity)) <= 0:
                            self.grounded = True
                            exit = False
                            #originalY = self.y
                            while not exit:
                                self.y += (self.gravity/abs(self.gravity))
                                self.updateHitbox()
                                if not floorHitbox.colliderect(block.blockHitboxRect):
                                    exit = True
                                    self.y -= (self.gravity/abs(self.gravity))
                                    self.updateHitbox() # hopefully will counteract the jittering in wave gamemode
                                    #if abs(originalY-self.y) > 20:
                                        #self.y = originalY
                    if block.damageHitboxRect != False:
                        if self.damageHitboxRect.colliderect(block.damageHitboxRect):
                            I_hit_LAVA = True
                
                if self.grounded or I_hit_LAVA:
                    I_hit_GOLD = True

        if currentGame.mouseHeld and currentGamemode == "wave":
            self.yVelocity = self.speed*(self.gravity/abs(self.gravity)) * (bool2Int(self.mini)+1)
        elif not currentGame.mouseHeld and currentGamemode == "wave":
            self.yVelocity = -self.speed*(self.gravity/abs(self.gravity)) * (bool2Int(self.mini)+1)
        return
    # def jump(): (Like an idiot would...)

class Block():
    def __init__(self,x,y,blocktype,texture,rotation,scale):
        self.x = x
        self.y = y
        ## self.texture = "./blocks/square_01_001.png"
        self.blockType = blocktype
        self.textureStr = texture
        self.textureImage = pygame.image.load(self.textureStr)#.convert_alpha()

        self.textureImageSDL = sdl2.Texture.from_surface(render,self.textureImage) # ONLY ONCE
        # if there is a thingy, then make it all

        self.specialTextureImage = self.getSpecialTextureImage()
        self.specialTextureImageSDL = False
        if self.getSpecialTextureImage(): # sorry
            self.specialTextureImageSDL = sdl2.Texture.from_surface(render,self.specialTextureImage)

        self.scale = scale # multiplier
        self.rotation = rotation
        self.blockSize = Game.gridSizeInPixels*self.scale

        self.blockHitboxRect = False
        self.bhOffsets = [0,0]

        self.damageHitboxRect = False
        self.dhOffsets = [0,0]
        
        self.specialHitboxRect = False
        self.shOffsets = [0,0]

        self.textureOffsets = self.getTextureOffsets()

        self.imageCache = {}

        self.resetHitbox()
        return
    def getTextureOffsets(self,textureString=False):
        # scales should be based on if the block is one grid size long, and multiply for scale and rotation and whatnot
        if not textureString:
            textureString = self.textureStr
        return {
            "spike_02_001.png": [0,22],
            "bump_01_001.png": [0,36],
            "bump_03_001.png": [0,35],
            "gravbump_01_001.png": [0,32]
        }.get(str.split(textureString,"/")[3],[0,0])
    def rotateOffsets(self,offsets=False): #by default it does texture offsets
        if offsets == False:
            offsets = self.textureOffsets
        rotation = (self.rotation-90)%360
        # I'm gonna be so honest I don't even know trigonometry.
        # I just googled this because it was relatively sort of in my knowledge that to rotate a point in degrees trigonometry was involved
        # So yes I larp trig
        return [offsets[0]*math.cos(math.radians(rotation)) - offsets[1]*math.sin(math.radians(rotation)),offsets[0]*math.sin(math.radians(rotation)) + offsets[1]*math.cos(math.radians(rotation))]
    def rotateSize(self,sizeX,sizeY):
        roundedRotation = (round(-(self.rotation - 90)/90)*90)%180
        match roundedRotation:
            case 0:
                return (sizeX,sizeY)
            case 90:
                return (sizeY,sizeX)
    def resetHitbox(self):
        # TODO: Maybe make this better using the dict method from getTextureOffsets?
        self.imageCache = {}
        self.bhOffsets = [0,0]
        self.dhOffsets = [0,0]
        self.shOffsets = [0,0]
        match self.blockType:
            case "fullBlock":
                self.blockHitboxRect = pygame.Rect(0,0,self.blockSize,self.blockSize)
                #self.bhOffsets = [0,0]
            case "fullSpike":
                self.damageHitboxRect = pygame.Rect(0,0,self.blockSize*0.2,self.blockSize*0.4)
                #self.dhOffsets = [0,0]
            case "blueRing" | "yellowRing" | "pinkRing" | "greenRing" | "blackRing":
                self.specialHitboxRect = pygame.Rect(0,0,self.blockSize*1.2,self.blockSize*1.2)
                #self.shOffsets = [0,0]
            case "smallSpike":
                self.damageHitboxRect = pygame.Rect(0,0,self.blockSize*0.3,self.blockSize*0.2)
                self.dhOffsets = [0,20]
            case "portalBall" | "portalCube" | "portalWave" | "portalShip" | "portalUfo" | "portalFlippedGrav" | "portalNormalGrav" | "portalBig" | "portalMini" | "portalSpider":
                self.specialHitboxRect = pygame.Rect(0,0,self.blockSize*0.8,self.blockSize*2.7)
                #self.shOffsets = [0,0]
            # TODO: Make these do things
            case "speed0":
                self.specialHitboxRect = pygame.Rect(0,0,self.blockSize*1.2,self.blockSize*1.5)
                #self.shOffsets = [0,0]
            case "speed1":
                self.specialHitboxRect = pygame.Rect(0,0,self.blockSize*1.2,self.blockSize*2)
                #self.shOffsets = [0,0]
            case "speed2":
                self.specialHitboxRect = pygame.Rect(0,0,self.blockSize*1.8,self.blockSize*2)
                #self.shOffsets = [0,0]
            case "speed3":
                self.specialHitboxRect = pygame.Rect(0,0,self.blockSize*2.1,self.blockSize*2)
            case "yellowPad" | "pinkPad":
                self.specialHitboxRect = pygame.Rect(0,0,self.blockSize*0.9,self.blockSize*0.1)
                self.shOffsets = [0,36]
            case "bluePad":
                self.specialHitboxRect = pygame.Rect(0,0,self.blockSize*0.9,self.blockSize*0.2)
                self.shOffsets = [0,34]
        #self.bhOffsets = self.rotateOffsets(self.bhOffsets)
        #self.dhOffsets = self.rotateOffsets(self.dhOffsets)
        #self.shOffsets = self.rotateOffsets(self.shOffsets)
        #print("resetting hitboxes")
        if self.blockHitboxRect:
            rotX,rotY = self.rotateSize(self.blockHitboxRect.width,self.blockHitboxRect.height)
            self.blockHitboxRect.update((0,0,rotX,rotY))
        if self.damageHitboxRect:
            rotX,rotY = self.rotateSize(self.damageHitboxRect.width,self.damageHitboxRect.height)
            self.damageHitboxRect.update((0,0,rotX,rotY))
        if self.specialHitboxRect:
            rotX,rotY = self.rotateSize(self.specialHitboxRect.width,self.specialHitboxRect.height)
            self.specialHitboxRect.update((0,0,rotX,rotY))
        self.updateHitbox()
    def updateHitbox(self):
        rotBHOffsets,rotDHOffsets,rotSHOffsets = self.rotateOffsets(self.bhOffsets),self.rotateOffsets(self.dhOffsets),self.rotateOffsets(self.shOffsets)
        if self.blockHitboxRect:
            self.blockHitboxRect.center = (self.x+rotBHOffsets[0],-self.y+rotBHOffsets[1])
        if self.damageHitboxRect:
            self.damageHitboxRect.center = (self.x+rotDHOffsets[0],-self.y+rotDHOffsets[1])
        if self.specialHitboxRect:
            self.specialHitboxRect.center = (self.x+rotSHOffsets[0],-self.y+rotSHOffsets[1])
    def getSpecialTextureImage(self):
        if self.textureStr.count("portals") < 1 or self.textureStr.count("speed") > 0:
            return False
        # still returns a surface lol SDL2 cucked
        return pygame.image.load(self.textureStr.replace("front","back"))#.convert_alpha() #performance hell
    def getOnScreen(self):
        return ((currentGame.cameraX+300-self.x)*currentGame.cameraZoom < 80*5 and ((currentGame.cameraX+300)-self.x)*currentGame.cameraZoom > -80*13 and ((currentGame.cameraY-520)-self.y)*currentGame.cameraZoom < 80*4 and ((currentGame.cameraY-520)-self.y)*currentGame.cameraZoom > -80*7)
        # isItActuallyOnScreen = False
        # gridSpacesOnScreen = round(g_width/(80/currentGame.cameraZoom))
        # [Redacted]
        # UPDATE: did not go well

        # -40+round((self.cameraX - (gridPixelsOnScreen/2 - (gridPixelsOnScreen/2)*self.cameraZoom))/80)*80 - self.cameraX
        # use similar logic from the grid drawing

        return isItActuallyOnScreen
    def blitSpecialTextureSDL(self):
        if not self.specialTextureImageSDL:
            return
        if not self.getOnScreen():
            return
        # copy and pasted from other SDL function
        sizeWidth,sizeHeight = (self.specialTextureImageSDL.width * 80/120, self.specialTextureImageSDL.height * 80/120) # unsure
        rectWidth, rectHeight = sizeWidth,sizeHeight # for destination rect

        rectWidth *= self.scale
        rectHeight *= self.scale
        
        rectWidth *= currentGame.cameraZoom
        rectHeight *= currentGame.cameraZoom

        tempImage = sdl2.Image(self.specialTextureImageSDL)

        coolRect = pygame.Rect(0,0,rectWidth,rectHeight)

        rotTexOffsets = self.rotateOffsets(self.textureOffsets)

        coolRect.center = (self.x-currentGame.cameraX + rotTexOffsets[0],-self.y+currentGame.cameraY + rotTexOffsets[1])
        coolRect.center = ((coolRect.centerx-640)*currentGame.cameraZoom+640,(coolRect.centery-360)*currentGame.cameraZoom+360)
        
        tempImage.angle = (self.rotation-90)%360
        tempImage.draw(dstrect=coolRect)
        return
    def blitTextureSDL(self):
        if not self.getOnScreen():
            return
        # this is also separate
        # retarded image cache is eteled, because yes
        sizeWidth,sizeHeight = (self.textureImageSDL.width * 80/120, self.textureImageSDL.height * 80/120) # unsure
        rectWidth, rectHeight = sizeWidth,sizeHeight # for destination rect

        rectWidth *= self.scale
        rectHeight *= self.scale
        
        rectWidth *= currentGame.cameraZoom
        rectHeight *= currentGame.cameraZoom

        tempImage = sdl2.Image(self.textureImageSDL)

        coolRect = pygame.Rect(0,0,rectWidth,rectHeight)

        rotTexOffsets = self.rotateOffsets(self.textureOffsets)

        coolRect.center = (self.x-currentGame.cameraX + rotTexOffsets[0],-self.y+currentGame.cameraY + rotTexOffsets[1])
        coolRect.center = ((coolRect.centerx-640)*currentGame.cameraZoom+640,(coolRect.centery-360)*currentGame.cameraZoom+360)
        
        tempImage.angle = (self.rotation-90)%360
        tempImage.draw(dstrect=coolRect)
        return

# blocksInLevel = sortBlocks()

def lerp(x,y,alpha):
    return x + (y - x)*alpha

def bool2Int(bool):
    if bool:
        return 1
    else:
        return 0

def int2bool(intg):
    if intg == 0:
        return False
    elif intg == 1:
        return True
    return "fuck you"
def getSlope(point1,point2):
    rise = (point2[1]-point1[1])
    run = (point2[0]-point1[0])
    if run == 0:
        return 0
    return rise/run

fps = 240 # game fps
dMult = 1/fps

blockTypeTexture = {
    "fullBlock": "./resources/blocks/square_01_001.png",
    "fullSpike": "./resources/blocks/spike_01_001.png",
    "smallSpike": "./resources/blocks/spike_02_001.png",
    "blueRing": "./resources/blocks/gravring_01_001.png",
    "yellowRing": "./resources/blocks/ring_01_001.png",
    "pinkRing": "./resources/blocks/ring_03_001.png",
    "greenRing": "./resources/blocks/gravJumpRing_01_001.png",
    "blackRing": "./resources/blocks/sus_black.png", # TEMPORARY TEXTURE
    "portalFlippedGrav": "./resources/blocks/portals/portal_02_front_001.png",
    "portalNormalGrav": "./resources/blocks/portals/portal_01_front_001.png",
    "portalBall": "./resources/blocks/portals/portal_07_front_001.png",  #"./resources/blocks/spike_02_001.png", #placeholder
    "portalCube": "./resources/blocks/portals/portal_03_front_001.png",
    "portalWave": "./resources/blocks/portals/portal_13_front_001.png", # automatically, in the blitting, should be a special process to auto-blit the under texture
    "portalUfo": "./resources/blocks/portals/portal_10_front_001.png",  # portalUFO ????
    "portalShip": "./resources/blocks/portals/portal_04_front_001.png",
    "portalSpider": "./resources/blocks/portals/portal_11_front_001.png", # TEMP TEMP TEMP
    "portalMini": "./resources/blocks/portals/portal_09_front_001.png",
    "portalBig": "./resources/blocks/portals/portal_08_front_001.png",
    "speed0": "./resources/blocks/portals/boost_01_001.png",
    "speed1": "./resources/blocks/portals/boost_02_001.png",
    "speed2": "./resources/blocks/portals/boost_03_001.png",
    "speed3": "./resources/blocks/portals/boost_04_001.png",
    "bluePad": "./resources/blocks/gravbump_01_001.png",
    "yellowPad": "./resources/blocks/bump_01_001.png",
    "pinkPad": "./resources/blocks/bump_03_001.png"
}

class EditorBrush(): #for editor
    def __init__(self):
        self.x = 0
        self.y = 0
        self.blockType = "fullBlock"
        self.texture = blockTypeTexture.get(self.blockType)
        self.rotation = 90
        self.scale = 1
        self.mode = "draw"
        self.selectedBlockIndex = 0 #index in blocksInLevel
        self.textureImage = pygame.image.load(self.texture)#.convert_alpha()
        self.textureImageSDL = sdl2.Texture.from_surface(render,self.textureImage)

        # offset shit by the scroll ig
        self.blockboxScrollPos = 0
    def updateTexture(self):
        self.texture = blockTypeTexture.get(self.blockType)
        self.textureImage = pygame.image.load(self.texture)#.convert_alpha()
        self.textureImageSDL = sdl2.Texture.from_surface(render,self.textureImage)
    def updatePosition(self):
        screenCursorX, screenCursorY = pygame.mouse.get_pos()
        screenCursorX = (screenCursorX-640)/currentGame.cameraZoom+640
        screenCursorY = (screenCursorY-360)/currentGame.cameraZoom+360
        #zoomX = (currentGame.cameraX-640)/currentGame.cameraZoom+640
        #zoomY = (currentGame.cameraY-360)/currentGame.cameraZoom+360
        zoomX,zoomY = currentGame.cameraX,currentGame.cameraY
        self.x, self.y = (screenCursorX+zoomX,-screenCursorY+zoomY)
        #self.x, self.y = (self.x-640)/currentGame.cameraZoom+640,(self.y-360)/currentGame.cameraZoom+360
    def cycleBlockType(self,back=False):
        self.blockType = list(blockTypeTexture.keys())[(list(blockTypeTexture.keys()).index(self.blockType)+(((not back)*2)-1))%(list(blockTypeTexture.keys()).__len__())]
        self.texture = blockTypeTexture.get(self.blockType)
        self.updateTexture()
    def zoomScroll(self):
        # print("i'm zooming")
        def normalCase():
            # print('normal case reached.')
            currentGame.cameraZoom += mouseWheel*0.05
            if currentGame.cameraZoom < 0:
                currentGame.cameraZoom = 0.85 # default zoom
            if currentGame.cameraZoom > 2:
                currentGame.cameraZoom = 2 # cap out, because why not.
            return
        # i really don't feel like making ANOTHER thing central
        # like giving it its own function and making it fuck it fuck it I'm tired bitch
        doX,doY = self.x-currentGame.cameraX,-self.y+currentGame.cameraY
        doX = (doX-640)*currentGame.cameraZoom+640
        doY = (doY-360)*currentGame.cameraZoom+360
        collisionRect = pygame.Rect(doX,doY,1,1)
        for buttonStr in currentGame.editorButtons:
            buttonRect = currentGame.editorButtons[buttonStr]
            if collisionRect.colliderect(buttonRect):
                # wait isnt buttonstr the fucking key :facepalm:
                key = list(currentGame.editorButtons.keys())[list(currentGame.editorButtons.values()).index(buttonRect)]
                # idc just copy code
                if key == "blockbox" and self.mode == "draw":
                    # scroll on the blockbox obv

                    # to limit scrolling down, just see if the last item
                    # is the last item in blocktypetexture.
                    # if it is, no scrolling down. if it isn't let them scroll.
                    lebuttons = self.getBlockBoxButtons()
                    killyourself = list(lebuttons.keys())
                    btt_keys = list(blockTypeTexture.keys())
                    last_button_key = killyourself[killyourself.__len__()-1]
                    last_type_key = btt_keys[btt_keys.__len__()-1]

                    if last_button_key == last_type_key: # final list
                        if mouseWheel < 0:
                            return # stop please

                    self.blockboxScrollPos += mouseWheel*10 #ig
                    if self.blockboxScrollPos > 0: # do not let them scroll upwards
                        self.blockboxScrollPos = 0
                    pass
                else:
                    normalCase()
                return # return has to be indented in the if
        for keyskeys in currentGame.dialogBoxes:
            thedialogbox = currentGame.dialogBoxes[keyskeys]
            if collisionRect.colliderect(thedialogbox["rect"]):
                temporary_life = self.getDialogButtons(thedialogbox)
                last_button = list(temporary_life.keys())[temporary_life.__len__()-1]
                last_option = thedialogbox["options"][thedialogbox["options"].__len__()-1]
                if last_button == last_option:
                    if mouseWheel < 0:
                        return
                thedialogbox["scroll"] += mouseWheel*10 #ig
                if thedialogbox["scroll"] > 0: # do not let them scroll upwards
                    thedialogbox["scroll"] = 0
                return
        normalCase()
        return
    def tickDialogBoxes(self):
        # this will just check if the dialog boxes are resolved and do their according things
        # blocksToBlit = [block for block in self.blocksInLevel if block.getOnScreen() == True]
        todelete = []
        for key in currentGame.dialogBoxes:
            value = currentGame.dialogBoxes[key]
            if value == None: #safeguard
                continue
            if value["chosen"] == False:
                continue # not resolved yet

            # it is resolved

            trueChosen = value["options"][value["chosen"]] # chosen is an index
            match key:
                case "song":
                    # no case break fuck u
                    if trueChosen != "cancel":
                        currentGame.songName = trueChosen
                        currentGame.reloadSong()
                case "load":
                    if trueChosen != "cancel":
                        currentGame.blocksInLevel = DataSave.load(trueChosen)
            
            # finally, remove it from dialogBoxes
            # currentGame.dialogBoxes[key] = None # idk if this removes it
            todelete.append(key) # this removes it
            # yo wtf is the del keyword that shit is killing me
            # that exists?!?!
        for deletekey in todelete:
            del currentGame.dialogBoxes[key]
        return
    def getDialogButtons(self,dialogBox):
        # return each rectangles position
        # it works like the other guys do
        rectangles = {}

        bigRect = dialogBox["rect"]

        scrollPos = dialogBox["scroll"]

        outerPadding = 10
        innerPadding = outerPadding

        topLeftBounds = (bigRect.left+outerPadding,bigRect.top+outerPadding)
        bottomRightBounds = (bigRect.right-outerPadding,bigRect.bottom-outerPadding)

        buttonWidth = bottomRightBounds[0]-topLeftBounds[0]

        # pen_pos = (0,0)
        # ditching pen pos in favor for pen y because that's more concise and useful than a retarded x position

        # however i'd have to fix it if I were going to make a grid option

        buttonHeight = 40 #arbitrary sorry

        # negative scroll = down
        # positive scroll = up

        advance_y = buttonHeight + innerPadding

        topLeftBounds = (topLeftBounds[0], topLeftBounds[1] + advance_y)

        pen_y = topLeftBounds[1]

        pen_y += scrollPos

        pen_y -= advance_y # devance!!!

        # pen_y += advance_y # revance!!! (Because header)

        # hamburger menu, so only advance by y position
        for option in dialogBox["options"]:
            pen_y += advance_y
            if pen_y+buttonHeight > bottomRightBounds[1] or pen_y < topLeftBounds[1]: # outside of bounds
                continue # do not make
            # make pwease!
            addRect = pygame.Rect(0,0,buttonWidth,buttonHeight)
            addRect.top = pen_y
            addRect.left = topLeftBounds[0]
            # add rect to the dictionary
            rectangles[option] = addRect
        return rectangles
    def paint(self):
        #collisionRect = pygame.Rect(self.x-currentGame.cameraX,-self.y+currentGame.cameraY,1,1)
        doX,doY = self.x-currentGame.cameraX,-self.y+currentGame.cameraY
        doX = (doX-640)*currentGame.cameraZoom+640
        doY = (doY-360)*currentGame.cameraZoom+360
        collisionRect = pygame.Rect(doX,doY,1,1)
        for buttonStr in currentGame.editorButtons:
            buttonRect = currentGame.editorButtons[buttonStr]
            if collisionRect.colliderect(buttonRect):
                key = list(currentGame.editorButtons.keys())[list(currentGame.editorButtons.values()).index(buttonRect)]
                #print(key)
                match key:
                    case "buildButtonRect":
                        self.mode = "draw"
                    case "editButtonRect":
                        self.mode = "edit"
                    case "deselect":
                        self.selectedBlockIndex = -1
                    case "save": # this one is gud
                        currentGame.resetLevel()
                        DataSave.save(currentGame.blocksInLevel)
                    case "load":
                        windowsPathList = list(pathlib.Path("./data/").iterdir())
                        dummy_thicc = 400
                        dummy_tall = 600
                        gayRect = pygame.Rect(0,0,dummy_thicc,dummy_tall)
                        gayRect.centery = g_height/2
                        gayRect.left = 40 # padding
                        currentGame.dialogBoxes["load"] = {
                            "rect": gayRect,
                            # i lowkey asked ai for help on this oneliner but I'll remember
                            "options": [lefile.name.removesuffix(".txt") for lefile in windowsPathList],
                            "chosen": False, # default
                            "header": "Load Level",
                            "scroll": 0
                        }
                    case "song":
                        # copied and pasted truly
                        windowsPathList = list(pathlib.Path("./resources/music").iterdir())
                        dummy_thicc = 400
                        dummy_tall = 600
                        gayRect = pygame.Rect(0,0,dummy_thicc,dummy_tall)
                        gayRect.centery = g_height/2
                        gayRect.left = 40 # padding
                        currentGame.dialogBoxes["song"] = {
                            "rect": gayRect,
                            # i lowkey asked ai for help on this oneliner but I'll remember
                            "options": [sparta.name.removesuffix(".ogg") for sparta in windowsPathList],
                            "chosen": False, # default
                            "header": "Change Song",
                            "scroll": 0
                        }
                    case "diddy": # to stop it from crying
                        """
                        case "load":
                            windowsPathList = list(pathlib.Path("./data/").iterdir())
                            for windowsPath in windowsPathList:
                                print(str(windowsPathList.index(windowsPath)+1) + ": " + windowsPath.name)
                            letmego = False
                            while not letmego:
                                try:
                                    inputted = input('Select level (Type a number) Type "cancel" to cancel: ')
                                    if inputted == "cancel":
                                        letmego = True
                                        break #?
                                    index = int(inputted)-1
                                    if index < 0:
                                        int("not a number lmao") # throwing an error on purpose lmao
                                    letmego = True
                                    currentGame.blocksInLevel = DataSave.load(windowsPathList[index].name.removesuffix(".txt"))
                                except ValueError:
                                    print("Invalid Input")
                            #currentGame.blocksInLevel = DataSave.load(windowsPathList[index].name.removesuffix(".txt"))
                        case "song": # clone lmao
                            windowsPathList = list(pathlib.Path("./resources/music/").iterdir())
                            for windowsPath in windowsPathList:
                                print(str(windowsPathList.index(windowsPath)+1) + ": " + windowsPath.name)
                            letmego = False
                            while not letmego:
                                try:
                                    inputted = input('Select song (Type a number) Type "cancel" to cancel: ')
                                    if inputted == "cancel":
                                        letmego = True
                                        break
                                    index = int(inputted)-1
                                    if index < 0:
                                        int("not a number lmao") # throwing an error on purpose lmao
                                    letmego = True
                                    currentGame.songName = windowsPathList[index].name.removesuffix(".ogg")
                                    currentGame.reloadSong()
                                except ValueError:
                                    print("Invalid Input")
                        """
                    case "fps": # cloned LMFAO 2
                        global fps
                        letmego = False
                        while not letmego:
                            try:
                                print("Set Maximum FPS / Tickrate (FPS = Tickrate)")
                                print ("The default value for this number is 240")
                                inputted = input('Enter a number: ')
                                if inputted == "cancel":
                                    letmego = True
                                    break
                                fps = int(inputted) # this throws an error
                                letmego = True
                            except ValueError:
                                print("Invalid Input, please try again.\n")
                    case "noclip":
                        currentGame.player1.noclip = not currentGame.player1.noclip
                    case "zoomout":
                        currentGame.cameraZoom -= 0.05
                        if currentGame.cameraZoom < 0:
                            currentGame.cameraZoom = 0.85 # default zoom
                    case "zoomin":
                        currentGame.cameraZoom += 0.05
                        if currentGame.cameraZoom > 2:
                            currentGame.cameraZoom = 2 # cap out, because why not.
                    case "blockbox": # gonna get real messy, more loops out the wazoo.
                        if self.mode != "draw":
                            return # idk how to break out of switch case
                        collideDeez = self.getBlockBoxButtons() # see!?!?! Importante!!!
                        for key in collideDeez:
                            value = collideDeez[key]
                            if collisionRect.colliderect(value): # ladies and gentlemen we got him
                                self.blockType = key # set blocktype to key
                                # couldn't find the fucking texture function solly
                                self.cycleBlockType(False)
                                self.cycleBlockType(True)
                                break # break out of le loop cus yeah
                return
        for dialogClassJavascript in currentGame.dialogBoxes:
            dialogBoxGuy = currentGame.dialogBoxes[dialogClassJavascript]
            dialogRect = dialogBoxGuy["rect"]
            if collisionRect.colliderect(dialogRect):
                favoritebuttons = self.getDialogButtons(dialogBoxGuy)
                for namelebutton in favoritebuttons:
                    buttonbutton = favoritebuttons[namelebutton]
                    if collisionRect.colliderect(buttonbutton):
                        # CULPRIT
                        opcions = dialogBoxGuy["options"]
                        dialogBoxGuy["chosen"] = opcions.index(namelebutton)
                        return
                return # safe
        if not currentGame.editorModeSeized:
            match self.mode:
                case "draw":
                    self.placeBlock()
                case "edit":
                    self.selectBlock()
    def selectBlock(self):
        collisionRect = pygame.Rect(self.x-currentGame.cameraX,-self.y+currentGame.cameraY,1,1)
        for block in currentGame.blocksInLevel:
            if currentGame.blocksInLevel.index(block) == currentGame.blocksInLevel[self.selectedBlockIndex]:
                continue
            newRect = pygame.Rect(0,0,80,80)
            newRect.center = (block.x-currentGame.cameraX,-block.y+currentGame.cameraY)
            if collisionRect.colliderect(newRect):
                self.selectedBlockIndex = currentGame.blocksInLevel.index(block)
                break
    def blitSelectedBlockSDL(self):
        if self.selectedBlockIndex == -1:
            return
        if self.selectedBlockIndex > currentGame.blocksInLevel.__len__()-1:
            self.selectedBlockIndex = -1
            return
        selectedBlock = currentGame.blocksInLevel[self.selectedBlockIndex]
        textureWidth,textureHeight = (selectedBlock.textureImage.get_width()*80/120).__int__(),(selectedBlock.textureImage.get_height()*80/120).__int__()
        textureWidth,textureHeight = Block.rotateSize(selectedBlock,textureWidth,textureHeight)[0],Block.rotateSize(selectedBlock,textureWidth,textureHeight)[1]
        
        textureWidth *= currentGame.cameraZoom
        textureHeight *= currentGame.cameraZoom

        offsetsX,offsetsY = selectedBlock.rotateOffsets(selectedBlock.getTextureOffsets())

        screenX = selectedBlock.x-currentGame.cameraX+offsetsX
        screenY = -selectedBlock.y+currentGame.cameraY+offsetsY
        screenX = (screenX-640)*currentGame.cameraZoom+640
        screenY = (screenY-360)*currentGame.cameraZoom+360

        render.draw_color = (255,255,255,128)
        render.fill_rect((screenX-textureWidth/2,screenY-textureHeight/2,textureWidth,textureHeight))
        return
    def placeBlock(self):
        newBlock = Block(round(self.x/80)*80,round((self.y-40)/80)*80+40,self.blockType,self.texture,self.rotation,self.scale)
        currentGame.blocksInLevel.append(newBlock)
        self.selectedBlockIndex = currentGame.blocksInLevel.index(newBlock)
    def editSelectedObject(self,xPos=0,yPos=0,rotation=0,scale=0):
        if self.selectedBlockIndex == -1:
            return
        block = currentGame.blocksInLevel[self.selectedBlockIndex]
        block.x += xPos
        block.y += yPos
        block.rotation += rotation
        block.rotation %= 360
        block.scale += scale
        block.resetHitbox()
        return
    def cloneSelectedObject(self):
        if self.selectedBlockIndex == -1:
            return
        block = currentGame.blocksInLevel[self.selectedBlockIndex]
        clonedBlock = Block(block.x,block.y,block.blockType,block.textureStr,block.rotation,block.scale)
        clonedBlock.resetHitbox()
        currentGame.blocksInLevel.append(clonedBlock)
        self.selectedBlockIndex = currentGame.blocksInLevel.index(clonedBlock)
        return
    def getBlockBoxButtons(self):
        # this is basically to standardize the creating
        # of the retarded blockbox buttons
        # most of the code here is just copied from
        # the original code that I wrote for drawing
        # the blocks, because that just uses rects
        # as well

        # we will return a list of rects
        # instead of drawing the rects we return them
        # the draw function will use this function
        # because it just returns the rects it needs to draw

        # however, the draw function will still do the
        # drawing of the textures itself
        # slavic women will rule another day

        # rest of code is just copied because im a pos
        # any important comments are kept
        
        key_pair_rectangles_friend = {}

        blockbox_rect = currentGame.editorButtons["blockbox"]

        draw_padding = 10
        draw_topleft = (blockbox_rect.left+draw_padding,blockbox_rect.top+draw_padding)
        draw_bottomright = (blockbox_rect.right-draw_padding,blockbox_rect.bottom-draw_padding)

        button_size = 50 # abritrary

        pen_pos = draw_topleft # you'll get it

        per_row = 10 # arb
        # columns will be decided diddy-wise.
        
        adv_pen_by = (draw_bottomright[0] - draw_topleft[0])/(per_row-1)
        if adv_pen_by < button_size+draw_padding:
            adv_pen_by = button_size+draw_padding

        # devance first
        pen_pos = (pen_pos[0] - adv_pen_by, pen_pos[1])

        # devance scroll position
        pen_pos = (pen_pos[0], pen_pos[1] + self.blockboxScrollPos)

        # lmfao blockTypeTexture is the only list of all blocks
        for key in blockTypeTexture:
            # render.draw_color = (255,0,0,255) # red
            # render does not need change
            
            weMakeMusic = pygame.Rect(0,0,button_size,button_size)

            # advance pen position
            pen_pos = (pen_pos[0] + adv_pen_by, pen_pos[1])

            if pen_pos[0]+button_size > draw_bottomright[0]: # button's right corner is over bounds
                pen_pos = (draw_topleft[0], pen_pos[1])
                pen_pos = (pen_pos[0],pen_pos[1] + button_size + draw_padding) # use draw padding for buttons ig?
            if pen_pos[1]+button_size > draw_bottomright[1] or pen_pos[1] < draw_topleft[1]: # button is now over bottom bounds OR OVER TOP BOUNDS SCROLLBUBBY
                # break # stop the loop, because we can't draw any more
                # we want to continue because even though these will not be added
                # to the rects, the pen will act as if it were actually drawing it
                continue

            weMakeMusic.topleft = pen_pos
            #render.fill_rect(weMakeMusic)
            # do not render bitch

            key_pair_rectangles_friend[key] = weMakeMusic # add the rectangle to the list to return

        # yay!!! it's done!!!!
        return key_pair_rectangles_friend
    def blitBrushSDL(self):
        if self.mode == "edit":
            return
        sizeWidth,sizeHeight = (self.textureImageSDL.width * 80/120,self.textureImageSDL.height * 80/120) # convert uhd
        tempImage = sdl2.Image(self.textureImageSDL)
        tempImage.angle = (self.rotation-90)%360
        coolRect = pygame.Rect(0,0,sizeWidth*self.scale * currentGame.cameraZoom,sizeHeight*self.scale * currentGame.cameraZoom)
        # I forget what this actually does \|/
        rotTexOffsets = Block.rotateOffsets(self,Block.getTextureOffsets(self,self.texture))
        coolRect.topleft = (self.x-currentGame.cameraX + rotTexOffsets[0], -self.y + currentGame.cameraY + rotTexOffsets[1])
        # maybe fix, left is a coordinate and not a single thing. what the flunk!
        coolRect.topleft = ((coolRect.left-640)*currentGame.cameraZoom+640,(coolRect.top-360)*currentGame.cameraZoom+360)
        coolRect.topleft = (coolRect.left+5,coolRect.top+5) # re-offset it, idk what caused it but it looks weird completely on the cursor.
        tempImage.draw(dstrect=coolRect)
        return
    def erase(self): #no point
        collisionRect = pygame.Rect(self.x-currentGame.cameraX,-self.y+currentGame.cameraY,1,1)
        for block in currentGame.blocksInLevel:
            newRect = pygame.Rect(0,0,80,80)
            newRect.center = (block.x-currentGame.cameraX,-block.y+currentGame.cameraY)
            if collisionRect.colliderect(newRect):
                currentSelectedBlock = "not a block lmao"
                if self.selectedBlockIndex > -1:
                    currentSelectedBlock = currentGame.blocksInLevel[self.selectedBlockIndex]
                currentGame.blocksInLevel.remove(block)
                if block != currentSelectedBlock and self.selectedBlockIndex > -1:
                    self.selectedBlockIndex = currentGame.blocksInLevel.index(currentSelectedBlock)
                else:
                    self.selectedBlockIndex = -1
                break

class DataSave(): # just to organize things cus they have to be here anyway
    #self.x = x
    #self.y = y
    #self.blockType = blocktype
    #self.rotation = rotation
    #self.scale = scale
    seperators = ["#","|","\\"] # first one is the highest level, for seperating blocks. second is for seperating data in blocks, third would be for seperating data in block's custom data
    def __init__(self):
        pass
    def save(blocksInLevel):
        saveString = "" #literally save ts blud
        # first save song
        saveString += "level" + DataSave.seperators[1]
        saveString += currentGame.songName + DataSave.seperators[1] + DataSave.seperators[0]
        for block in blocksInLevel:
            blockString = ""
            # Bro screw python 3.14
            blockString += str(block.x) + DataSave.seperators[1]
            blockString += str(block.y) + DataSave.seperators[1]
            blockString += str(block.blockType) + DataSave.seperators[1]
            blockString += str(block.rotation) + DataSave.seperators[1]
            blockString += str(block.scale) + DataSave.seperators[1]
            saveString += str(blockString) + DataSave.seperators[0]
        filename = str(datetime.datetime.now()).replace(" ","_").replace(":","-").replace(".","_")
        with open("./data/" + filename + ".txt","w") as file:
            file.write(saveString)
            file.close()
        return
    def load(levelName):
        # safety
        if levelName.count(".txt") == 0:
            levelName += ".txt"
        loadString = ""
        with open("./data/" + levelName,"r") as file: #even more safety
            loadString = file.read()
            file.close()
        blocks = loadString.split("#")
        blocks.remove("")
        levelArray = []
        for blockString in blocks:
            blockArray = blockString.split("|")
            if blockArray[0] == "level":
                currentGame.songName = blockArray[1]
                currentGame.reloadSong()
                continue
            #print(blockArray)
            levelArray.append(Block(float(blockArray[0]),float(blockArray[1]),blockArray[2],blockTypeTexture[blockArray[2]],float(blockArray[3]),float(blockArray[4])))
        return levelArray
# get ready bro
# Re-ordered the functions to be aligned with old versions's functions.
class Game(): 
    # static variables
    gridSizeInPixels = 80
    velocityUpdate = "pre"
    def __init__(self): # changable variables
        self.cameraX = 0
        self.cameraY = 0
        self.cameraZoom = 0.85
        self.blocksInLevel = []
        #self.players = [] # player1 = Player()
        self.player1 = Player()
        self.floorY = 0
        self.ceilingY = Game.gridSizeInPixels*500
        self.mouseClick = False
        self.mouseHeld = False

        self.currentBrush = EditorBrush()
        self.showHitboxes = True
        self.editorMode = True

        # this is for dialogue boxes
        self.editorModeSeized = False

        # because SDL can't render text, pygame has to do it and 
        # converting the surface every frame is taxing, so having
        # the textures stored in a cache is easier
        # might also make a fontsheet at some point
        # and DEPRECATE THIS!!! HAHAHA
        self.sdlTextureCache = {

        }
        
        # why the fuck was I setting them twice? Also this one is wrong anyway
        """
        self.editorButtons = {
            "buildButtonRect": pygame.Rect(0,0,200,50),
            "editButtonRect": pygame.Rect(0,0,200,50),
            "deselect": pygame.Rect(0,0,200,50),
            "save": pygame.Rect(0,0,200,50),
            "load": pygame.Rect(0,0,200,50),
            "song": pygame.Rect(0,0,200,50),
            "fps": pygame.Rect(0,0,200,50),
            "noclip": pygame.Rect(0,0,200,50)
        }
        """
        # new button style (3 main ones are bigger, the other misc ones are smaller)
        self.editorButtons = {
            "buildButtonRect": pygame.Rect(0,0,200,50),
            "editButtonRect": pygame.Rect(0,0,200,50),
            "deselect": pygame.Rect(0,0,200,50),

            "zoomout": pygame.Rect(0,0,50,50),
            "zoomin": pygame.Rect(0,0,50,50),

            "save": pygame.Rect(0,0,200,30),
            "load": pygame.Rect(0,0,200,30),
            "song": pygame.Rect(0,0,200,30),
            "fps": pygame.Rect(0,0,200,30),
            "noclip": pygame.Rect(0,0,200,30),

            "blockbox": pygame.Rect(0,0,600,280)
        }

        # i wanna make dialogeuj9eoiruw boxes
        # but I have no clue how to
        # if I can do a separate window then I'm DOWN!
        #self.dialogWindows = {
        #    # [ window, renderer ], # this is the format blud
        #}

        # we're doing boxes
        # can we do a basic hamburger menu
        self.formatTestes = {
            "goodguyoption": { # name them
                "rect": pygame.Rect(0,0,400,600), # idk this aint even real
                "options": ["one","two","free"], # strings
                "chosen": False # string or index of options, if none has been chosen it will be FALSE
            }
        }
        # rectangles just like editorButtons
        self.dialogBoxes = {

        }

        # create blocks 1-10, im a pos
        """
        block_buttons = 10
        for i in range(block_buttons):
            # we have to make 10 blocks, so divide the positions of width by 10
            button_size = 100
            button_padding = 40 # like other buttons
            working_width = g_width - button_padding*2 # remove button padding on both sides

            one_slice = working_width/(block_buttons-1)

            to_add = one_slice-button_size/(block_buttons-1) # we're going by bottom left corner

            rect = pygame.Rect(0,0,button_size,button_size)
            rect.bottomleft = (button_padding+i*to_add,g_height-button_padding)
            # it's block 0-9 ig
            self.editorButtons["block" + str(i)] = rect
        """

        # i have an even better idea fuck you

        self.editorButtons["buildButtonRect"].topright = (g_width-40,40)
        self.editorButtons["editButtonRect"].topright = (g_width-40,40 + self.editorButtons["buildButtonRect"].height*1.1)
        self.editorButtons["deselect"].topright = (g_width-40,40 + self.editorButtons["buildButtonRect"].height*1.1*2)

        self.editorButtons["zoomout"].topleft = (self.editorButtons["buildButtonRect"].left,40 + self.editorButtons["buildButtonRect"].height*1.1*3)
        self.editorButtons["zoomin"].topright = (g_width-40, 40 + self.editorButtons["buildButtonRect"].height*1.1*3)

        self.editorButtons["save"].topright = (g_width-40,self.editorButtons["zoomin"].y + self.editorButtons["zoomin"].height*1.1)
        self.editorButtons["load"].topright = (g_width-40,self.editorButtons["save"].y + self.editorButtons["save"].height*1.1*1)
        self.editorButtons["song"].topright = (g_width-40,self.editorButtons["save"].y  + self.editorButtons["save"].height*1.1*2)
        self.editorButtons["fps"].topright = (g_width-40,self.editorButtons["save"].y + self.editorButtons["save"].height*1.1*3)
        self.editorButtons["noclip"].topright = (g_width-40,self.editorButtons["save"].y + self.editorButtons["save"].height*1.1*4)

        # haha
        self.editorButtons["blockbox"].top = self.editorButtons["buildButtonRect"].top
        self.editorButtons["blockbox"].right = self.editorButtons["buildButtonRect"].left - 40

        # TODO: Make it so none is not just a blank ogg
        # Or not, we don't care
        # [as]
        self.songName = "none" # so basically I need silence
        # self.songName = "hero-pump-it-hardtekk" # forcing .ogg
        # it's because mp3s have issues with rewinding and checking their position (read this: https://www.pygame.org/docs/ref/music.html#pygame.mixer.music.set_pos)
        # and I don't want to deal with that. So songs are forced ogg. (Oga -> ogg works as long as it's vorbis)
        self.mixer = pygame.mixer
        self.mixer.init()
        self.song = self.mixer.music
        self.reloadSong()
        return
    def reloadSong(self): # so i can do that
        self.song.unload()
        self.song.load("./resources/music/" + self.songName + ".ogg") #only use ogg files
        self.song.rewind()
    def resetLevel(self):
        self.floorY = 0
        self.ceilingY = Game.gridSizeInPixels*500
        self.song.stop()
        self.song.rewind()
        self.player1.wavePoints = []
        for block in self.blocksInLevel:
            block.resetHitbox()
        return
    def sortBlocks(self):
        blocksClone = self.blocksInLevel.copy()
        sortedList = []
        
        done = False
        while not done:
            if blocksClone.__len__() == 0:
                done = True
            lowest = False
            for block in blocksClone:
                if not lowest:
                    lowest = block
                    continue
                if block.x < lowest.x:
                    lowest = block
            if lowest:
                sortedList.append(lowest)
                blocksClone.remove(lowest)
        return sortedList
    def perFrameUpdate(self):
        self.player1.physicsTick()
    def updateCameraNEW(self):
        # rewrite because it's really shitty the old one
        camOffset = -350
        camOffset *= (g_width/1280)
        self.cameraX = self.player1.x + camOffset 
        if self.editorMode: # just normally lerp the camera
            self.cameraY = lerp(self.cameraY,self.player1.y + g_height - 200,0.3*dMult)
            return # and then return
        # so if the ceiling and the floor are both in view
        if abs(self.ceilingY - self.floorY) < g_height:
            goal = (self.floorY+self.ceilingY)/2 + g_height/2
            self.cameraY = lerp(self.cameraY,goal,0.3*dMult)
            return
        # okay so if they're not, then just try to keep the player in view.
        yPosOnScreen = -self.player1.y+self.cameraY
        # i js realized zooming has to be fixed too what the FUCKKKK
        leniency = 300
        leniency *= self.cameraZoom
        if (yPosOnScreen < leniency): # keep it simple
            goal = self.cameraY + ((leniency-yPosOnScreen))*dMult # bro what
            goal = self.cameraY + (leniency-yPosOnScreen) # how high is it upwards
            self.cameraY = lerp(self.cameraY,goal,0.3*dMult)
        if (yPosOnScreen > g_height-leniency):
            goal = self.cameraY - (leniency-(g_height-yPosOnScreen))
            self.cameraY = lerp(self.cameraY,goal,0.3*dMult)
        return
    def updateCamera(self):
        return self.updateCameraNEW()
        camOffset = -350 # 300 (it's not 300)
        camOffset *= (g_width/1280) # new width over old width
        self.cameraX = self.player1.x + camOffset 
        if not self.editorMode:
            if abs(self.ceilingY - self.floorY) < 1280: # this 1280 is lit just normlar
                # self.cameraY = lerp(self.cameraY,(self.floorY+self.ceilingY)/2+720/2,0.3*dMult)
                self.cameraY = lerp(self.cameraY,(self.floorY+self.ceilingY)/2 + g_height/2,0.3*dMult)
                return
            yPosOnScreen = abs(-self.player1.y+self.cameraY)
            if (yPosOnScreen<200):
                target = self.cameraY + ((200-yPosOnScreen))*dMult
                self.cameraY = lerp(self.cameraY,target,0.3*dMult)
            # (-self.player1.y+self.cameraY>720-200)
            if (-self.player1.y+self.cameraY>g_height-200):
                target = self.cameraY - ((-self.player1.y+self.cameraY-520))*dMult
                self.cameraY = lerp(self.cameraY,target,0.3*dMult)
            return
        # self.cameraY = lerp(self.cameraY,self.player1.y + 720 - 200,0.3*dMult)
        self.cameraY = lerp(self.cameraY,self.player1.y + g_height - 200,0.3*dMult)
        return
    def drawHitboxesSDL(self): # holy fuck
        # no transparent rect function, thats stupid
        # nvm
        def drawTransparentRect(rect,color):
            newRect = pygame.Rect(0,0,rect.width*self.cameraZoom,rect.height*self.cameraZoom)
            newRect.center = (rect.center[0]-self.cameraX,rect.center[1]+self.cameraY)
            newRect.center = (newRect.centerx-640)*self.cameraZoom+640,(newRect.centery-360)*self.cameraZoom+360

            render.draw_color = color
            render.fill_rect(newRect)
        for block in self.blocksInLevel:
            if not block.getOnScreen():
                continue # finally, performance!
            if block.blockHitboxRect:
                drawTransparentRect(block.blockHitboxRect,(255,255,0,128))
            if block.damageHitboxRect:
                drawTransparentRect(block.damageHitboxRect,(255,0,0,128))
            if block.specialHitboxRect:
                drawTransparentRect(block.specialHitboxRect,(0,255,0,128))

        # draw player hitboxes
        drawTransparentRect(self.player1.damageHitboxRect,(255,0,0,128))
        drawTransparentRect(self.player1.ceilingHitboxRect,(0,255,0,128))
        drawTransparentRect(self.player1.floorHitboxRect,(0,255,0,128))
        drawTransparentRect(self.player1.blockHurtHitboxRect,(0,0,255,128))
        return
    def drawGroundSDL(self):
        #draw ground
        groundRect = pygame.Rect(0,0,g_width,400)
        groundRect.topleft = (0,-self.floorY+self.cameraY)
        # (groundRect.left-640)*self.cameraZoom+640
        groundRect.topleft = (groundRect.left,(groundRect.top-360)*self.cameraZoom+360)
        # pygame.draw.rect(display,(255,0,0),groundRect)
        render.draw_color = (255,0,0,255)
        render.fill_rect(groundRect)

        # and ceiling
        ceilingRect = pygame.Rect(0,0,g_width,400)
        ceilingRect.bottomleft = (0,-self.ceilingY+self.cameraY)
        ceilingRect.bottomleft = (ceilingRect.left,(ceilingRect.bottom-360)*self.cameraZoom+360)
        # pygame.draw.rect(display,(255,0,0),ceilingRect)
        render.draw_color = (255,0,0,255)
        render.fill_rect(ceilingRect)
        return
    def drawLogoSDL(self):
        def renderBoldFontHackjob(string,x,y,size=28):
            # FIX THIS BAD SHIT LATER!!! PLEASE!!!
            font = pygame.font.Font("./resources/fonts/MSGOTHIC.TTC",size)
            logoStr = string
            surface = font.render(logoStr,True,(255,255,255))
            surface2 = font.render(logoStr,True,(0,0,0))

            whiteTex = sdl2.Texture.from_surface(render,surface)
            blackTex = sdl2.Texture.from_surface(render,surface2)
            
            # pseudo_niichanErect = (0,0,whiteTex.width,whiteTex.height) # white power /sarcastic
            
            """offsetX = -abs(surface.get_width()-surface2.get_width())
            offsetX = -2
            offsetY = -abs(surface.get_height()-surface2.get_height())
            offsetY = 0"""
            offsets = [(-1,-1),(1,1),(-1,1),(1,-1)]
            for offset in offsets:
                whiteTex.draw(dstrect=(x+offset[0],y+offset[1]))
            blackTex.draw(dstrect=(x,y))
        renderBoldFontHackjob("PyDash made by rschoolu (Running SDL2)",0,0)
        renderBoldFontHackjob("FPS: " + str(round(60/dMult)) + "/" + str(fps),0,30)
        return
    def drawDisplay(self):
        # previous order: blit blocks, blit ground, blit icon, blit ui
        # new order: blit undersideblocks like portals, blit icon, blit blocks, blit ground, blit ui
        
        # Blit deco blocks and underside of blocks
        # blocksToBlit = self.blocksInLevel.copy() # Very important to copy
        # also very performance shitty...

        blocksToBlit = [block for block in self.blocksInLevel if block.getOnScreen() == True]

        for block in blocksToBlit:
            #block.blitSpecialTexture()
            block.blitSpecialTextureSDL()
            # TODO: Make up a way to tell if a block is deco. having it in blocktype is weird
            if block.blockType.count("deco") < 1 and not (block.textureStr.lower().count("ring") > 0 or block.textureStr.count("boost") > 0):
                continue # Press start reference
            #block.blitTexture()
            block.blitTextureSDL()
            # blocksToBlit.remove(block)

        # blit icon
        #self.player1.blitIcon()
        self.player1.blitIconSDL()

        blocksToBlit = [block for block in blocksToBlit if (block.blockType.count("deco") < 1 and not (block.textureStr.lower().count("ring") > 0 or block.textureStr.count("boost") > 0)) == True]

        # finally blit those unblitted blocks
        for block in blocksToBlit:
            #block.blitTexture()
            block.blitTextureSDL()
            blocksToBlit[blocksToBlit.index(block)] = "noBlit"
        
        if self.showHitboxes:
            #self.drawHitboxes()
            self.drawHitboxesSDL()

        # moved into separate function for clarity and continuity
        #self.drawGround()
        self.drawGroundSDL()

        # same thing with logo render

        #self.drawLogo()
        self.drawLogoSDL()

        #renderBoldFont("Debug",0,30*2)
        #renderBoldFont("playerX: " + str(player1.x) + " playerY: " + str(player1.y),0,30*3)
        
        #pygame.draw.rect(display,(0,255,0),player1.specialHitboxRect)
        #pygame.draw.rect(display,(255,255,0),player1.floorHitboxRect)
        return
    """
    """
    def editorSyncSong(self):
        currentX = -Game.gridSizeInPixels*8
        currentSongTime = 0
        speedGoingAt = (Game.gridSizeInPixels*10.3761348898)/60
        exit = False
        portalsInLevel = []
        for block in self.blocksInLevel:
            if block.blockType.count("speed") > 0:
                portalsInLevel.append(block)
        while not exit:
            currentX+=speedGoingAt/(fps/60) # fps level precision boiii
            collisionRect = pygame.Rect(0,0,1,Game.gridSizeInPixels*500)
            collisionRect.bottomleft = (currentX,0)
            for block in portalsInLevel:
                if block.specialHitboxRect.colliderect(collisionRect):
                    portalsInLevel.remove(block)
                    match block.blockType:
                        case "speed0":
                            speedGoingAt = (Game.gridSizeInPixels*8.36820083682)/60
                        case "speed1":
                            speedGoingAt = (Game.gridSizeInPixels*10.3761348898)/60
                        case "speed2":
                            speedGoingAt = (Game.gridSizeInPixels*12.9032258065)/60
                        case "speed3":
                            speedGoingAt = (Game.gridSizeInPixels*15.5945419103)/60
            currentSongTime+=(1/fps)
            if currentX >= self.player1.x:
                exit = True
        try:
            self.song.set_pos(currentSongTime)
        except pygame.error:
            # print("I hate you...")
            self.song.set_pos(0)
    def tickSong(self): #proper syncing w/ speed
        if self.player1.x < -Game.gridSizeInPixels*8:
            return
        #print((player1.x+gridSizeInPixels*8)/(player1.speed*60))
        if self.song.get_pos() <= 0 and not self.song.get_busy():
            self.song.play()
            #self.song.set_pos((self.player1.x+Game.gridSizeInPixels*8)/(self.player1.speed*60))
        if abs(self.song.get_pos()-self.player1.x/(self.player1.speed*60)) > 0.5:
            #song.set_pos(int((player1.x+gridSizeInPixels*8)/(player1.speed*60)))
            pass
        return
    def drawGridSDL_NEW(self):
        # Re: "TODO: Fix this bumfuck thing"
        # The first thing I'll do is probably get the start, because that's the issue
        # The camera offset is by 350!!! pixels in the x direction
        render.draw_color = (255,255,0,255) # set to purple for different color bc old grid is still drawn
        # not anymore im mimic muaha
        # zoomedOffset = 350*self.cameraZoom

        line_width = 3 # easy modificacion

        zoomedGridSize = 80 * self.cameraZoom

        # gridSpacesOnScreen = round((1280/zoomedGridSize))
        gridSpacesOnScreen = round(g_width / zoomedGridSize) # yah

        gridPixelsOnScreen = gridSpacesOnScreen*80 # unzooomed
        # it's unzoomed because we do the zooming later
        # 5 lines later (from this one), to be exact
        for i in range(gridSpacesOnScreen+2): # +2 for padding :P
            # vRect = pygame.Rect(0,0,line_width,720)
            vRect = pygame.Rect(0,0,line_width,g_height)
            # PERFECT START. THIS MATH IS AWESOME
            vRect.centerx = 80*i + -40+round((self.cameraX - (gridPixelsOnScreen/2 - (gridPixelsOnScreen/2)*self.cameraZoom))/80)*80 - self.cameraX
            vRect.centerx = (vRect.centerx-640)*self.cameraZoom+640
            render.fill_rect(vRect)

        # vertical now
        # so vertical is a lot easier, I could just copy the old math as that actually worked
        # but building it is more fun
        # vSpacesOnScreen = round(720/zoomedGridSize)
        vSpacesOnScreen = round(g_height/zoomedGridSize)
        vPixelsOnScreen = vSpacesOnScreen*80 # also unzoomed

        for i in range (vSpacesOnScreen+2): # padding
            hRect = pygame.Rect(0,0,g_width,line_width)
            hRect.centery = 80*i + round((-self.cameraY - (vPixelsOnScreen/2 - (vPixelsOnScreen/2)*self.cameraZoom))/80)*80 + self.cameraY
            hRect.centery = (hRect.centery-360)*self.cameraZoom+360
            render.fill_rect(hRect)
        return
    def drawGridSDL(self):
        # I removed the old code because it's already saved somewhere else
        # NOT IN THE REPOSITORY
        return self.drawGridSDL_NEW() # because yeah
    def drawSpawnSDL(self):
        spawnRect = pygame.Rect(0,0,40*self.cameraZoom,40*self.cameraZoom)
        spawnRect.center = (-Game.gridSizeInPixels*8-self.cameraX,-40+self.cameraY)
        spawnRect.center = (spawnRect.centerx-640)*self.cameraZoom+640,(spawnRect.centery-360)*self.cameraZoom+360

        render.draw_color = (0,255,0,255)
        render.fill_rect(spawnRect)
        return
    # deprecated
    """
    def editorDrawPre(self):
        #self.drawGrid()
        self.drawSpawn()
        self.drawSpawnSDL()
        return
    """
    def drawEditorButtonsSDL(self):
        lilFont = pygame.font.Font("./resources/fonts/MSGOTHIC.TTC",18)
        font = pygame.font.Font("./resources/fonts/MSGOTHIC.TTC",30)
        for key in self.editorButtons:
            if self.sdlTextureCache.get(key,False):
                continue # the texture is cached, we don't have to rebuild it
            # we have to rebuild it
            match key:
                case "buildButtonRect":
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,font.render("Nadeko Draw",True,(0,0,0)))
                case "editButtonRect":
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,font.render("Edit Mode",True,(0,0,0)))
                case "deselect":
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,font.render("Deselect",True,(0,0,0)))
                case "save":
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,lilFont.render("Save Level",True,(0,0,0)))
                case "load":
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,lilFont.render("Load Level",True,(0,0,0)))
                case "song":
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,lilFont.render("Change Song",True,(0,0,0)))
                case "fps":
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,lilFont.render("Set Max FPS",True,(0,0,0)))
                case "zoomout": # zoom keys keys keys O ALGO!!!
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,font.render("-",True,(0,0,0)))
                case "zoomin":
                    self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,font.render("+",True,(0,0,0)))
        # always rebuild noclip button cache I am lazyu
        noclipColor = (255,0,0,255)
        noclipText = "Noclip Off"
        if self.player1.noclip:
            noclipColor = (0,255,0,255)
            noclipText = "Noclip On"
        self.sdlTextureCache["noclip"] = sdl2.Texture.from_surface(render,lilFont.render(noclipText,True,(0,0,0)))

        # now we are drawing buttons and the texture cache we needed
        drawColor = False
        editColor = False
        if self.currentBrush.mode == "draw": # make sure to also set alpha
            drawColor = (0,255,0,255)
            editColor = (255,255,255,255)
        else:
            drawColor = (255,255,255,255)
            editColor = (0,255,0,255)

        # is there a reason why I did this one by one? No!!!

        # draw zoom text first cus thats no button
        text = sdl2.Texture.from_surface(render,font.render(str(round(currentGame.cameraZoom*100)/100),True,(0,0,0)))
        text.draw(dstrect=( (self.editorButtons["zoomout"].left+self.editorButtons["zoomin"].right)/2-text.width/2, (self.editorButtons["zoomout"].top+self.editorButtons["zoomin"].bottom)/2-text.height/2 ) )

        for key in self.editorButtons:
            value = self.editorButtons[key]
            # blockbox is for edit mode, so we don't want to allow block switching
            # or even the blockbox drawing in edit mode
            if key == "blockbox" and self.currentBrush.mode == "edit":
                continue
            # set draw color
            match key:
                case "buildButtonRect":
                    render.draw_color = drawColor
                case "editButtonRect":
                    render.draw_color = editColor
                case "noclip":
                    render.draw_color = noclipColor
                case "blockbox":
                    render.draw_color = (255,255,255,128)
                case _: # thanks goggle
                    render.draw_color = (255,255,255,255)
            #draw rect
            render.fill_rect(value)
            if key == "blockbox":
                continue
            text = self.sdlTextureCache[key]
            text.draw(dstrect=(value.centerx-text.width/2,value.centery-text.height/2))
        
        if self.currentBrush.mode == "edit":
            return # do not continue (press start reference 2)

        # new drawing
        blockboxButtons = self.currentBrush.getBlockBoxButtons()
        for key in blockboxButtons:
            # copied again

            # time to draw button's texture. performance taxing
            # UPDATE:
            # IT IS 100% PERFORMANCE TAXING
            # WHEN SURFACE -> TEX, we get FUCKING
            # FUCKING SHIT! IT'S SHIT!
            # ~167/240 TO 42/240 WHAT THE FUCK!!!
            value = blockTypeTexture[key]
            weMakeMusic = blockboxButtons[key] # real value, but dont feel like change code.

            render.draw_color = (255,0,0,255) # red, like BEFORE!
            if self.currentBrush.blockType == key:
                render.draw_color = (0,255,0,255) # green for selected
            render.fill_rect(weMakeMusic) # draw wemakemusic

            if not self.sdlTextureCache.get(key,False): # rebuild cache ONCE
                self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,pygame.image.load(value)) # aughhhh BAD!

            tex_sdl = self.sdlTextureCache[key]

            # slavic_women = round(button_size*0.9)
            # width is just the buttonsize it lit doesn't matter
            slavic_women = round(weMakeMusic.width*0.9)

            slavic_height = round(slavic_women*(tex_sdl.height/tex_sdl.width))

            if slavic_height > slavic_women:
                ratio = slavic_women/slavic_height
                slavic_height *= ratio
                slavic_women *= ratio

            newbox = pygame.Rect(0,0,slavic_women,slavic_height)
            newbox.center = weMakeMusic.center

            tex_sdl.draw(dstrect=newbox)

        # archive
        """
        # draw blockbox buttons
        # these will be pseudobuttons because dynamic buttons
        # is ANNOYING TO CODE! AND RETARDED!!!

        # so I'm thinking of a draw bounds type situation where
        # we just get the bounds we can draw in the box and just work with it
        
        blockbox_rect = self.editorButtons["blockbox"]

        draw_padding = 10
        draw_topleft = (blockbox_rect.left+draw_padding,blockbox_rect.top+draw_padding)
        draw_bottomright = (blockbox_rect.right-draw_padding,blockbox_rect.bottom-draw_padding)

        button_size = 50 # abritrary

        # works like a charm
        # draw_bottomright = (draw_bottomright[0] + button_size, draw_bottomright[1])

        pen_pos = draw_topleft # you'll get it

        per_row = 10 # arb
        # columns will be decided diddy-wise.
        
        # adv_pen_by = (draw_bottomright[0] - draw_topleft[0] - draw_padding*2)/(per_row-1)
        adv_pen_by = (draw_bottomright[0] - draw_topleft[0])/(per_row-1)
        if adv_pen_by < button_size+draw_padding:
            adv_pen_by = button_size+draw_padding

        # devance first
        pen_pos = (pen_pos[0] - adv_pen_by, pen_pos[1])

        # lmfao blockTypeTexture is the only list of all blocks
        for key in blockTypeTexture:
            render.draw_color = (255,0,0,255) # red
            
            weMakeMusic = pygame.Rect(0,0,button_size,button_size)

            # advance pen position
            pen_pos = (pen_pos[0] + adv_pen_by, pen_pos[1])

            if pen_pos[0]+button_size > draw_bottomright[0]: # button's right corner is over bounds
                pen_pos = (draw_topleft[0], pen_pos[1])
                pen_pos = (pen_pos[0],pen_pos[1] + button_size + draw_padding) # use draw padding for buttons ig?
            if pen_pos[1]+button_size > draw_bottomright[1]: # button is now over bottom bounds
                break # stop the loop, because we can't draw any more

            weMakeMusic.topleft = pen_pos
            render.fill_rect(weMakeMusic)

            # time to draw button's texture. performance taxing
            # UPDATE:
            # IT IS 100% PERFORMANCE TAXING
            # WHEN SURFACE -> TEX, we get FUCKING
            # FUCKING SHIT! IT'S SHIT!
            # ~167/240 TO 42/240 WHAT THE FUCK!!!
            value = blockTypeTexture[key]
            if not self.sdlTextureCache.get(key,False): # rebuild cache ONCE
                self.sdlTextureCache[key] = sdl2.Texture.from_surface(render,pygame.image.load(value)) # aughhhh BAD!

            tex_sdl = self.sdlTextureCache[key]

            slavic_women = round(button_size*0.9)

            slavic_height = round(slavic_women*(tex_sdl.height/tex_sdl.width))

            if slavic_height > slavic_women:
                ratio = slavic_women/slavic_height
                slavic_height *= ratio
                slavic_women *= ratio

            newbox = pygame.Rect(0,0,slavic_women,slavic_height)
            newbox.center = weMakeMusic.center

            tex_sdl.draw(dstrect=newbox)
        """

        return

        render.draw_color = (drawColor)
        render.fill_rect(self.editorButtons["buildButtonRect"])
        text = self.sdlTextureCache["buildButtonRect"]
        text.draw(dstrect=(self.editorButtons["buildButtonRect"].centerx-text.width/2,self.editorButtons["buildButtonRect"].centery-text.height/2))
        
        render.draw_color = (editColor)
        render.fill_rect(self.editorButtons["editButtonRect"])
        text = self.sdlTextureCache["editButtonRect"]
        text.draw(dstrect=(self.editorButtons["editButtonRect"].centerx-text.width/2,self.editorButtons["editButtonRect"].centery-text.height/2))

        render.draw_color = (255,255,255,255)
        render.fill_rect(self.editorButtons["deselect"])
        text = self.sdlTextureCache["deselect"]
        text.draw(dstrect=(self.editorButtons["deselect"].centerx-text.width/2,self.editorButtons["deselect"].centery-text.height/2))

        text = self.sdlTextureCache["zoomout"]
        render.fill_rect(self.editorButtons["zoomout"])
        text.draw(dstrect=(self.editorButtons["zoomout"].centerx-text.width/2,self.editorButtons["zoomout"].centery-text.height/2))

        text = self.sdlTextureCache["zoomin"]
        render.fill_rect(self.editorButtons["zoomin"])
        text.draw(dstrect=(self.editorButtons["zoomin"].centerx-text.width/2,self.editorButtons["zoomin"].centery-text.height/2))

        # I want to draw the zoom text
        text = sdl2.Texture.from_surface(render,font.render(str(round(currentGame.cameraZoom*100)/100),True,(0,0,0)))
        text.draw(dstrect=( (self.editorButtons["zoomout"].left+self.editorButtons["zoomin"].right)/2-text.width/2, (self.editorButtons["zoomout"].top+self.editorButtons["zoomin"].bottom)/2-text.height/2 ) )

        text = self.sdlTextureCache["save"]
        render.fill_rect(self.editorButtons["save"])
        text.draw(dstrect=(self.editorButtons["save"].centerx-text.width/2,self.editorButtons["save"].centery-text.height/2))


        text = self.sdlTextureCache["load"]
        render.fill_rect(self.editorButtons["load"])
        text.draw(dstrect=(self.editorButtons["load"].centerx-text.width/2,self.editorButtons["load"].centery-text.height/2))

        text = self.sdlTextureCache["song"]
        render.fill_rect(self.editorButtons["song"])
        text.draw(dstrect=(self.editorButtons["song"].centerx-text.width/2,self.editorButtons["song"].centery-text.height/2))

        text = self.sdlTextureCache["fps"]
        render.fill_rect(self.editorButtons["fps"])
        text.draw(dstrect=(self.editorButtons["fps"].centerx-text.width/2,self.editorButtons["fps"].centery-text.height/2))

        text = self.sdlTextureCache["noclip"]
        render.draw_color = noclipColor
        render.fill_rect(self.editorButtons["noclip"]) # always at the party
        text.draw(dstrect=(self.editorButtons["noclip"].centerx-text.width/2,self.editorButtons["noclip"].centery-text.height/2))
        return
    def drawDialogBoxes(self): #SDL is assumed
        # most of the code is the same
        font = pygame.font.Font("./resources/fonts/MSGOTHIC.TTC",30)
        for name in self.dialogBoxes:
            dialogBox = self.dialogBoxes[name]
            render.draw_color = (255,255,255,128) # transparent for the bg box
            render.fill_rect(dialogBox["rect"])

            optionRects = self.currentBrush.getDialogButtons(dialogBox)
            render.draw_color = (255,255,255,255) # full white for options

            # draw header title
            # padding is 10
            # Height is 40
            padded_width = dialogBox["rect"].width - 10*2

            fakeRect = pygame.Rect(0,0,padded_width,40)
            headerText = sdl2.Texture.from_surface(render,font.render(dialogBox["header"],True,(0,0,0)))
            fakeRect.topleft = dialogBox["rect"].topleft
            fakeRect.topleft = (fakeRect.left+10,fakeRect.top+10)
            headerText.draw(dstrect=fakeRect)

            for option_name in optionRects:
                drawThisRect = optionRects[option_name]
                render.fill_rect(drawThisRect)

                # TODO: cache
                # TODO #2: Text spritesheet
                text = sdl2.Texture.from_surface(render,font.render(option_name,True,(0,0,0)))
                textRect = pygame.Rect(0,0,round(drawThisRect.width*0.9),round(drawThisRect.height*0.9))
                textRect.center = drawThisRect.center
                text.draw(dstrect=textRect)
                

        return
    def editorDrawPost(self):
        #self.currentBrush.blitBrush()
        self.currentBrush.blitBrushSDL()

        #self.currentBrush.blitSelectedBlock()
        self.currentBrush.blitSelectedBlockSDL()

        #self.drawEditorButtons()
        self.drawEditorButtonsSDL()
        self.drawDialogBoxes() # make me cool
        #renderBoldFont("make sum good for me boaaa",720/2,0,40)
        return
    def editorLoop(self):
        # new thing
        if not self.editorModeSeized:
            if keys[pygame.K_1] and not prevKeys[pygame.K_1]:
                self.currentBrush.mode = "draw"
            if keys[pygame.K_2] and not prevKeys[pygame.K_2]:
                self.currentBrush.mode = "edit"

        speed = 10
        if not self.editorModeSeized:
            if (keys[pygame.K_LSHIFT]):
                speed = 1
            elif (keys[pygame.K_LCTRL]):
                speed = 100
            if self.currentBrush.mode == "edit":
                speed = 0
            self.player1.y += (speed*dMult)*(keys[pygame.K_w])
            self.player1.y -= (speed*dMult)*(keys[pygame.K_s])
            self.player1.x += (speed*dMult)*(keys[pygame.K_d])
            self.player1.x -= (speed*dMult)*(keys[pygame.K_a])
        
        self.currentBrush.updatePosition()
        if not self.editorModeSeized:
            if keys[pygame.K_e] and not prevKeys[pygame.K_e]:
                match self.currentBrush.mode:
                    case "draw":
                        self.currentBrush.rotation += 90/(keys[pygame.K_LSHIFT]+1)
                        self.currentBrush.rotation %= 360
                    case "edit":
                        self.currentBrush.editSelectedObject(rotation=90/(keys[pygame.K_LSHIFT]+1))
            if keys[pygame.K_q] and not prevKeys[pygame.K_q]:
                match self.currentBrush.mode:
                    case "draw":
                        self.currentBrush.rotation -= 90/(keys[pygame.K_LSHIFT]+1)
                        self.currentBrush.rotation %= 360
                    case "edit":
                        self.currentBrush.editSelectedObject(rotation=-90/(keys[pygame.K_LSHIFT]+1))
        if not self.editorModeSeized:
            if self.currentBrush.mode == "edit":
                moveMultiplier = 1/((keys[pygame.K_LSHIFT]*9)+1)
                if not keys[pygame.K_LCTRL]:
                    if keys[pygame.K_w] and not prevKeys[pygame.K_w]:
                        self.currentBrush.editSelectedObject(yPos=Game.gridSizeInPixels*moveMultiplier)
                    if keys[pygame.K_a] and not prevKeys[pygame.K_a]:
                        self.currentBrush.editSelectedObject(xPos=-Game.gridSizeInPixels*moveMultiplier)
                    if keys[pygame.K_s] and not prevKeys[pygame.K_s]:
                        self.currentBrush.editSelectedObject(yPos=-Game.gridSizeInPixels*moveMultiplier)
                    if keys[pygame.K_d] and not prevKeys[pygame.K_d]:
                        self.currentBrush.editSelectedObject(xPos=Game.gridSizeInPixels*moveMultiplier)
                if keys[pygame.K_LCTRL] and keys[pygame.K_d] and not prevKeys[pygame.K_d]:
                    self.currentBrush.cloneSelectedObject()
        if not self.editorModeSeized:
            if mouse[2] and not prevMouse[2]:
                self.currentBrush.erase()
        if not self.editorModeSeized:
            if keys[pygame.K_f] and not prevKeys[pygame.K_f]:
                self.currentBrush.cycleBlockType()
            if keys[pygame.K_r] and not prevKeys[pygame.K_r]:
                self.currentBrush.cycleBlockType(True)

        if mouse[0] and not prevMouse[0]:
            self.currentBrush.paint()

        if mouseWheel != 0:
            self.currentBrush.zoomScroll()
        return
    def tickGame(self):
        # NOW SECTIONED OUT

        # testing for editor mode seizing
        if keys[pygame.K_l] and not prevKeys[pygame.K_l]:
            self.editorModeSeized = not self.editorModeSeized

        # if there are ANY dialogue boxes
        # SEIZE THE GAME!!!
        if self.dialogBoxes.__len__() > 0:
            self.editorModeSeized = True
            self.currentBrush.tickDialogBoxes() # yah
        else:
            self.editorModeSeized = False # no more pain

        # EDITOR MODE SWITCHING
        if not self.editorModeSeized:
            if keys[pygame.K_g] and not prevKeys[pygame.K_g]:
                self.editorMode = not self.editorMode
                if not self.editorMode:
                    for block in self.blocksInLevel:
                        block.resetHitbox()
                    self.player1.yVelocity = 0
                    if self.player1.x >= -Game.gridSizeInPixels*8:
                        self.song.play()
                        self.editorSyncSong()
                else:
                    self.song.stop()
                    self.song.rewind()

        # HITBOX SWITCHING
        if not self.editorModeSeized:
            if keys[pygame.K_h] and not prevKeys[pygame.K_h]:
                self.showHitboxes = not self.showHitboxes
        # poll input before frame update
        inputValue = pygame.mouse.get_pressed()[0]

        # GAME INPUT (MOUSECLICK / MOUSEHELD)
        if self.mouseHeld != inputValue and inputValue == True:
            self.mouseClick = True
        elif self.mouseHeld == inputValue and inputValue == True:
            self.mouseHeld = True
            self.mouseClick = False
        self.mouseHeld = inputValue

        # TODO: Fix update camera
        # the bug is the player jiggles its annoying...

        # PER FRAME UPDATE / EDITORLOOP
        # fix lag
        if not self.editorMode:
            self.perFrameUpdate()
            self.tickSong()
        else:
            self.editorLoop()

        # UPDATING CAMERA (NO SHIT)
        self.updateCamera()
        # nah the camera can update without seizing
        # self.updateCamera()

        # everything else is ok

        
        # EDITOR DRAWING
        if self.editorMode:
            #self.drawSpawn() # this is lit just spawn, might get rid of
            self.drawSpawnSDL()
            #self.drawGrid() # optional draw grid feature?!???!?!?!?!?!??
            self.drawGridSDL()

        # DRAWING DISPLAY
        self.drawDisplay()
        #self.drawDiuqs # lmfao

        # EDITOR DRAWING POST
        if self.editorMode:
            self.editorDrawPost()
        
        return # just to note the end of the function

mouse = pygame.mouse.get_pressed()
keys = pygame.key.get_pressed()

mouseWheel = 0

currentGame = Game()

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    # already done somewhere else BOITCH
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    """

    prevMouse = mouse
    prevKeys = keys
    
    # supporting scroll input, not for jumps baka!!!
    prevMouseWheel = mouseWheel
    mouse = pygame.mouse.get_pressed()
    keys = pygame.key.get_pressed()

    # get events, allem for performance
    # aka: I don't want to get events more than once

    # also, reset the mouse wheel.
    # if there is no event, there is no mouse wheel movement
    # this is for the best.
    mouseWheel = 0
    for event in pygame.event.get():
        et = event.type
        if et == pygame.QUIT:
            running = False
        if et == pygame.MOUSEWHEEL:
            mouseWheel = event.y
            
    #print(mouseWheel)
    if keys[pygame.K_BACKSPACE] and keys[pygame.K_q]:
        running = False # SDL testing QUIT, because it doesn't let me quit normally!

    # display.fill("blue")

    render.draw_color = (0,0,255,255)
    render.clear()

    currentGame.tickGame()

    ## pygame.draw.rect(display,(0,255,0),player1.damageHitboxRect)

    # flip() the display to put your work on screen
    #pygame.display.flip()

    render.present()

    dMult = (clock.tick(fps)/1000)/(1/60)  # limits FPS to WHATEVER

pygame.quit()
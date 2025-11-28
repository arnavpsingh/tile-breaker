import pygame
import random
from pygame import mixer

mixer.init()
pygame.init() 

screen = pygame.display.set_mode((600, 600))
screen.fill((32, 150, 63))


def drawRectangles():
    rectList = []
    for i in range(0, 11):
        for j in range(0, 5):
            tile = pygame.image.load("tile.png")
            tile = pygame.transform.scale(tile, (50, 50))
            tileRect = tile.get_rect()
            tileRect.center = (50 + (i * 50), 60 + (j * 50))
            screen.blit(tile, tileRect)
            rectList.append(tileRect)
    return rectList


def drawTiles(tileList):
    image = pygame.image.load("tile.png")
    image = pygame.transform.scale(image, (50, 50))
    for i in tileList:
        screen.blit(image, i)

def gameLoop(exitButton):
    score = 0
    mixer.music.load("playMusic.wav")
    mixer.music.play()
    gameFont = pygame.font.Font("ARCADE.ttf", 30)
    heroBlock = pygame.image.load("heroBlock.png")
    heroBlock = pygame.transform.scale(heroBlock, (50, 50))
    heroBlockRect = heroBlock.get_rect()
    mx, my = random.randint(25, 550), 325
    heroBlockRect.center = (mx, my)
    screen.blit(heroBlock, heroBlockRect)

    
    dx, dy = 300, 550
    moveBar = pygame.Surface((100, 50))
    moveBar.fill((196, 16, 16))
    moveBarRect = moveBar.get_rect()
    moveBarRect.center = (dx, dy)
    screen.blit(moveBar, moveBarRect)

    rectList = drawRectangles()
    running = True

    deltaX, deltaY = 1, 1
    moveLeft, moveRight = False, False
    clock = pygame.time.Clock()

    scoreText = gameFont.render("Score: " + str(score), True, (196, 16, 16))
    scoreTextRect = scoreText.get_rect()
    scoreTextRect.center = (300, 20)
    screen.blit(scoreText, scoreTextRect)
    counter = 0
    randomObjectList = []
    imageList = []
    randomList = []
    
    
    while running:
        isPlaying = mixer.music.get_busy()
        if isPlaying == False:
            mixer.music.load("playMusic loop.wav")
            mixer.music.play()
        if len(rectList) == 0:
            mixer.music.stop()
            return score
        drawTiles(rectList)
        deleteRandomObjectList = []
        deleteImageList = []
        deleteRandomList = []
        counter += 1
        for i in range(0, len(randomObjectList)):
            image = imageList[i]
            imageRect = randomObjectList[i]
            pygame.draw.rect(screen, (32, 150, 63), imageRect)
            if imageRect.bottomright[1] == 600:
                deleteRandomObjectList.append(imageRect)
                deleteImageList.append(image)
                deleteRandomList.append(randomList[i])
            imageRect.center = (imageRect.center[0], imageRect.center[1] + 5)
            randomObjectList[i] = imageRect
            screen.blit(image, imageRect)
        for i in deleteRandomObjectList:
            randomObjectList.remove(i)
        for i in deleteImageList:
            imageList.remove(i)
        for i in deleteRandomList:
            randomList.remove(i)
        if counter == 60:
            objectsList = ["powerUp", "asteroid"]
            weight = [0.65, 1]
            randomObject = random.choices(objectsList, weight)
            randomObject = randomObject[0]
            if randomObject == "powerUp":
                powerUp = pygame.image.load("heroBlock.png")
                powerUp = pygame.transform.scale(powerUp, (25, 25))
                powerUpRect = powerUp.get_rect()
                x1, x2 = random.randint(25, 300 - scoreText.get_width()), random.randint(300 + scoreText.get_width(), 500)
                powerUpRect.center = (random.choice((x1, x2)), 25)
                screen.blit(powerUp, powerUpRect)
                randomObjectList.append(powerUpRect)
                imageList.append(powerUp)
                randomList.append("p")
            elif randomObject == "asteroid":
                asteroid = pygame.image.load("asteroid.png")
                asteroid = pygame.transform.scale(asteroid, (25, 25))
                asteroidRect = asteroid.get_rect()
                x1, x2 = random.randint(25, 300 - scoreText.get_width()), random.randint(300 + scoreText.get_width(), 500)
                asteroidRect.center = (random.choice((x1, x2)), 25)
                screen.blit(asteroid, asteroidRect)
                randomObjectList.append(asteroidRect)
                imageList.append(asteroid)
                randomList.append("b")
            counter = 0

        for i in randomObjectList:
            if moveBarRect.colliderect(i):
                index = randomObjectList.index(i)
                pygame.draw.rect(screen, (32, 150, 63), i)
                randomObjectList.remove(i)
                imageList.pop(index)
                if randomList[index] == "p":
                    score += 100
                    mixer.Channel(1).play(mixer.Sound("win.wav"))
                elif randomList[index] == "b":
                    score -= 50
                    mixer.Channel(1).play(mixer.Sound("lose.wav"))
                randomList.pop(index)
            if heroBlockRect.colliderect(i):
                pygame.draw.rect(screen, (32, 150, 63), i)
                index = randomObjectList.index(i)
                randomObjectList.remove(i)
                imageList.pop(index)
                if randomList[index] == "p":
                    score += 100
                    mixer.Channel(1).play(mixer.Sound("win.wav"))
                elif randomList[index] == "b":
                    score -= 50
                    mixer.Channel(1).play(mixer.Sound("lose.wav"))
                randomList.pop(index)
        pygame.draw.rect(screen, (32, 150, 63), scoreTextRect)
        scoreText = gameFont.render("Score: " + str(score), True, (196, 16, 16))
        scoreTextRect = scoreText.get_rect()
        scoreTextRect.center = (300, 20)
        screen.blit(scoreText, scoreTextRect)
        if heroBlockRect.bottomright[1] == moveBarRect.topright[1] and (moveBarRect.topleft[0] <= heroBlockRect.bottomright[0] <= moveBarRect.topright[0] or moveBarRect.topleft[0] <= heroBlockRect.bottomleft[0] <= moveBarRect.topright[0]):
            deltaY *= -1
        if heroBlockRect.colliderect(exitButton):
            deltaY *= (-1)
            deltaX *= (-1)
        if heroBlockRect.bottomright[0] == 600:
            deltaX *= -1
        if heroBlockRect.bottomright[1] == 600:
            screen.fill((0, 0, 0))
            pygame.display.update()
            mixer.music.stop()
            return 0
        if heroBlockRect.topleft[0] == 0:
            deltaX *= -1
        if heroBlockRect.topleft[1] == 0:
            deltaY *= -1
        collisionList = []
        

        for i in range(len(rectList)):
            if heroBlockRect.colliderect(rectList[i]):
                if deltaY > 0:
                    pygame.draw.rect(screen, (32, 150, 63), rectList[i])
                    collisionList.append(rectList[i])
                else:
                    deltaY *= -1
                    pygame.draw.rect(screen, (32, 150, 63), rectList[i])
                    collisionList.append(rectList[i])
                score += 50
        for i in collisionList:
            rectList.remove(i)



        pygame.draw.rect(screen, (32, 150, 63), heroBlockRect)
        mx += deltaX
        my += deltaY
        heroBlockRect.center = (mx, my)
        screen.blit(heroBlock, heroBlockRect)
        if moveLeft == True:
            if moveBarRect.bottomleft[0] != 0:
                dx -= 5
        if moveRight == True:
            if moveBarRect.bottomright[0] != 600:
                dx += 5
        
        pygame.draw.rect(screen, (32, 150, 63), moveBarRect)
        moveBarRect.center = (dx, dy)
        screen.blit(moveBar, moveBarRect)
        clock.tick(60)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                if exitButton.collidepoint((x, y)):
                    mixer.music.stop()
                    return score
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    moveRight = False
                    moveLeft = True
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    moveLeft = False
                    moveRight = True
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    moveLeft = False
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    moveRight = False
                
            if event.type == pygame.MOUSEMOTION:
                x, y = event.pos
                if exitButton.collidepoint((x, y)):
                    exitText = gameFont.render("Exit", True, (255, 0, 0))
                    screen.blit(exitText, exitButton)
                else:
                    exitText = gameFont.render("Exit", True, (196, 16, 16))
                    screen.blit(exitText, exitButton)






gameFont = pygame.font.Font("ARCADE.ttf", 30)
gameFont_2 = pygame.font.Font("ARCADE.ttf", 50)


exitButton = gameFont.render("Exit", True, (196, 16, 16))
exitButtonBorder = exitButton.get_rect()
exitButtonBorder.center = (550, 25)

playButton = gameFont_2.render("Play", True, (196, 16, 16))
playButtonBorder = playButton.get_rect()
playButtonBorder.center = (300, 300)





pygame.display.update()
while True:
    highScore = open("highScore.txt", "r")
    highScoreText = gameFont.render("High Score: " + str(highScore.readline()), True, (196, 16, 16))
    highScoreTextRect = highScoreText.get_rect()
    highScoreTextRect.center = (150, 25)
    screen.fill((32, 150, 63))
    
    screen.blit(exitButton, exitButtonBorder)
    screen.blit(playButton, playButtonBorder)
    screen.blit(highScoreText, highScoreTextRect)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            if exitButtonBorder.collidepoint((x, y)):
                pygame.quit()
                exit()
            if playButtonBorder.collidepoint((x, y)):
                pygame.draw.rect(screen, (32, 150, 63), playButtonBorder)
                pygame.draw.rect(screen, (32, 150, 63), highScoreTextRect)
                score = gameLoop(exitButtonBorder)
                if score > int(open("highScore.txt", "r").read()):
                    mixer.Channel(1).play(mixer.Sound("totalWin.wav"))
                    screen.fill((0, 0, 0))
                    highScore = open("highScore.txt", "w")
                    highScore.write(str(score))
                    highScore.close()
                    newHighscoreText = gameFont.render("New High Score: " + str(score), True, (255, 0, 0))
                    newHighscoreTextRect = newHighscoreText.get_rect()
                    newHighscoreTextRect.center = (300, 300)
                    screen.blit(newHighscoreText, newHighscoreTextRect)
                    pygame.display.update()
                    pygame.time.delay(2000)
                elif score <= 0:
                    mixer.Channel(1).play(mixer.Sound("totalLose.wav"))
                    screen.fill((0, 0, 0))
                    loseText = gameFont.render("You Lose! Your Score is 0!", True, (196, 16, 16))
                    loseTextRect = loseText.get_rect()
                    loseTextRect.center = (300, 300)
                    screen.blit(loseText, loseTextRect)
                    pygame.display.update()
                    pygame.time.wait(1000)
                else:
                    mixer.Channel(1).play(mixer.Sound("totalWin.wav"))
                    screen.fill((0, 0, 0))
                    winText = gameFont.render("You Win! Your Score is " + str(score) + "!", True, (196, 16, 16))
                    winTextRect = winText.get_rect()
                    winTextRect.center = (300, 300)
                    screen.blit(winText, winTextRect)
                    pygame.display.update()
                    pygame.time.wait(1000)
                
        if event.type == pygame.MOUSEMOTION:
            x, y = event.pos
            if exitButtonBorder.collidepoint((x, y)):
                exitButton = gameFont.render("Exit", True, (255, 0, 0))
                screen.blit(exitButton, exitButtonBorder)
                pygame.display.update()
            elif playButtonBorder.collidepoint((x, y)):
                playButton = gameFont_2.render("Play", True, (255, 0, 0))
                screen.blit(playButton, playButtonBorder)
                pygame.display.update()
            else:
                playButton = gameFont_2.render("Play", True, (196, 16, 16))
                exitButton = gameFont.render("Exit", True, (196, 16, 16))
                screen.blit(exitButton, exitButtonBorder)
                screen.blit(playButton, playButtonBorder)
                pygame.display.update()

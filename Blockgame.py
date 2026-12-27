import pygame
import os

pygame.init()

#init here :3
WIDTH, HEIGHT = 540, 960
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
clock = pygame.time.Clock()
rows,cols = 8, 8
cellSize = (WIDTH - 60) // cols #how big each block is
gridOrigin = (30, 120)

#block tray placement
trayY = 670
trayCell = 30
traySlotWidth =  WIDTH // 3   #the shapes slots 

shapes = {
    "single": [[1]],
    "line_3_h": [[1, 1, 1]],
    "line_3_v": [[1], [1], [1]],
    "square_2x2": [
        [1, 1],
        [1, 1],
    ],
    "l_shape": [
        [1, 0],
        [1, 0],
        [1, 1],
    ],
} #honestly idk if this will work accordingly



#Surface for the blocks 
blocksurface = pygame.Surface((450,450))
blocksurface.fill ((50, 50, 95))
blocksurfaceRect = blocksurface.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#Play button
playbutton = pygame.Surface((250, 100))
playbutton.fill ((220, 185, 250))
playbuttonRect = playbutton.get_rect(center=(WIDTH // 2, HEIGHT // 2 ))



running = True
buttonActive = True
inGame = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: 
            running = False

    mousePos = pygame.mouse.get_pos()
    screen.fill((30, 30, 40))

    #when PLAY button only showed
    if buttonActive:
        screen.blit(playbutton, playbuttonRect)

    #when PLAY button pressed
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if playbuttonRect.collidepoint(mousePos):
            inGame = True
            buttonActive = False

    if inGame == True:
        screen.blit(blocksurface, blocksurfaceRect)
        

    pygame.display.flip()
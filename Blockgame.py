import pygame
import os

pygame.init()

WIDTH, HEIGHT = 540, 960
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)

#Surface for the blocks 
blocksurface = pygame.Surface((450,450))
blocksurface.fill ((50, 50, 95))
blocksurfaceRect = blocksurface.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#Play button
playbutton = pygame.Surface((250, 100))
playbutton.fill ((220, 185, 250))
playbuttonRect = playbutton.get_rect(center=(WIDTH // 2, HEIGHT // 2 ))

def generateCubes(self, size): #size is like 2x2, 3x3, 4x4 (the numbers)
    # CubeSize = blocksurface / size
    pass

print(blocksurface)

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
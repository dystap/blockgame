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

def checkcollision(self, other):
    if (self.rect.left < other.rect.right
        and self.rect.right > other.rect.left
        and self.rect.top < other.rect.bottom
        and self.rect.bottom > other.rect.top
    ): return True
    else:
        return False

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: 
            running = False

    mousePos = pygame.mouse.get_pos
    checkcollision()


    screen.fill((30, 30, 40))


    screen.blit(blocksurface, blocksurfaceRect)
    pygame.display.flip()
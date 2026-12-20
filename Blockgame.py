import pygame
import os

pygame.init()

screen = pygame.display.set_mode((1080, 1920)) #, pygame.SCALED|pygame.FULLSCREEN)
image_path = os.path.join("images", "pluh.jpg")
image = pygame.image.load(image_path).convert_alpha()
rect = image.get_rect(center=(540,960))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: 
            running = False
    screen.blit(image, rect)
    pygame.display.flip()
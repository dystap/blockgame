import pygame
import os, random

#guide for reading the variables
# c is collumn and r is row wow omd so shocking
# mx, my or anything with m = mouse
#       enjoy boykisser <3
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⡔⠠⢤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
#  ⡴⠒⠒⠒⠒⠒⠶⠦⠄⢹⣄⠀⠀⠑⠄⣀⡠⠤⠴⠒⠒⠒⠀⠀
#  ⢇⠀⠀⠀⠀⠀⠀⠐⠋⠀⠒⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀
#  ⠈⢆⠀⠀⠀⠀⡤⠤⣄⠀⠀⠀⠀⡤⠤⢄⠀⠀⠀⠀⠀⣠⠃⠀
#  ⠀⡀⠑⢄⡀⡜⠀⡜⠉⡆⠀⠀⠀⡎⠙⡄⠳⡀⢀⣀⣜⠁⠀⠀
#  ⠀⠹⣍⠑⠀⡇⠀⢣⣰⠁⠀⠀⠀⠱⣠⠃⠀⡇⠁⣠⠞⠀⠀⠀
#  ⠀⠀⠀⡇⠔⣦⠀⠀⠀⠈⣉⣀⡀⠀⠀⠰⠶⠖⠘⢧⠀⠀⠀⠀
#  ⠀⠀⠰⠤⠐⠤⣀⡀⠀⠈⠑⣄⡁⠀⡀⣀⠴⠒⠀⠒⠃⠀⠀⠀
#  ⠀⠀⠀⠀⠀⠀⠘⢯⡉⠁⠀⠀⠀⠀⠉⢆⠀⠀⠀⠀⠀⠀⠀⠀
#  ⠀⠀⠀⠀⠀⠀⢀⣞⡄⠀⠀⠀⠀⠀⠀⠈⡆⠀⠀⠀⠀⠀⠀⠀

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

##text
pygame.display.set_caption("Block Blast Grid")
font = pygame.font.SysFont(None, 36)

#shapes [] is collum and every seperation is a different row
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

grid = [[0 for _ in range(cols)] for _ in range(rows)]

def spawnBatch():
    return [random.choice(list(shapes.values())) for _ in range(3)]

def canPlace(shapes, anchorR, anchorC):
    for r, row in enumerate(shapes):
        for c, val in enumerate(row):
            if val:
                gr, gc = anchorR + r, anchorC + c
                if not (0 <= gr < rows and 0 <= gc < cols):
                    return False
                if grid[gr][gc] != 0:
                    return False
    return True

def placeShape(shape, anchorR, anchorC, color_id=1):
    for r, row in enumerate(shape):
        for c, val in enumerate(row):
            if val:
                grid[anchorR + r][anchorC + c] = color_id

def drawTrayShape(TShape, slotIndex, isSelected): #T stands for tray btw (Tshape)
    if not TShape:
        return
    shapeRows = len(TShape)
    shapeCols = len(TShape[0])
    TShapeW = shapeCols * trayCell #width of the shape on the tray
    TShapeH = shapeRows * trayCell #height of the shape on the tray

    slotCenterX = slotIndex * traySlotWidth + traySlotWidth // 2
    startX = slotCenterX - TShapeW // 2
    startY = trayY + (120 - TShapeH) // 2

    for r, row in enumerate(TShape):
        for c, val in enumerate(row):
            if val:
                rect = pygame.Rect( #el hitbox boiiiii
                    startX + c * trayCell,
                    startY + r *  trayCell,
                    trayCell - 3,
                    trayCell - 3,
                ) 
                pygame.draw.rect(screen, (120,220,160), rect, border_radius=4)
                if isSelected: 
                    pygame.draw.rect(screen, (255,255,255), rect, width=2, border_radius=4) 

#Surface for the blocks 
blocksurface = pygame.Surface((450,450))
blocksurface.fill ((50, 50, 95))
blocksurfaceRect = blocksurface.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#Play button
playbutton = pygame.Surface((250, 100))
playbutton.fill ((220, 185, 250))
playbuttonRect = playbutton.get_rect(center=(WIDTH // 2, HEIGHT // 2 ))


tray = spawnBatch()
selected_idx = 0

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

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                selected_idx = event.key - pygame.K_1
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            ##click
            if trayY <= my <= trayY + 140:
                clicked_slot = mx // traySlotWidth
                if 0 <= clicked_slot <3 and tray[clicked_slot] is not None:
                    selected_idx = clicked_slot
            else:
                gc = (mx - gridOrigin[0]) // cellSize
                gr = (my - gridOrigin[1]) // cellSize
                Tshape = tray[selected_idx]
                if Tshape and canPlace(Tshape, gr, gc):
                    placeShape(Tshape, gr, gc, color_id=selected_idx + 1)
                    tray[selected_idx] = None
                    if all(t is None for t in tray):
                        tray = spawnBatch()

            # Top header area
        title = font.render("test", True, (235, 240, 250))
        screen.blit(title, (30, 42))

        # Main 8x8 grid
        for r in range(rows):
            for c in range(cols):
                rect = pygame.Rect(
                    gridOrigin[0] + c * cellSize,
                    gridOrigin[1] + r * cellSize,
                    cellSize - 3,
                    cellSize - 3,
                )
                color = (50, 56, 70) if grid[r][c] == 0 else (90, 180, 255)
                pygame.draw.rect(screen, color, rect, border_radius=5)

        # 3-piece spawn tray
        for i, Tshape in enumerate(tray):
            drawTrayShape(Tshape, i, i == selected_idx)

        pygame.display.flip()
        clock.tick(60)
                    
        

    pygame.display.flip()
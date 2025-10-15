# Example file showing a continuously bouncing Pygame block

import pygame

# pygame setup
pygame.init()
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
running = True

# --- Leroy Block Setup ---
leroy_surface = pygame.Surface((100,50))
leroy_width = leroy_surface.get_width()
leroy_color = [115, 64, 14]
leroy_surface.fill(leroy_color)

# Initial position and speed
leroy_x = 200
leroy_y = 200 # Keeping the Y position constant for horizontal bounce
leroy_speed = 5 # Initial speed and direction (positive means moving right)

sky_blue = [0, 150, 255]

while running:
    # poll for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
    
    leroy_x += leroy_speed
    
    
    if leroy_x + leroy_width >= WIDTH:
    
        leroy_speed = -abs(leroy_speed) 
        leroy_x = WIDTH - leroy_width
   
    elif leroy_x <= 0:
        
        leroy_speed = abs(leroy_speed)
     
        leroy_x = 0

   
    screen.fill(sky_blue)
    
    
    screen.blit(leroy_surface, (leroy_x, leroy_y))

    # Flip the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  

pygame.quit()

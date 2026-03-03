#Thumbelina: A Small Adventure Through a Big World

import pygame
import sys
import lilypad_minigame

# Initialize Pygame
pygame.init()

# Display constants
WIDTH, HEIGHT = 900, 600
FPS = 60

# Story window setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Thumbelina: A Small Adventure Through a Big World")
clock = pygame.time.Clock()

#Define story state
state_story = "story"
state_game = "game"
current_state = state_story

# Define colors
font = pygame.font.SysFont("georgia", 36)
instruction_font = pygame.font.SysFont("georgia", 22)

# Story page
current_page = 0
pages = [
    "Welcome to Thumbelina's world!",
    "Thumbelina is a tiny girl who lives in a flower.",
    "She has a big adventure ahead of her.",
    "Will she make it through the forest?",
    "Welcome to Thumbelina's world!",
    "Thumbelina is a tiny girl who lives in a flower.",
    "She has a big adventure ahead of her.",
    "Will she make it through the forest?",
]


# Main loop

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
        
        if event.type == pygame.KEYDOWN:

            #Key presses for story navigation 
            if current_state == state_story:
                if event.key == pygame.K_RIGHT:
                    if current_page < len(pages) - 1:
                        current_page += 1

                    if current_page == 4:
                        current_state = state_game
                        """"
                        if event.key == pygame.K_RIGHT:
                            current_page += 1
                            if current_page == 4:
                                result = lilypad_minigame.run_lilypad_minigame(screen, clock, WIDTH, HEIGHT)
                        """
                if event.key == pygame.K_LEFT and current_page > 0:
                    current_page -= 1       
                    
    if current_state == state_game:
            result = lilypad_minigame.run_lilypad_minigame(screen, clock, WIDTH, HEIGHT)

            if result == "win":
                current_page = 4
                current_state = state_story
            elif result == "quit":
                running = False
                        
                


    #Draw
    if current_state == state_story:   
        screen.fill((245, 232, 215))  # Sky blue background
        text = font.render(pages[current_page], True, (60, 40, 20))
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, text_rect)

        instruction_text = instruction_font.render("Press -> to conitnue", True, (100, 80, 60))
        instruction_rect =instruction_text.get_rect(center=(WIDTH // 2, HEIGHT -40))
        screen.blit(instruction_text, instruction_rect)

        #Navigation hint
        #hint = font.render("Press LEFT and RIGHT arrow keys to move", True, (0, 0, 0))
        #screen.blit(hint, (WIDTH -220, HEIGHT - 50))

    
        
        """
        Drawing story states
        if current_state == state_story:   
            screen.fill((240, 220, 200))
            
            if current_page < len(pages):
                text = font.render(pages[current_page], True, (0, 0, 0))
                screen.blit(text, (50, HEIGHT // 2))
        
        elif current_state == state_game:

            screen.fill((100, 150, 255))  # river blue

            for pad in lilypads:
                pygame.draw.rect(screen, (50, 200, 50), pad)

                pygame.draw.rect(screen, (255, 200, 200), player)
        """

    pygame.display.flip()            
        


pygame.quit()
sys.exit()

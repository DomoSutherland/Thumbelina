import pygame

def run_lilypad_minigame(screen, clock, WIDTH, HEIGHT):

    FPS = 60
    instruction_font = pygame.font.SysFont("georgia", 22)


    player = pygame.Rect(40, HEIGHT - 150, 50, 50)
    player_speed = 5
    ground_y = HEIGHT - 150

    bank_width = 120

    left_bank = pygame.Rect(0, 0, bank_width, HEIGHT)
    right_bank = pygame.Rect(WIDTH - bank_width, 0, bank_width, HEIGHT)

    is_jumping = False
    start_position = (player.x, player.y)
    jump_progress = 0
    jump_duration = 24
    jump_height = 45
    jump_distance = 100

    is_falling = False
    fall_speed = 6




    lilypads = [
        {"center": (250, HEIGHT - 100), "radius": 50},
        {"center": (450, HEIGHT - 150), "radius": 50},
        {"center": (650, HEIGHT - 120), "radius": 50},
    ]
        
    

    running = True

    while running:
        clock.tick(FPS)

        #EVENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not is_jumping:
                    is_jumping = True
                    jump_progress = 0
                    #start_position = player.y
                    
                    """"
                    landed = False
                    for pad in lilypads:
                        if player.colliderect(pad):
                            landed = True
                            player.centerx = pad.centerx
                            player.bottom = pad.top
                            break
                    """

        #MOVEMENT
        keys = pygame.key.get_pressed()

        if not is_jumping and not is_falling:
            if keys[pygame.K_RIGHT]:
                player.x += player_speed
            if keys[pygame.K_LEFT]:
                player.x -= player_speed

        if is_jumping == True:
            jump_progress += 1

            if jump_progress == 1:
                jump_start_y = player.y

            player.x += jump_distance // jump_duration

            if keys[pygame.K_RIGHT]:
                player.x += 2
            if keys[pygame.K_LEFT]:
                player.x -= 2

            # Jump arc
            progress_ratio = jump_progress / jump_duration
            arc_height = jump_height * 4 * progress_ratio * (1 - progress_ratio)

            player.y = jump_start_y - arc_height

            # End of jump
            if jump_progress >= jump_duration:
                is_jumping = False
                player.y = jump_start_y


                landed = False
                for pad in lilypads:
                    pad_x, pad_y = pad["center"]
                    radius = pad["radius"]

                    dx = player.centerx - pad_x

                    # Only check if horizontally within circle
                    if abs(dx) <= radius:

                        # Calculate surface Y of circle at this X
                        surface_y = pad_y - (radius**2 - dx**2) ** 0.5

                        # If her feet are touching or slightly below surface
                        if player.bottom >= surface_y - 5:
                            player.bottom = surface_y
                            landed = True
                            break
                """
                landed = False
                for pad in lilypads:
                    if player.colliderect(pad["rect"]):
                        landed = True
                        player.bottom = pad["rect"].top
                        break
                """ 

                if not landed:
                    is_falling = True     
                      

            """
            player.y -= 1
            if player.y <= start_position-20:
                is_jumping = False
            """
        if is_falling:
            player.y += fall_speed

            if player.y > HEIGHT:
                is_falling = False
                player.x = 100
                player.y = ground_y
           


        # Check if standing safely on a lily pad
        on_safe_ground = False
        # Check banks
        if player.colliderect(left_bank) or player.colliderect(right_bank):
            on_safe_ground = True

        # Check lily pads
        for pad in lilypads:
            pad_x, pad_y = pad["center"]
            radius = pad["radius"]

            dx = player.centerx - pad_x

            if abs(dx) <= radius:

                surface_y = pad_y - (radius**2 - dx**2) ** 0.5

                if abs(player.bottom - surface_y) <= 5:
                    player.bottom = surface_y
                    on_safe_ground = True
                    break
                    
        
            """ 
            if player.colliderect(pad["rect"]):
                on_safe_ground = True
                break
            """ 
            

        if not is_jumping and not is_falling and not on_safe_ground:
            is_falling = True

        #if player.x > WIDTH - 60:
        if player.colliderect(right_bank):
            return "win"
        


        # DRAW
        screen.fill((140, 190, 220))

        pygame.draw.rect(screen, (120, 180, 100), left_bank)
        pygame.draw.rect(screen, (120, 180, 100), right_bank)

        for pad in lilypads:
            pygame.draw.circle(screen, (90, 160, 90), pad["center"], pad["radius"])

        pygame.draw.rect(screen, (255, 200, 200), player)

        move_text = instruction_font.render(
            "Use <- -> to move | SPACE to jump",
            True,
            (30, 60, 30)
        )
        move_rect = move_text.get_rect(center=(WIDTH // 2, 30))
        screen.blit(move_text, move_rect)

        pygame.display.flip()
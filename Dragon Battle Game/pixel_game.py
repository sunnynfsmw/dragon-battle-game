import json

import pygame
import random
from main import Dragon, Player

player = Player("Hero")
dragon = Dragon("Smaug")
pygame.init()

# WINDOW
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dragon Battle RPG")

clock = pygame.time.Clock()

# FONT
font = pygame.font.SysFont("Arial", 30)

# LOAD IMAGES
background = pygame.image.load("assets/background.png")

player_sprite = pygame.image.load("assets/knight.png")

dragon_sprite = pygame.image.load("assets/dragon.png")

# SCALE IMAGES
background = pygame.transform.scale(background, (800, 600))

player_sprite = pygame.transform.scale(player_sprite, (120, 120))

dragon_sprite = pygame.transform.scale(dragon_sprite, (180, 180))

# COLORS
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (60, 60, 60)

# GAME STATS
player.hp
dragon.hp

running = True

while running:

    # BACKGROUND
    screen.blit(background, (0, 0))

    # HP BAR BACKGROUNDS
    pygame.draw.rect(screen, GRAY, (40, 40, 220, 30))
    pygame.draw.rect(screen, GRAY, (540, 40, 220, 30))

    # HP BARS
    pygame.draw.rect(screen, GREEN, (40, 40, player.hp * 2, 30))
    pygame.draw.rect(screen, RED, (540, 40, dragon.hp * 2, 30))

    # PLAYER + DRAGON
    screen.blit(player_sprite, (100, 300))

    screen.blit(dragon_sprite, (540, 240))

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # ATTACK
            if event.key == pygame.K_a:

                damage = random.randint(10, 20)

                dragon.hp -= damage

                dragon.hp = max(0, dragon.hp)

                # DRAGON ATTACKS BACK
                if dragon.hp > 0:

                    dragon_damage = random.randint(8, 15)

                    player.hp -= dragon_damage

                    player.hp = max(0, player.hp)

            # HEAL
            if event.key == pygame.K_h:

                heal = random.randint(10, 20)

                player.hp += heal

                player.hp = min(100, player.hp)

                # DRAGON ATTACKS AFTER HEAL
                if dragon.hp > 0:

                    dragon_damage = random.randint(8, 15)

                    player.hp -= dragon_damage

                    player.hp = max(0, player.hp)
            if event.key == pygame.K_s:

                # SAVE GAME
                save_data = {
                    "player_hp": player.hp,
                    "dragon_hp": dragon.hp
                }

                with open("savegame.json", "w") as save_file:
                    json.dump(save_data, save_file)
            if event.key == pygame.K_l:

                # LOAD GAME
                try:
                    with open("savegame.json", "r") as save_file:
                        load_data = json.load(save_file)
                        player.hp = load_data.get("player_hp", 100)
                        dragon.hp = load_data.get("dragon_hp", 100)
                except FileNotFoundError:
                    print("No save file found!")   
            if event.key == pygame.K_r:

                # RESTART GAME
                player.hp = 100
                dragon.hp = 100
            if event.key == pygame.K_q:

                # QUIT GAME
                running = False


    # TEXT
    player_text = font.render(
        f"Player HP: {player.hp}",
        True,
        WHITE
    )

    dragon_text = font.render(
        f"Dragon HP: {dragon.hp}",
        True,
        WHITE
    )

    screen.blit(player_text, (40, 80))

    screen.blit(dragon_text, (540, 80))

    # CONTROLS
    controls = font.render(
        "A = Attack   |   H = Heal",
        True,
        
        WHITE
    )
    controls2 = font.render(
        "S = Save   |   L = Load   |   R = Restart   |   Q = Quit",
        True,
        WHITE
    )
    screen.blit(controls, (220, 540))
    screen.blit(controls2, (180, 570))

    # WIN MESSAGE
    if dragon.hp <= 0:

        win_text = font.render(
            "YOU DEFEATED THE DRAGON!",
            True,
            WHITE
        )

        screen.blit(win_text, (180, 160))

    # LOSE MESSAGE
    if player.hp <= 0:

        lose_text = font.render(
            "YOU WERE DEFEATED!",
            True,
            WHITE
        )

        screen.blit(lose_text, (240, 160))

    pygame.display.update()

    clock.tick(60)

pygame.quit()
import pygame
import random
import time
import tkinter as tk
from datetime import datetime
from stats import save_game_result_dodge
from tkinter import messagebox

def start_game(username):

    #date_played
    date_played = datetime.now()


    # Inițializare Pygame
    pygame.init()


    # Dimensiuni ecran
    WIDTH = 600
    HEIGHT = 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge Game")

    # Culori
    WHITE = (255, 255, 255)
    BLUE = (0, 100, 255)
    RED = (255, 50, 50)
    BLACK = (0, 0, 0)
    YELLOW = (255, 255, 0)

    # FPS
    clock = pygame.time.Clock()

    # Jucător
    player_width = 50
    player_height = 50
    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - player_height - 10
    player_speed = 5

    #Enemy default values
    enemy_width = 37
    enemy_height = 37
    enemy_speed = 4

    #Power up default values
    powerup_width = 50
    powerup_height = 50
    powerup_speed = 2

    #Lista de scoruri
    scores = [

    ]
    
    # Lista de inamici
    enemies = [
        {
            "x": random.randint(0, WIDTH - enemy_width),
            "y": 0,
            "speed": enemy_speed
        }
    ]

    #Lista de power-ups
    powerups = [
    
    ]

    # Scor
    score = 0
    last_enemy_added_score = 0
    last_powerup_added_score = 0

    #font
    font = pygame.font.SysFont(None, 36)

    # Jocul rulează
    running = True
    game_won = False

    powerups_unlocked = 0
    start = time.time()
    while running:
        clock.tick(60)

        #Verificam daca scorul este 100:
        if score == 100:
            game_won = True

        # Evenimente
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Taste apăsate
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player_x -= player_speed

        if keys[pygame.K_RIGHT]:
            player_x += player_speed

        # Nu lăsăm jucătorul să iasă din ecran
        if player_x < 0:
            player_x = 0

        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width


        #Mișcăm fiecare inamic
        for enemy in enemies:
            enemy["y"] += enemy["speed"]

            # Dacă inamicul a trecut de partea de jos a ecranului
            if enemy["y"] > HEIGHT:
                enemy["y"] = 0
                enemy["x"] = random.randint(0, WIDTH - enemy_width)
                score += 1
                enemy["speed"] += 0.05
        
        #Miscam fiecare power up
        for powerup in powerups:
            powerup["y"] += powerup["speed"]


        # Adăugăm un inamic nou la fiecare 5 puncte
        if score % 5 == 0 and score != 0 and score != last_enemy_added_score:
            enemies.append({
                "x": random.randint(0, WIDTH - enemy_width),
                "y": 0,
                "speed": enemy_speed
            })
            last_enemy_added_score = score
        
        # Adaugam un powerup nou la fiecare 7 puncte
        if score % 7 == 0 and score != 0 and score != last_powerup_added_score:
            powerups.append({
                "x": random.randint(0, WIDTH - powerup_width),
                "y": 0,
                "speed": powerup_speed
            })
            last_powerup_added_score = score

        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        
        # Verificăm coliziunea cu fiecare inamic
        for enemy in enemies:
            enemy_rect = pygame.Rect(enemy["x"], enemy["y"], enemy_width, enemy_height)

            if player_rect.colliderect(enemy_rect):  #daca enemy rect se suprapune cu player_rect
                running = False
        
        # Verificam coliziunea cu fiecare power up
        for powerup in powerups:
            powerup_rect = pygame.Rect(powerup["x"], powerup["y"], powerup_width, powerup_height)

            if player_rect.colliderect(powerup_rect):
                #marim contorul
                powerups_unlocked += 1
                #facem player_rect mai mic:
                player_width = player_width - 5
                player_height = player_height - 5
                powerups.remove(powerup)
            

        # Desenare
        screen.fill(WHITE)
        # Desenăm jucătorul
        pygame.draw.rect(screen, BLUE, player_rect)

        # Desenăm toți inamicii
        for enemy in enemies:
            enemy_rect = pygame.Rect(enemy["x"], enemy["y"], enemy_width, enemy_height)
            pygame.draw.rect(screen, RED, enemy_rect)
        
        #Desenam toate power up urile:
        for powerup in powerups:
            powerup_rect = pygame.Rect(powerup["x"], powerup["y"], powerup_width, powerup_height)
            pygame.draw.rect(screen, YELLOW, powerup_rect) #pygame.draw deseneaza pe ecran

        # Afișăm scorul
        score_text = font.render(f"Scor: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))  #lipim textul pe ecran

        #Afisam un text pe ecran pentru a anunta jucatorul ca exista power up
        if len(powerups) > 0:
            powerup_text = font.render(f"A YELLOW BLOCK IS IN THE SKY!", True, YELLOW)
            screen.blit(powerup_text, (130, 10)) 

        #Afisam powerup urile deblocate
        score_text = font.render(f"Powerups unlocked: {powerups_unlocked}", True, BLACK)
        screen.blit(score_text, (10, 60))  #lipim textul pe ecran
        
        #Imagine joc castigat
        if game_won == True:
            running = False
            screen.fill(WHITE)

            win_image = pygame.image.load("puppy-thumbs-up.png")
            win_image = pygame.transform.scale(win_image, (WIDTH, HEIGHT))
            screen.blit(win_image, (0,0))
            win_text = font.render(f"Congratulations, you reached 100. You won!!!", True, RED)
            screen.blit(win_text, (50, 40))
            pygame.display.update()

        if running == False and game_won == False:
            screen.fill(WHITE)

            lose_image = pygame.image.load("sad_dog.jpg")
            lose_image = pygame.transform.scale(lose_image, (WIDTH, HEIGHT))
            screen.blit(lose_image, (0,0))
            lose_text_first = font.render(f"YOU LOST...", True, RED)
            screen.blit(lose_text_first,(50, 35))
            lose_text_second = font.render(f"Better luck next time!", True, WHITE)
            screen.blit(lose_text_second, (50, 65))
            pygame.display.update()

        #updatam display ul
        pygame.display.update()  #update la fiecare rulare a while ului, fiecare frame

    end = time.time()
    total_time = int(end - start)

    print(f"{total_time} seconds")
    time.sleep(3)
    pygame.quit()
    
    total_time = total_time - 3

    #Salvam rezultatele folosind functiile din fisierul stats.py
    print("SALVEZ IN DB:", score, total_time, game_won, powerups_unlocked)
    save_game_result_dodge(score=score, duration=total_time, won=game_won, powerups_unlocked=powerups_unlocked, date_played=date_played, user=username)


def click_start():
     #username info
    run = True
    username_info = username_entry.get().strip()
    if not username_info:
        messagebox.showerror("Title of box", "Failed username registration")
        run = False
    menu.destroy()
    if run == True:
        start_game(username_info)

menu = tk.Tk()
menu.geometry("600x400")
menu.title("Menu Dodge Game")

#row configure
menu.rowconfigure(0, weight=1)
menu.rowconfigure(1, weight=1)
menu.rowconfigure(2, weight=1)
menu.rowconfigure(3, weight=1)
menu.rowconfigure(4, weight=1)

#column configure
menu.columnconfigure(0, weight=1)
menu.columnconfigure(1, weight=1)
menu.columnconfigure(2, weight=1)

#title label
welcome_label = tk.Label(menu, text="Welcome to Dodge Game!", font = ("Bold", 17, "bold"), fg="red")
welcome_label.grid(row=0, column=1, pady=10)
#win condition label
win_condition_label = tk.Label(menu, text="You need to reach score 100 to WIN!", font = ("Bold", 16), fg="blue")
win_condition_label.grid(row=1, column=1, pady=10)
#username label
username_label = tk.Label(menu, text="Username", font=("Bold", 14), fg="black")
username_label.grid(row=2, column=1, pady=10)
#username entry
username_entry = tk.Entry(menu, width=20, bd=3)
username_entry.grid(row=3, column=1, pady=10)
#start button
start_button = tk.Button(menu, text="Start", width=15, command=(click_start), fg="black", font=("Arial", 10)) #nu apelam functia aici doar o dam ca referinta
start_button.grid(row=4, column=1, pady=10)


menu.mainloop()




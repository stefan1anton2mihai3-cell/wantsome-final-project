import pygame
import random
import time
import tkinter as tk
from stats import save_game_result_snake
from datetime import datetime
from tkinter import messagebox

pygame.init()

def start_game(username):

    # Constante
    date_played = datetime.now()
    SCREEN_WIDTH = 640
    SCREEN_HEIGHT = 480
    CELL_SIZE = 20
    GRID_WIDTH = SCREEN_WIDTH // CELL_SIZE      # 32 celule pe orizontală
    GRID_HEIGHT = SCREEN_HEIGHT // CELL_SIZE    # 24 celule pe verticală
    FPS = 10
    WIN_CONDITON_SCORE = 800
    TIME_LIMIT = 90
    WIN_CONDITION_FOOD = 10

    # Culori
    BLACK = (0, 0, 0)
    GREEN = (0, 200, 0)
    DARK_GREEN = (0, 150, 0)
    RED = (220, 50, 50)
    YELLOW = (255, 255, 0)
    WHITE = (255, 255, 255)

    # Direcții
    UP = (0, -1)
    DOWN = (0, 1)
    RIGHT = (1, 0)
    LEFT = (-1, 0)

    # Set up
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Snake")
    clock = pygame.time.Clock()

    # Snake list of (x, y) positions - head is index 0
    snake = [(5, 5), (4, 5), (3, 5)]
    direction = RIGHT

    # Funcția spawn food
    def spawn_food():
        while True:
            pos = (
                random.randint(5, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1)
            )

            if pos not in snake and pos != powerup:
                return pos

    # Funcția spawn powerup
    def spawn_powerup():
        while True:
            pos = (
                random.randint(5, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1)
            )

            if pos not in snake and pos != food:
                return pos

    # Initializarea variabilelor
    powerups_eaten = 0
    contor_food = 0
    powerup = None
    food = spawn_food()
    powerup = spawn_powerup()
    last_powerup_added_time = 0
    score = 0
    font = pygame.font.Font(None, 36)
    start_time = time.time()

    running = True
    game_won = False
    while running:

        # Evenimente
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != DOWN:
                    direction = UP
                elif event.key == pygame.K_DOWN and direction != UP:
                    direction = DOWN
                elif event.key == pygame.K_LEFT and direction != RIGHT:
                    direction = LEFT
                elif event.key == pygame.K_RIGHT and direction != LEFT:
                    direction = RIGHT

        # Update head - miscam șarpele
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        # Wall wrapping
        new_head = (new_head[0] % GRID_WIDTH, new_head[1] % GRID_HEIGHT)

        # Adaugam noul cap
        snake.insert(0, new_head)

        ate_food = False

        # Verificam dacă a mancat food
        if new_head == food:
            score += 10
            contor_food += 1
            food = spawn_food()
            ate_food = True

        # Verificam dacă a mancat powerup
        if powerup is not None and new_head == powerup:
            score += 50
            powerup = None
            powerups_eaten += 1

        if not ate_food:
            snake.pop()

        # Powerup din 5 în 5 secunde
        current = int(time.time() - start_time)

        if (current % 5 == 0 and last_powerup_added_time != current and powerup is None):
            powerup = spawn_powerup()
            last_powerup_added_time = current

        # Draw
        screen.fill(BLACK)

        # Draw food
        pygame.draw.rect(
            screen,
            RED,
            (
                food[0] * CELL_SIZE,
                food[1] * CELL_SIZE,
                CELL_SIZE - 1,
                CELL_SIZE - 1
            )
        )

        # Draw power daca nu e None
        if powerup is not None:
            pygame.draw.rect(
                screen,
                YELLOW,
                (
                    powerup[0] * CELL_SIZE,
                    powerup[1] * CELL_SIZE,
                    CELL_SIZE - 1,
                    CELL_SIZE - 1
                )
            )

        # Draw snake
        for i, (sx, sy) in enumerate(snake):
            color = DARK_GREEN if i == 0 else GREEN

            pygame.draw.rect(
                screen,
                color,
                (
                    sx * CELL_SIZE,
                    sy * CELL_SIZE,
                    CELL_SIZE - 1,
                    CELL_SIZE - 1
                )
            )

        # Draw score
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        # Draw time
        time_text = font.render(f"Time: {current}", True, WHITE)
        screen.blit(time_text, (10, 45))

        #Draw contor_powerup
        pygame.draw.rect(screen, YELLOW, (20, 90, 22, 22))
        powerup_text = font.render(f"  {powerups_eaten}", True, YELLOW)
        screen.blit(powerup_text, (45, 90))

        #Draw contor_food
        pygame.draw.rect(screen, RED, (20, 130, 22, 22))
        contor_food_text = font.render(f"  {contor_food}", True, RED)
        screen.blit(contor_food_text, (45, 130))

        #TIME_LIMIT VERIFY:
        if current == TIME_LIMIT:
            game_won = False
            running = False
        
        #WIN CONDITION VERIFY
        if score >= WIN_CONDITON_SCORE and contor_food >= WIN_CONDITION_FOOD:
            game_won = True
            running = False

        #Imagine joc castigat
        if game_won == True:
            screen.fill(WHITE)

            win_image = pygame.image.load("puppy-thumbs-up.png")
            win_image = pygame.transform.scale(win_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
            screen.blit(win_image, (0,0))
            win_text = font.render(f"Congratulations, you reached 1000. You won!!!", True, RED)
            screen.blit(win_text, (50, 40))
            pygame.display.update()
        
        #Imaginne joc pierdut
        if running == False and game_won == False:
            screen.fill(WHITE)

            lose_image = pygame.image.load("sad_dog.jpg")
            lose_image = pygame.transform.scale(lose_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
            screen.blit(lose_image, (0,0))
            lose_text_first = font.render(f"YOU LOST...", True, RED)
            screen.blit(lose_text_first,(50, 35))
            lose_text_second = font.render(f"Better luck next time!", True, WHITE)
            screen.blit(lose_text_second, (50, 65))
            pygame.display.update()

        pygame.display.flip()
        clock.tick(FPS)

    time.sleep(3)
    pygame.quit()

    end_time = time.time()
    total_time = int(end_time - start_time)

    #scade time.sleep()
    total_time = total_time - 3

    if score > 1000:
        score = 1000

        
    print("SALVEZ IN DB:", score, total_time, game_won, contor_food, powerups_eaten)
    save_game_result_snake(score=score, food_eaten=contor_food, won=game_won, duration=total_time, powerups_eaten=powerups_eaten, date_played=date_played, user=username)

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
menu.title("Menu Snake Game")

#row configure
menu.rowconfigure(0, weight=1)
menu.rowconfigure(1, weight=1)
menu.rowconfigure(2, weight=1)
menu.rowconfigure(3, weight=1)
menu.rowconfigure(4, weight=1)
menu.rowconfigure(5, weight=1)
menu.rowconfigure(6, weight=1)
menu.rowconfigure(7, weight=1)

#column configure
menu.columnconfigure(0, weight=1)
menu.columnconfigure(1, weight=1)
menu.columnconfigure(2, weight=1)

#welcome label
welcome_label = tk.Label(menu, text="Welcome to Snake Game!", font = ("Arial", 17, "bold"), fg="black")
welcome_label.grid(row=0, column=1, pady=10)
#win condition label
win_condition_label = tk.Label(menu, text="Score 800 to WIN", font = ("Bold", 16), fg="blue")
win_condition_label.grid(row=1, column=1, pady=10)
#food label
food_label = tk.Label(menu, text="FOOD + 10. You need at least 10", font = ("Bold", 16), fg="red")
food_label.grid(row=2, column=1, pady=10)
#powerup_label
power_up = tk.Label(menu, text="POWERUP +50", font = ("Bold", 16), fg="darkorange",)
power_up.grid(row=3, column=1, pady=10)
#time limit label
time_limit_label = tk.Label(menu, text="90 SECONDS!", font = ("Bold", 16), fg="green")
time_limit_label.grid(row=4, column=1, pady=10)
#username label
username_label = tk.Label(menu, text="Username", font=("Bold", 14), fg="black")
username_label.grid(row=5, column=1, pady=10)
#username entry
username_entry = tk.Entry(menu, width=20, bd=3)
username_entry.grid(row=6, column=1, pady=10)
#start button
start_button = tk.Button(menu, text="Start", width=15, command=(click_start), fg="black", font=("Arial", 10, "bold")) #nu apelam functia aici doar o dam ca referinta
start_button.grid(row=7, column=1, pady=10)
#pady pune spatii intre widget uri

menu.mainloop()
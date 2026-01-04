import pygame
import random
import json
import os
import time

# ---------------- FILES ----------------
LEADERBOARD_FILE = "leaderboard.json"
if not os.path.exists(LEADERBOARD_FILE):
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump({}, f)

with open(LEADERBOARD_FILE) as f:
    leaderboard = json.load(f)

# ---------------- PYGAME ----------------
pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ECHO-STATE : Decision Strike")
clock = pygame.time.Clock()

font = pygame.font.SysFont("consolas", 20)
big_font = pygame.font.SysFont("consolas", 34)

# ---------------- GAME STATE ----------------
PLAYER_SPEED = 6
BULLET_SPEED = 10

enemy_speed = 2
enemy_spawn_rate = 40

player = pygame.Rect(WIDTH//2, HEIGHT-60, 40, 40)
player_hp = 100

bullets = []
enemies = []
boss = None

score = 0
level = 1
username = "PLAYER"

GAME_TIME = 120
start_time = time.time()

choice_timer = 0
CHOICE_INTERVAL = 15  # seconds
choice_active = False

left_choice = {}
right_choice = {}

# ---------------- CLASSES ----------------
class Enemy:
    def __init__(self):
        self.rect = pygame.Rect(random.randint(40, WIDTH-40), -40, 35, 35)
        self.hp = 20 + level * 3

    def move(self):
        self.rect.y += enemy_speed

class Boss:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH//2-90, -160, 180, 120)
        self.hp = 300 + level * 60

    def move(self):
        if self.rect.y < 40:
            self.rect.y += 2

# ---------------- FUNCTIONS ----------------
def new_choice():
    return {
        "enemy_speed": random.randint(1, 3),
        "reward": random.randint(50, 120),
        "spawn_change": random.randint(-10, 10)
    }

def save_score():
    leaderboard[username] = max(score, leaderboard.get(username, 0))
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump(leaderboard, f, indent=2)

# ---------------- MAIN LOOP ----------------
running = True
enemy_spawn_timer = 0

while running:
    clock.tick(60)
    screen.fill((10, 10, 20))

    # ---------- EVENTS ----------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not choice_active:
        if keys[pygame.K_LEFT] and player.x > 0:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] and player.x < WIDTH-player.width:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP] and player.y > 0:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] and player.y < HEIGHT-player.height:
            player.y += PLAYER_SPEED
        if keys[pygame.K_SPACE]:
            if len(bullets) < 6:
                bullets.append(pygame.Rect(player.centerx-3, player.y, 6, 12))

    # ---------- TIMER ----------
    elapsed = int(time.time() - start_time)
    remaining = GAME_TIME - elapsed

    # ---------- CHOICE LOOP ----------
    if elapsed % CHOICE_INTERVAL == 0 and elapsed != 0 and not choice_active:
        choice_active = True
        left_choice = new_choice()
        right_choice = new_choice()

    if choice_active:
        if keys[pygame.K_a]:
            enemy_speed += left_choice["enemy_speed"]
            score += left_choice["reward"]
            enemy_spawn_rate = max(15, enemy_spawn_rate + left_choice["spawn_change"])
            choice_active = False

        if keys[pygame.K_d]:
            enemy_speed += right_choice["enemy_speed"]
            score += right_choice["reward"]
            enemy_spawn_rate = max(15, enemy_spawn_rate + right_choice["spawn_change"])
            choice_active = False

    # ---------- SPAWN ----------
    if not choice_active:
        enemy_spawn_timer += 1
        if enemy_spawn_timer > enemy_spawn_rate:
            enemies.append(Enemy())
            enemy_spawn_timer = 0

    # ---------- MOVE ----------
    for b in bullets[:]:
        b.y -= BULLET_SPEED
        if b.y < 0:
            bullets.remove(b)

    for e in enemies[:]:
        e.move()
        if e.rect.colliderect(player):
            player_hp -= 10
            enemies.remove(e)
        elif e.rect.y > HEIGHT:
            enemies.remove(e)

    # ---------- COLLISION ----------
    for b in bullets[:]:
        for e in enemies[:]:
            if b.colliderect(e.rect):
                e.hp -= 20
                bullets.remove(b)
                if e.hp <= 0:
                    enemies.remove(e)
                    score += 10
                break

    # ---------- BOSS ----------
    if level % 5 == 0 and boss is None:
        boss = Boss()

    if boss:
        boss.move()
        for b in bullets[:]:
            if b.colliderect(boss.rect):
                boss.hp -= 10
                bullets.remove(b)
                score += 3
        if boss.hp <= 0:
            boss = None
            level += 1
            score += 150

    if score // 200 > level:
        level += 1

    # ---------- DRAW ----------
    pygame.draw.rect(screen, (80, 200, 255), player)

    for b in bullets:
        pygame.draw.rect(screen, (255, 255, 0), b)

    for e in enemies:
        pygame.draw.rect(screen, (255, 80, 80), e.rect)

    if boss:
        pygame.draw.rect(screen, (180, 60, 200), boss.rect)
        screen.blit(font.render(f"BOSS HP: {boss.hp}", True, (255,200,255)), (WIDTH//2-70, 10))

    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10,10))
    screen.blit(font.render(f"Level: {level}", True, (255,255,255)), (10,35))
    screen.blit(font.render(f"HP: {player_hp}", True, (255,100,100)), (10,60))
    screen.blit(font.render(f"Time: {remaining}s", True, (255,255,0)), (10,85))

    # ---------- CHOICE UI ----------
    if choice_active:
        pygame.draw.rect(screen, (0, 150, 120), (120, 220, 280, 160), 3)
        pygame.draw.rect(screen, (180, 80, 80), (500, 220, 280, 160), 3)

        screen.blit(big_font.render("MAKE A CHOICE", True, (255,255,255)), (310, 160))

        screen.blit(font.render(f"A: Speed +{left_choice['enemy_speed']}", True, (255,255,255)), (140, 260))
        screen.blit(font.render(f"Reward +{left_choice['reward']}", True, (255,255,255)), (140, 290))

        screen.blit(font.render(f"D: Speed +{right_choice['enemy_speed']}", True, (255,255,255)), (520, 260))
        screen.blit(font.render(f"Reward +{right_choice['reward']}", True, (255,255,255)), (520, 290))

    if player_hp <= 0 or remaining <= 0:
        save_score()
        running = False

    pygame.display.flip()

# ---------------- END SCREEN ----------------
screen.fill((15,15,25))
screen.blit(big_font.render("GAME OVER", True, (255,80,80)), (350, 200))
screen.blit(font.render(f"Final Score: {score}", True, (255,255,255)), (380, 250))

screen.blit(font.render("Leaderboard:", True, (200,200,200)), (50, 300))
y = 330
for i, (u,s) in enumerate(sorted(leaderboard.items(), key=lambda x:x[1], reverse=True)[:5], 1):
    screen.blit(font.render(f"{i}. {u} - {s}", True, (255,255,255)), (50, y))
    y += 30

pygame.display.flip()
pygame.time.wait(5000)
pygame.quit()

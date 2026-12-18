import pygame
import random
import os

# 1. Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Apples")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 32, bold=True)

# 2. Load and Scale Images
# Helper function to load images safely (falls back to colored shapes if files are missing)
def load_and_scale(filename, size, fallback_color):
    if os.path.exists(filename):
        img = pygame.image.load(filename).convert_alpha()
        return pygame.transform.smoothscale(img, size)
    else:
        print(f"Warning: '{filename}' not found. Using placeholder shape.")
        surface = pygame.Surface(size)
        surface.fill(fallback_color)
        return surface

# Adjust these tuples (width, height) if you want the basket or apples bigger/smaller
BASKET_SIZE = (120, 80)
APPLE_SIZE = (45, 45)

basket_img = load_and_scale("basket.png", BASKET_SIZE, (139, 69, 19)) # Brown fallback
apple_img = load_and_scale("apple2.png", APPLE_SIZE, (220, 20, 60))   # Red fallback

# 3. Game Variables
basket_rect = basket_img.get_rect(midbottom=(WIDTH // 2, HEIGHT - 20))
basket_speed = 9

apples = []
apple_speed = 5
spawn_timer = 0
spawn_delay = 45  # Frames between new apples (lower = faster spawns)

score = 0
lives = 3
game_over = False

# 4. Main Game Loop
running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Restart game when pressing R after Game Over
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_r:
                score = 0
                lives = 3
                apples.clear()
                game_over = False

    if not game_over:
        # Basket Movement (Left/Right Arrows or A/D)
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and basket_rect.left > 0:
            basket_rect.x -= basket_speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and basket_rect.right < WIDTH:
            basket_rect.x += basket_speed

        # Spawn new apples
        spawn_timer += 1
        if spawn_timer >= spawn_delay:
            spawn_timer = 0
            random_x = random.randint(20, WIDTH - APPLE_SIZE[0] - 20)
            new_apple = apple_img.get_rect(topleft=(random_x, -APPLE_SIZE[1]))
            apples.append(new_apple)

        # Update apples and check collisions
        for apple in apples[:]:
            apple.y += apple_speed

            # Caught by basket
            if basket_rect.colliderect(apple):
                apples.remove(apple)
                score += 1
                # Slightly increase difficulty every 5 points
                if score % 5 == 0:
                    apple_speed += 0.5

            # Missed (fell off bottom of screen)
            elif apple.top > HEIGHT:
                apples.remove(apple)
                lives -= 1
                if lives <= 0:
                    game_over = True

    # 5. Drawing
    screen.fill((135, 206, 235))  # Sky blue background
    pygame.draw.rect(screen, (34, 139, 34), (0, HEIGHT - 25, WIDTH, 25))  # Grass strip

    # Draw basket and apples
    screen.blit(basket_img, basket_rect)
    for apple in apples:
        screen.blit(apple_img, apple)

    # Draw Score and Lives
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
    screen.blit(score_text, (20, 15))
    screen.blit(lives_text, (WIDTH - 140, 15))

    # Draw Game Over Screen
    if game_over:
        over_text = font.render("GAME OVER! Press 'R' to Restart", True, (200, 0, 0))
        over_rect = over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(over_text, over_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
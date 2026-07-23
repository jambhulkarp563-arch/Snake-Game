import pygame
import random

pygame.init()

# Window
WIDTH, HEIGHT = 600, 400
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Colors
BLACK = (20, 20, 20)
GREEN = (0, 255, 100)
RED = (255, 80, 80)
WHITE = (255, 255, 255)

font = pygame.font.SysFont(None, 35)

# Optional sounds
try:
    eat_sound = pygame.mixer.Sound("eat.wav")
    game_over_sound = pygame.mixer.Sound("gameover.wav")
except:
    eat_sound = None
    game_over_sound = None


def reset_game():
    snake = [(100, 100)]
    direction = (CELL, 0)

    food = (
        random.randrange(0, WIDTH, CELL),
        random.randrange(0, HEIGHT, CELL)
    )

    score = 0
    speed = 4

    return snake, direction, food, score, speed


snake, direction, food, score, speed = reset_game()

running = True
game_over = False


while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_over and event.key == pygame.K_r:
                snake, direction, food, score, speed = reset_game()
                game_over = False

            if not game_over:

                if event.key == pygame.K_UP:
                    direction = (0, -CELL)

                elif event.key == pygame.K_DOWN:
                    direction = (0, CELL)

                elif event.key == pygame.K_LEFT:
                    direction = (-CELL, 0)

                elif event.key == pygame.K_RIGHT:
                    direction = (CELL, 0)

    if not game_over:

        head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        snake.insert(0, head)

        # Eat food
        if head == food:

            if eat_sound:
                eat_sound.play()

            score += 1

            # Increase speed
            speed = 4 + score

            food = (
                random.randrange(0, WIDTH, CELL),
                random.randrange(0, HEIGHT, CELL)
            )

        else:
            snake.pop()

        # Collision
        if (
            head[0] < 0 or
            head[0] >= WIDTH or
            head[1] < 0 or
            head[1] >= HEIGHT or
            head in snake[1:]
        ):
            game_over = True

            if game_over_sound:
                game_over_sound.play()

    screen.fill(BLACK)

    # Draw food
    pygame.draw.rect(
        screen,
        RED,
        (food[0], food[1], CELL, CELL)
    )

    # Draw snake
    for block in snake:
        pygame.draw.rect(
            screen,
            GREEN,
            (block[0], block[1], CELL, CELL)
        )

    # Score
    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(score_text, (10, 10))

    # Game Over
    if game_over:

        over = font.render(
            "GAME OVER",
            True,
            RED
        )

        restart = font.render(
            "Press R to Restart",
            True,
            WHITE
        )

        screen.blit(
            over,
            (220, 150)
        )

        screen.blit(
            restart,
            (180, 200)
        )

    pygame.display.update()
    clock.tick(speed)

pygame.quit()
import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

font = pygame.font.SysFont('Arial', 25)

def draw_snake(snake):
    for pos in snake:
        pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(pos[0], pos[1], CELL_SIZE, CELL_SIZE))

def draw_food(food_pos):
    pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(food_pos[0], food_pos[1], CELL_SIZE, CELL_SIZE))

def game_over(score):
    screen.fill((0, 0, 0))
    msg = font.render(f"O'yin tugadi! Hisob: {score}", True, (255, 255, 255))
    screen.blit(msg, (WIDTH//4, HEIGHT//3))
    pygame.display.flip()
    pygame.time.wait(3000)
    pygame.quit()
    sys.exit()

def main():
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = 'RIGHT'
    food_pos = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
    score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != 'DOWN':
                    direction = 'UP'
                elif event.key == pygame.K_DOWN and direction != 'UP':
                    direction = 'DOWN'
                elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                    direction = 'LEFT'
                elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                    direction = 'RIGHT'

        head_x, head_y = snake[0]

        if direction == 'UP':
            head_y -= CELL_SIZE
        elif direction == 'DOWN':
            head_y += CELL_SIZE
        elif direction == 'LEFT':
            head_x -= CELL_SIZE
        elif direction == 'RIGHT':
            head_x += CELL_SIZE

        new_head = (head_x, head_y)

        if (head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT or new_head in snake):
            game_over(score)

        snake.insert(0, new_head)

        if new_head == food_pos:
            score += 1
            food_pos = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
        else:
            snake.pop()

        screen.fill((0, 0, 0))
        draw_snake(snake)
        draw_food(food_pos)

        score_text = font.render(f"Hisob: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(10)

if __name__ == "__main__":
    main()


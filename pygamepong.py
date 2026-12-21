import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Set up the screen
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Pong")

# Set up colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Set up the paddles
paddle_width = 10
paddle_height = 100
paddle_speed = 9

left_paddle = pygame.Rect(50, screen_height // 2 - paddle_height // 2, paddle_width, paddle_height)
right_paddle = pygame.Rect(screen_width - 50 - paddle_width, screen_height // 2 - paddle_height // 2, paddle_width, paddle_height)

# Set up the ball
ball = pygame.Rect(screen_width // 2 - 15, screen_height // 2 - 15, 30, 30)
ball_speed_x = 7
ball_speed_y = 7

# Set up AI variables
ai_speed = 5

# Set up scores
player_score = 0
computer_score = 0
font = pygame.font.Font(None, 36)

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move the right paddle (controlled by player)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and right_paddle.top > 0:
        right_paddle.y -= paddle_speed
    if keys[pygame.K_DOWN] and right_paddle.bottom < screen_height:
        right_paddle.y += paddle_speed

    # Move the left paddle (controlled by AI)
    if ball.top < left_paddle.y:
        left_paddle.y -= ai_speed
    elif ball.bottom > left_paddle.bottom:
        left_paddle.y += ai_speed

    # Move the ball
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Ball collision with walls
    if ball.top <= 0 or ball.bottom >= screen_height:
        ball_speed_y *= -1
    if ball.left <= 0:
        ball_speed_x *= -1
        player_score  += 1
    if ball.right >= screen_width:
        ball_speed_x *= -1
        computer_score += 1

    # Ball collision with paddles
    if ball.colliderect(left_paddle) or ball.colliderect(right_paddle):
        ball_speed_x *= -1

    # Clear the screen
    screen.fill(BLACK)

    # Draw the paddles and ball
    pygame.draw.rect(screen, WHITE, left_paddle)
    pygame.draw.rect(screen, WHITE, right_paddle)
    pygame.draw.ellipse(screen, WHITE, ball)

    # Draw the scores
    player_text = font.render("Player: " + str(player_score), True, WHITE)
    computer_text = font.render("Computer: " + str(computer_score), True, WHITE)
    screen.blit(player_text, (10, 10))
    screen.blit(computer_text, (screen_width - computer_text.get_width() - 10, 10))

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    pygame.time.Clock().tick(60)

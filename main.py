import pygame
from classes.player import Player
from classes.timing_bar import TimingBar

# Initialize pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Square Game")

# Square properties
square_size = 50
square_color = (0, 255, 0)  # Green

# Create player instance
player = Player(WIDTH // 2 - square_size // 2, HEIGHT // 2 - square_size // 2, square_size, square_color)

# Create timing bar instance
bar_x, bar_y, bar_width, bar_height = 120, 400, 400, 30
bar = TimingBar(bar_x, bar_y, bar_width, bar_height)

# Main loop
running = True
while running:
    dx, dy = 0, 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Calculate accuracy when space is pressed
                accuracy = bar.get_accuracy()
                print(f"Timing accuracy: {accuracy:.2f}")

    # Get pressed keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        dx = -1
    if keys[pygame.K_RIGHT]:
        dx = 1
    if keys[pygame.K_UP]:
        dy = -1
    if keys[pygame.K_DOWN]:
        dy = 1

    # Move player
    player.move(dx, dy)

    # Update timing bar
    bar.update()

    screen.fill((0, 0, 0))  # Clear screen with black
    player.draw(screen)
    bar.draw(screen)
    pygame.display.flip()

pygame.quit()

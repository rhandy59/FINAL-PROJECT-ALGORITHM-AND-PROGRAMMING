import pygame
import random

pygame.init()   
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodger")

background = pygame.image.load("image/background.png").convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

WHITE = (255, 255, 255)

clock = pygame.time.Clock()
FPS = 60


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("image/plane.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 60))
        self.rect = self.image.get_rect()
        self.rect.center = (100, HEIGHT // 2)

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.rect.y -= 7
        if keys[pygame.K_DOWN]:
            self.rect.y += 7

        self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))

class Asteroid(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        img = pygame.image.load("image/asteroid.png").convert_alpha()
        img = pygame.transform.scale(img, (100, 80))   
        angle = random.randint(0, 360)
        self.image = pygame.transform.rotate(img, angle)
        self.rect = self.image.get_rect()
        self.rect.x = WIDTH
        self.rect.y = random.randint(0, HEIGHT - self.rect.height)

    def update(self):
        self.rect.x -= 6
        if self.rect.right < 0:
            self.kill()


all_sprites = pygame.sprite.Group()
asteroids = pygame.sprite.Group()

player = Player()
all_sprites.add(player)

lives = 3
score = 0

font = pygame.font.SysFont(None, 40)

running = True
while running:
    clock.tick(FPS)
    score += 1/FPS

    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    if random.randint(1, 30) == 1:
        new_asteroid = Asteroid()
        all_sprites.add(new_asteroid)
        asteroids.add(new_asteroid)

    all_sprites.update()


    if pygame.sprite.spritecollide(player, asteroids, True):
        lives -= 1
        print("Gotcha! Lives left:", lives)
        if lives <= 0:
            print("Hit! Game Over.")
            running = False
        
    screen.blit(background, (0, 0))
    all_sprites.draw(screen)

    score_text = font.render(f"Score: {int(score)}", True, WHITE)
    lives_text = font.render(f"Lives: {lives}", True, WHITE)

    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 50))

    pygame.display.flip()

pygame.quit()

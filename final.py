import pygame
import random

pygame.init()   
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodger")

background = pygame.image.load("image/background.png").convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))




class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("image/plane.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 60))
        self.rect = self.image.get_rect()
        self.rect.center = (100, HEIGHT // 2)

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.rect.y -= 7
        if keys[pygame.K_s]:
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
class Explosion(pygame.sprite.Sprite):
    def __init__(self, center):
        super().__init__()
        self.frames = []
        for i in range(1, 6):  
            img = pygame.image.load(f"image/explosion.png").convert_alpha()
            img = pygame.transform.scale(img, (80, 80))
            self.frames.append(img)
        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(center=center)
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 50  

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_rate:
            self.last_update = now
            self.frame_index += 1
            if self.frame_index >= len(self.frames):
                self.kill()
            else:
                self.image = self.frames[self.frame_index]
class PowerUp(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("image/dollar.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()
        self.rect.x = WIDTH
        self.rect.y = random.randint(0, HEIGHT - self.rect.height)

    def update(self):
        self.rect.x -= 5
        if self.rect.right < 0:
            self.kill()


all_sprites = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
powerups = pygame.sprite.Group()

player = Player()
all_sprites.add(player)

lives = 3
score = 0

font = pygame.font.SysFont(None, 40)

WHITE = (255, 255, 255)

Score = pygame.time.Clock()
FPS = 90

running = True
while running:
    Score.tick(FPS)
    score += 1/FPS

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if random.randint(1, 400) == 1:
        new_powerup = PowerUp()
        all_sprites.add(new_powerup)
        powerups.add(new_powerup)


    if random.randint(1, 30) == 1:
        new_asteroid = Asteroid()
        all_sprites.add(new_asteroid)
        asteroids.add(new_asteroid)

    all_sprites.update()

    if pygame.sprite.spritecollide(player, asteroids, True):
        lives -= 1
        explosion = Explosion(player.rect.center)
        all_sprites.add(explosion)
        print("Gotcha! Lives left:", lives)
        if lives <= 0:
            print("Hit! Game Over.")
            running = False

    if pygame.sprite.spritecollide(player, powerups, True):
        lives += 1
        print("Power-up collected! Lives:", lives)

    
    screen.blit(background, (0, 0))
    all_sprites.draw(screen)

    score_text = font.render(f"Score: {int(score)}", True, WHITE)
    lives_text = font.render(f"Lives: {lives}", True, WHITE)

    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 50))

    pygame.display.flip()

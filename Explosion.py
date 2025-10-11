import pygame


class Explosion:
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        self.img = pygame.image.load("Explosion.png").convert_alpha()
        self.img = pygame.transform.scale(self.img, (radius * 2, radius * 2))
        self.timer = 0
        self.alive = True

    def display(self, screen):
        screen.blit(self.img, (self.x - self.radius, self.y - self.radius))

    def update_timer_and_status(self):
        self.timer += 1
        if self.timer >= self.radius / 2:
            self.alive = False

    def update(self, screen):
        self.update_timer_and_status()
        self.display(screen)

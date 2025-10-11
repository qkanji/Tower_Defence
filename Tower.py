import pygame
from Projectile import Projectile
from Explosion import Explosion


def rotate_a_point_180(point, origin):
    return [int(origin[0] - point[0] + origin[0]), int(origin[1] - point[1] + origin[1])]


class Tower:
    def __init__(self, pixel_x, pixel_y, health, fire, mouse, fire_rate, list_of_enemies):
        self.x = pixel_x
        self.y = pixel_y
        self.projectiles = []
        self.shoot_timer = 0
        self.fire_rate_in_frames = fire_rate
        self.health = health
        self.font_size = 40
        self.font = pygame.font.SysFont(None, self.font_size)
        self.black = (25, 25, 25)
        self.fire = fire
        self.mouse_active = False
        self.mouse = mouse
        self.list_enemies = list_of_enemies
        self.list_explosion = []

    def display(self, screen):
        pygame.draw.circle(screen, (0, 255, 0), (self.x, self.y), 35)
        img = self.font.render(str(self.health), True, self.black)
        screen.blit(img, (self.x - img.get_width() / 2, self.y - img.get_height() / 2))

    def fire_if_needed(self):
        self.shoot_timer += 1
        if self.shoot_timer >= self.fire_rate_in_frames:
            self.shoot_timer = 0
            if self.mouse == "r":
                new_pos = rotate_a_point_180(pygame.mouse.get_pos(), (self.x, self.y))
                self.projectiles.append(Projectile((self.x, self.y), new_pos, self.list_enemies, True))
                self.projectiles.append(Projectile((self.x, self.y), new_pos, self.list_enemies, False))
            else:
                target = pygame.mouse.get_pos()
                self.projectiles.append(Projectile((self.x, self.y), target, self.list_enemies, True))
                self.projectiles.append(Projectile((self.x, self.y), target, self.list_enemies, False))

    def do_damage(self, number):
        self.health -= number

    def check_manual_fire(self):
        if pygame.mouse.get_pressed()[0]:
            if not self.mouse_active:
                self.mouse_active = True
                self.shoot_timer = 0
                if self.mouse == "r":
                    new_pos = rotate_a_point_180(pygame.mouse.get_pos(), (self.x, self.y))
                    self.projectiles.append(Projectile((self.x, self.y), new_pos, self.list_enemies, True))
                    self.projectiles.append(Projectile((self.x, self.y), new_pos, self.list_enemies, False))
                else:
                    target = pygame.mouse.get_pos()
                    self.projectiles.append(Projectile((self.x, self.y), target, self.list_enemies, True))
                    self.projectiles.append(Projectile((self.x, self.y), target, self.list_enemies, False))
            elif self.shoot_timer >= self.fire_rate_in_frames:
                self.shoot_timer = 0
                if self.mouse == "r":
                    new_pos = rotate_a_point_180(pygame.mouse.get_pos(), (self.x, self.y))
                    self.projectiles.append(Projectile((self.x, self.y), new_pos, self.list_enemies, True))
                    self.projectiles.append(Projectile((self.x, self.y), new_pos, self.list_enemies, False))
                else:
                    target = pygame.mouse.get_pos()
                    self.projectiles.append(Projectile((self.x, self.y), target, self.list_enemies, True))
                    self.projectiles.append(Projectile((self.x, self.y), target, self.list_enemies, False))
            self.shoot_timer += 1
        else:
            self.mouse_active = False

    def update(self, screen):
        for e in self.list_explosion:
            e.update(screen)
            if e.alive is False:
                self.list_explosion.remove(e)
        for p in self.projectiles:
            p.update(screen)
            if p.alive is False:
                self.list_explosion.append(Explosion(p.now_x, p.now_y, p.explo_radi))
                self.projectiles.remove(p)
        if self.fire == "a":
            self.fire_if_needed()
        if self.fire == "c":
            self.check_manual_fire()
        self.display(screen)

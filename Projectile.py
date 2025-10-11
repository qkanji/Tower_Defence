import pygame
import math


def rotate_a_point_90(point, origin, left):
    if left:
        return [int(point[1] * -1 + origin[1] + origin[0]), int(point[0] - origin[0] + origin[1])]
    else:
        return [int(point[1] - origin[1] + origin[0]), int(point[0] * -1 + origin[0] + origin[1])]


class Projectile:
    def __init__(self, spawn_pos, target_pos, list_of_enemies, left_or_not):
        self.spawn_x = spawn_pos[0]
        self.spawn_y = spawn_pos[1]
        self.target_x = target_pos[0]
        self.target_y = target_pos[1]
        self.now_x = self.spawn_x
        self.now_y = self.spawn_y
        self.vel_x = 0
        self.vel_y = 0
        self.accel_x = 0
        self.accel_y = 0
        self.speed = 0.9
        self.list_enemies = list_of_enemies
        self.alive = True
        self.explo_radi = 75
        self.init_vel(left_or_not)

    def init_vel(self, left):
        x, y = rotate_a_point_90((self.target_x, self.target_y), (self.spawn_x, self.spawn_y), left)
        x_diff = self.now_x - x
        y_diff = self.now_y - y
        h_len = math.sqrt(x_diff ** 2 + y_diff ** 2)
        ratio = 0.1 / h_len
        self.vel_x = x_diff * ratio
        self.vel_y = y_diff * ratio

    def check_maxed_out(self):
        h_len = math.sqrt(self.vel_x ** 2 + self.vel_y ** 2)
        ratio = 2 / h_len
        self.vel_x *= ratio
        self.vel_y *= ratio

    def move(self):
        self.now_x += self.vel_x
        self.now_y += self.vel_y
        self.vel_x += self.accel_x
        self.vel_y += self.accel_y
        self.calculate_acceleration()

    def calculate_turn_power(self):
        return 10 / math.dist((self.now_x, self.now_y), (self.target_x, self.target_y)) + 0.03

    def calculate_acceleration(self):
        x_diff = self.target_x - self.now_x
        y_diff = self.target_y - self.now_y
        h_len = math.sqrt(x_diff ** 2 + y_diff ** 2)
        ratio = self.calculate_turn_power() / h_len
        new_x = x_diff * ratio
        new_y = y_diff * ratio
        self.accel_x = new_x
        self.accel_y = new_y
        self.check_maxed_out()

    def display(self, screen):
        pygame.draw.circle(screen, (0, 0, 255), (self.now_x, self.now_y), 5)

    def check_kill(self):
        for enemy in self.list_enemies:
            if math.dist((enemy.x, enemy.y), (self.now_x, self.now_y)) <= 20:
                return False
        return True

    def explode(self):
        for enemy in self.list_enemies:
            if math.dist((enemy.x, enemy.y), (self.now_x, self.now_y)) <= 75:
                enemy.do_damage(1)

    def check_hit_mouse(self):
        if math.dist((self.now_x, self.now_y), (self.target_x, self.target_y)) <= 2:
            return False
        return True

    def update_status(self):
        if not self.check_kill() or not self.check_hit_mouse():
            self.explode()
            self.alive = False

    def update(self, screen):
        self.move()
        self.update_status()
        self.display(screen)

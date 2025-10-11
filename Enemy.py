import math
import pygame


class Enemy:
    def __init__(self, waypoints, grid_size, waypoint_index, attack_rate, color=(255, 0, 0)):
        self.go_to_waypoint_index = waypoint_index
        start_pos = waypoints[self.go_to_waypoint_index]
        self.x = start_pos[0] * grid_size + grid_size / 2
        self.y = start_pos[1] * grid_size + grid_size / 2
        self.color = color
        self.grid_size = grid_size
        self.waypoints = waypoints
        self.go_to_waypoint_pixels = (self.waypoints[self.go_to_waypoint_index][0] * self.grid_size + self.grid_size / 2,
                                      self.waypoints[self.go_to_waypoint_index][1] * self.grid_size + self.grid_size / 2)
        self.health = 6
        self.timer = 0
        self.font_size = 40
        self.font = pygame.font.SysFont(None, self.font_size)
        self.black = (25, 25, 25)
        self.attack_rate = attack_rate
        self.attack_distance = 90

    def display(self, screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y), 15)
        img = self.font.render(str(self.health), True, self.black)
        screen.blit(img, (self.x - img.get_width() / 2, self.y - img.get_height() / 2))

    def reached_waypoint(self):
        if round(self.x) != (self.waypoints[self.go_to_waypoint_index][0] * self.grid_size + self.grid_size / 2):
            return False
        elif round(self.y) != (self.waypoints[self.go_to_waypoint_index][1] * self.grid_size + self.grid_size / 2):
            return False
        return True

    def move(self):
        if self.reached_waypoint():
            self.go_to_waypoint_index = (self.go_to_waypoint_index + 1) % len(self.waypoints)
            self.go_to_waypoint_pixels = (self.waypoints[self.go_to_waypoint_index][0] * self.grid_size + self.grid_size / 2,
                                          self.waypoints[self.go_to_waypoint_index][1] * self.grid_size + self.grid_size / 2)
            return
        if round(self.x) != self.go_to_waypoint_pixels[0]:
            difference = self.go_to_waypoint_pixels[0] - self.x
            self.x += difference / abs(difference) * (0.3 + (6 - self.health) * 0.05)
        if round(self.y) != self.go_to_waypoint_pixels[1]:
            difference = self.go_to_waypoint_pixels[1] - self.y
            self.y += difference / abs(difference) * (0.3 + (6 - self.health) * 0.05)

    def do_damage_if_can(self, tower):
        if math.dist((tower.x, tower.y), (self.x, self.y)) <= self.attack_distance:
            self.timer += 1
            if self.timer >= self.attack_rate:
                self.timer = 0
                tower.do_damage(1)

    def update(self, screen, tower):
        if self.health > 0:
            self.display(screen)
            self.move()
            self.do_damage_if_can(tower)
            return True
        else:
            return "dead"

    def do_damage(self, number):
        self.health -= number

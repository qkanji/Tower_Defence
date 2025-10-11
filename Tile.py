import random
import time

import pygame


def choose_img(side_requirements, all_rotated_blocks):
    type_is_grass = True
    for i in side_requirements:
        if i != ".G.":
            type_is_grass = False
    if type_is_grass:
        return {"Type": "Grass", "Rotation": random.randint(0, 3), "Sides": ["GGG", "GGG", "GGG", "GGG"]}
    good_options = []
    for option in all_rotated_blocks:
        option_sides = option["Sides"]
        good = True
        for j in range(len(option_sides)):
            for k in range(len(option_sides[j])):
                if side_requirements[j][k] == ".":
                    continue
                if not option_sides[j][k] == side_requirements[j][k]:
                    good = False
                    break
            if not good:
                break
        if good:
            good_options.append(option)
    return random.choice(good_options)


class Tile:
    def __init__(self, grid_x:int, grid_y:int, grid_size:int, side_requirements:list, block_info:dict):
        self.gridX = grid_x
        self.gridY = grid_y
        self.gridSize = grid_size
        all_rotated_blocks = []
        for key in block_info.keys():
            for rotate in range(4):
                if key == "Grass" and rotate != 0:
                    continue
                sides = block_info[key]
                sides_num = len(sides)
                new_sides = [sides[(x - rotate) % sides_num] for x in range(sides_num)]
                new_dict = {"Type": key,
                            "Rotation": rotate,
                            "Sides": new_sides}
                all_rotated_blocks.append(new_dict)
        dict_of_info = choose_img(side_requirements, all_rotated_blocks)
        self.rotation = dict_of_info["Rotation"]
        self.sides = dict_of_info["Sides"]
        img = pygame.image.load("Images/" + dict_of_info["Type"] + ".png").convert()
        self.img = pygame.transform.rotate(img, self.rotation * -90).convert()
        self.img = pygame.transform.scale(self.img, (40, 40))

    def display(self, screen):
        screen.blit(self.img, (self.gridX * self.gridSize, self.gridY * self.gridSize, self.gridSize, self.gridSize))

    def update(self, screen):
        self.display(screen)

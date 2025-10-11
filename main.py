# To do: 2 player game side by side, first one to win the level gains a point, at the end player with most points wins
import time
import pygame
from Tile import Tile
from Enemy import Enemy
from Tower import Tower

SCREEN_SIZE = 800
GAMEBOARD_SIZE = 20
red = (255, 0, 0)
green = (0, 255, 0)
black = (25, 25, 25)
white = (200, 200, 200)
text_size = 175

if __name__ == "__main__":
    pygame.init()
    pygame.mixer.init()
    pygame.display.set_caption("Tower Defence By: Qayim")

else:
    quit()

kill_mus = False
gridSize = SCREEN_SIZE // GAMEBOARD_SIZE
screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
pygame.event.get()
font = pygame.font.SysFont(None, text_size)
half_font = pygame.font.SysFont(None, round(text_size / 2))
quarter_font = pygame.font.SysFont(None, round(text_size / 4))
win_img = half_font.render("You Win! :-)", True, green)
time_image = None
time_image_position_x = None
time_image_position_y = SCREEN_SIZE / 2 + gridSize / 2
game_over_you_win = False
lose_img = font.render("You Lose! :-(", True, red)
win_position_x = SCREEN_SIZE / 2 - win_img.get_width() / 2
win_position_y = SCREEN_SIZE / 2 - win_img.get_height()
lose_position_x = SCREEN_SIZE / 2 - lose_img.get_width() / 2
position_y = SCREEN_SIZE / 2 - win_img.get_height() / 2
bonus_img = quarter_font.render("Bonus Level!", True, black, green)
bonus_positionx = SCREEN_SIZE / 2 - bonus_img.get_width() / 2
bonus_positiony = 25
level = 0
list_of_enemies = []
waypoints = []
tower = Tower(None, None, None, None, None, None, None)
grid = []

level_info = [None,
              {"enemy indexes": [0, 1, 2, 3, 4],
               "tower position gridx": 9,
               "tower position gridy": 9,
               "waypoints_2 for map generation": [(3, 3), (10, 3), (10, 10), (7, 10), (7, 7), (14, 7), (14, 14), (3, 14)],
               "enemy attack interval": 500,
               "tower health": 10,
               "tower fire rate": 150},
              {"enemy indexes": [0, 1, 2, 3, 4, 5],
               "tower position gridx": 10,
               "tower position gridy": 10,
               "waypoints_2 for map generation": [(1, 8), (8, 8), (8, 1), (11, 1), (11, 8), (18, 8), (18, 11), (11, 11), (11, 18), (8, 18), (8, 11), (1, 11)],
               "enemy attack interval": 75,
               "tower health": 4,
               "tower fire rate": 150},
              {"enemy indexes": [0, 1, 5, 7, 11, 16, 18, 21, 27, 29, 31, 33, 36],
               "tower position gridx": 4,
               "tower position gridy": 4,
               "waypoints_2 for map generation": [(2, 2), (14, 2), (14, 3), (16, 3), (16, 2), (18, 2), (18, 5), (15, 5), (15, 8), (13, 8), (13, 10), (14, 10), (14, 12), (11, 12), (11, 6), (12, 6), (12, 4), (9, 4), (9, 7), (7, 7), (7, 5), (5, 5), (5, 6), (4, 6), (4, 8), (5, 8), (5, 9), (9, 9), (9, 11), (4, 11), (4, 13), (9, 13), (9, 15), (5, 15), (5, 16), (3, 16), (3, 15), (2, 15)],
               "enemy attack interval": 175,
               "tower health": 12,
               "tower fire rate": 150},
              {"enemy indexes": [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28],
               "tower position gridx": 14,
               "tower position gridy": 7,
               "waypoints_2 for map generation": [(12, 2), (15, 2), (15, 7), (18, 7), (18, 16), (15, 16), (15, 18), (4, 18), (4, 14), (1, 14), (1, 9), (3, 9), (3, 11), (6, 11), (6, 16), (13, 16), (13, 14), (16, 14), (16, 9), (14, 9), (14, 12), (12, 12), (12, 7), (10, 7), (10, 14), (8, 14), (8, 7), (1, 7), (1, 5), (12, 5)],
               "enemy attack interval": 400,
               "tower health": 12,
               "tower fire rate": 150},
              {"enemy indexes": [0, 2, 3, 4, 5, 8, 9],
               "tower position gridx": 10,
               "tower position gridy": 10,
               "waypoints_2 for map generation": [(3, 3), (5, 3), (5, 14), (14, 14), (14, 5), (8, 5), (8, 11), (11, 11), (11, 8), (3, 8)],
               "enemy attack interval": 400,
               "tower health": 12,
               "tower fire rate": 150},
              {"enemy indexes": [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28],
               "tower position gridx": 14,
               "tower position gridy": 7,
               "waypoints_2 for map generation": [(12, 2), (15, 2), (15, 7), (18, 7), (18, 16), (15, 16), (15, 18), (4, 18), (4, 14), (1, 14), (1, 9), (3, 9), (3, 11), (6, 11), (6, 16), (13, 16), (13, 14), (16, 14), (16, 9), (14, 9), (14, 12), (12, 12), (12, 7), (10, 7), (10, 14), (8, 14), (8, 7), (1, 7), (1, 5), (12, 5)],
               "enemy attack interval": 400,
               "tower health": 100,
               "tower fire rate": 1}]

block_info = {"Grass": ["GGG", "GGG", "GGG", "GGG"],
              "Corner": ["GGG", "GPG", "GPG", "GGG"],
              "Straight": ["GGG", "GPG", "GGG", "GPG"],
              "Intersection": ["GPG", "GPG", "GPG", "GPG"]}

last_level = len(level_info) - 1


def level_up(level_up_music=True):
    if level_up_music and music_enabled:
        normal_music.stop()
        level_complete_music.play(1)
        time.sleep(6)
        level_complete_music.stop()
        normal_music.play(-1)
    global level, list_of_enemies, tower, waypoints, grid
    level += 1
    if level > last_level:
        return "game over"
    waypoints = generate_map(level_info[level]["waypoints_2 for map generation"])
    list_of_enemies = []
    for i in range(len(level_info[level]["enemy indexes"])):
        x = level_info[level]["enemy indexes"][i]
        list_of_enemies.append(Enemy(waypoints, gridSize, x, level_info[level]["enemy attack interval"]))
    tower = Tower(level_info[level]["tower position gridx"] * gridSize,
                  level_info[level]["tower position gridy"] * gridSize, level_info[level]["tower health"], fire, mouse, level_info[level]["tower fire rate"], list_of_enemies)
    if level == last_level:
        return "time done"


def display():
    pygame.draw.rect(screen, black, (0, 0, SCREEN_SIZE, SCREEN_SIZE))
    for x in range(GAMEBOARD_SIZE):
        for y in range(GAMEBOARD_SIZE):
            grid[x][y].display(screen)
    tower.display(screen)
    for enemy in list_of_enemies:
        enemy.update(screen, tower)

def update():
    global list_of_enemies, font, red, screen, time_image, game_end, game_over_you_win, win_position_y, time_image_position_x, time_image_position_y
    if not game_over_you_win:
        if len(list_of_enemies) > 0:
            if tower.health > 0:
                for x in range(GAMEBOARD_SIZE):
                    for y in range(GAMEBOARD_SIZE):
                        grid[x][y].update(screen)
                for enemy in list_of_enemies:
                    if enemy.update(screen, tower) == "dead":
                        list_of_enemies.remove(enemy)
                tower.update(screen)
                if level == last_level:
                    screen.blit(bonus_img, (bonus_positionx, bonus_positiony))
                pygame.display.flip()
            else:
                pygame.draw.rect(screen, black, (0, 0, SCREEN_SIZE, SCREEN_SIZE))
                screen.blit(lose_img, (lose_position_x, position_y))
                pygame.display.flip()
        else:
            level_ans = level_up()
            if level_ans == "time done":
                pygame.mixer.stop()
                game_end = time.time()
                time_image = quarter_font.render(f"Time without bonus level: {round(game_end - game_start)} seconds", True, (100, 200, 25))
                time_image_position_x = SCREEN_SIZE / 2 - time_image.get_width() / 2
            elif level_ans == "game over":
                game_over_you_win = True
    else:
        pygame.draw.rect(screen, black, (0, 0, SCREEN_SIZE, SCREEN_SIZE))
        screen.blit(win_img, (win_position_x, win_position_y))
        screen.blit(time_image, (time_image_position_x, time_image_position_y))
        pygame.display.flip()


tile_image = pygame.transform.scale(pygame.image.load("Grass.jpg"), (gridSize, gridSize))

path_image = pygame.transform.scale(pygame.image.load("Path.jpg"), (gridSize, gridSize))


def generate_map(waypoints_2):
    global grid
    requirements = [[None for _ in range(GAMEBOARD_SIZE)] for _ in range(GAMEBOARD_SIZE)] # This was the bug fixed from last time. Bug was each nested list was referencing the other nested list. Previous code was : [[None] * GAMEBOARD_SIZE] * GAMEBOARD_SIZE
    waypoints_2.append(waypoints_2[0])
    better_waypoints = [waypoints_2[0]]
    for i in range(len(waypoints_2) - 1):
        start_waypoint = waypoints_2[i]
        end_waypoint = waypoints_2[i + 1]
        x = start_waypoint[0]
        step = 1
        if start_waypoint[1] > end_waypoint[1]:
            step = -1
        for y in range(start_waypoint[1] + step, end_waypoint[1] + step, step):
            prev_x = x
            prev_y = y - step
            prev_index = (step + 1)
            now_index = (prev_index + 2) % 4
            if requirements[prev_x][prev_y] is None:
                requirements[prev_x][prev_y] = [".G."] * 4
            requirements[prev_x][prev_y][prev_index] = ".P."
            if requirements[x][y] is None:
                requirements[x][y] = [".G."] * 4
            requirements[x][y][now_index] = ".P."
        y = end_waypoint[1]
        if (x, y) != waypoints_2[i]:
            better_waypoints.append((x, y))
        new_current_waypoint = (x, y)
        step = 1
        if start_waypoint[0] > end_waypoint[0]:
            step = -1
        for x in range(start_waypoint[0] + step, end_waypoint[0] + step, step):
            prev_x = x - step
            prev_y = y
            prev_index = (step + 4) % 4
            now_index = (prev_index + 2) % 4
            if requirements[prev_x][prev_y] is None:
                requirements[prev_x][prev_y] = [".G."] * 4
            requirements[prev_x][prev_y][prev_index] = ".P."
            if requirements[x][y] is None:
                requirements[x][y] = [".G."] * 4
            requirements[x][y][now_index] = ".P."
        if (x, y) != new_current_waypoint:
            better_waypoints.append((x, y))
    grid = [[Tile(x, y, gridSize, [".G.", ".G.", ".G.", ".G."] if (requirements[x][y] is None) else requirements[x][y], block_info) for y in range(GAMEBOARD_SIZE)] for x in range(GAMEBOARD_SIZE)]
    return better_waypoints


pygame.draw.rect(screen, black, (0, 0, SCREEN_SIZE, SCREEN_SIZE))

welcome_img = quarter_font.render("Welcome to Tower Defense!", True, white)
welcome_img_2 = quarter_font.render("Press Enter / Return to continue to the options.", True, white)
screen.blit(welcome_img, (round(SCREEN_SIZE / 2 - welcome_img.get_width() / 2), round(SCREEN_SIZE / 2 - welcome_img.get_height())))
screen.blit(welcome_img_2, (round(SCREEN_SIZE / 2 - welcome_img_2.get_width() / 2), round(SCREEN_SIZE / 2)))
pygame.display.flip()

pausing = True

while pausing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                pygame.quit()
                quit()
            elif event.key == pygame.K_RETURN:
                pausing = False
                break

pygame.draw.rect(screen, black, (0, 0, SCREEN_SIZE, SCREEN_SIZE))

fire_img = quarter_font.render("Do you want it to fire automatically or", True, white)
fire_img_2 = quarter_font.render("you control the fire with your mouse clicks?", True, white)
fire_img_3 = quarter_font.render("Press A for automatic or C for click to shoot.", True, white)
screen.blit(fire_img, (round(SCREEN_SIZE / 2 - fire_img.get_width() / 2), round(SCREEN_SIZE / 2 - fire_img.get_height() - fire_img_2.get_height() / 2)))
screen.blit(fire_img_2, (round(SCREEN_SIZE / 2 - fire_img_2.get_width() / 2), round(SCREEN_SIZE / 2 - fire_img_2.get_height() / 2)))
screen.blit(fire_img_3, (round(SCREEN_SIZE / 2 - fire_img_3.get_width() / 2), round(SCREEN_SIZE / 2 + fire_img_3.get_height() / 2 + fire_img_2.get_height() / 2)))
pygame.display.flip()

pausing = True

while pausing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                pygame.quit()
                quit()
            elif event.key == pygame.K_a:
                fire = "a"
                pausing = False
                break
            elif event.key == pygame.K_c:
                fire = "c"
                pausing = False
                break

pygame.draw.rect(screen, black, (0, 0, SCREEN_SIZE, SCREEN_SIZE))


mouse_img = quarter_font.render("Do you want the bullets to go to where your mouse is", True, white)
mouse_img_2 = quarter_font.render("or a 180 degree rotation from there?", True, white)
mouse_img_3 = quarter_font.render("Press M for go to mouse or R for rotate 180.", True, white)
screen.blit(mouse_img, (round(SCREEN_SIZE / 2 - mouse_img.get_width() / 2), round(SCREEN_SIZE / 2 - mouse_img.get_height() - mouse_img_2.get_height() / 2)))
screen.blit(mouse_img_2, (round(SCREEN_SIZE / 2 - mouse_img_2.get_width() / 2), round(SCREEN_SIZE / 2 - mouse_img_2.get_height() / 2)))
screen.blit(mouse_img_3, (round(SCREEN_SIZE / 2 - mouse_img_3.get_width() / 2), round(SCREEN_SIZE / 2 + mouse_img_3.get_height() / 2 + mouse_img_2.get_height() / 2)))
pygame.display.flip()

pausing = True

while pausing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                pygame.quit()
                quit()
            elif event.key == pygame.K_m:
                mouse = "m"
                pausing = False
                break
            elif event.key == pygame.K_r:
                mouse = "r"
                pausing = False
                break


pygame.draw.rect(screen, black, (0, 0, SCREEN_SIZE, SCREEN_SIZE))

can_end_img = quarter_font.render("You can end the game at any time", True, white)
can_end_img_2 = quarter_font.render("by pressing Q or closing the window.", True, white)
can_end_img_3 = quarter_font.render("Press Enter / Return to continue then S to start.", True, white)
screen.blit(can_end_img, (round(SCREEN_SIZE / 2 - can_end_img.get_width() / 2), round(SCREEN_SIZE / 2 - can_end_img.get_height() - can_end_img_2.get_height() / 2)))
screen.blit(can_end_img_2, (round(SCREEN_SIZE / 2 - can_end_img_2.get_width() / 2), round(SCREEN_SIZE / 2 - can_end_img_2.get_height() / 2)))
screen.blit(can_end_img_3, (round(SCREEN_SIZE / 2 - can_end_img_3.get_width() / 2), round(SCREEN_SIZE / 2 + can_end_img_3.get_height() / 2 + can_end_img_2.get_height() / 2)))
pygame.display.flip()

pausing = True

while pausing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                pygame.quit()
                quit()
            elif event.key == pygame.K_RETURN:
                pausing = False
                break

music_enabled = False
if music_enabled:
    normal_music = pygame.mixer.Sound("01 Running About.mp3")
    level_complete_music = pygame.mixer.Sound("06 Level Complete.mp3")

level_up(False)

display()

screen.blit(quarter_font.render("Press S to start", True, black, green), (bonus_positionx, bonus_positiony))

pygame.display.flip()

pausing = True

while pausing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                pygame.quit()
                quit()
            elif event.key == pygame.K_s:
                pausing = False
                break

good = True

game_start = time.time()
game_end = None

clock = pygame.time.Clock()

if music_enabled:
    normal_music.play(-1)

while good:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            good = False
            break
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                good = False
                break
    update()
    clock.tick(555)

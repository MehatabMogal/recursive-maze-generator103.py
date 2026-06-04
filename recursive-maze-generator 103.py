import random

WIDTH = 22
HEIGHT = 13

maze = [['#' for _ in range(WIDTH)] for _ in range(HEIGHT)]

def carve(x, y):
    maze[y][x] = ' '

    directions = [(0, -2), (2, 0), (0, 2), (-2, 0)]
    random.shuffle(directions)

    for dx, dy in directions:
        nx, ny = x + dx, y + dy

        if 1 <= nx < WIDTH - 1 and 1 <= ny < HEIGHT - 1:
            if maze[ny][nx] == '#':
                maze[y + dy // 2][x + dx // 2] = ' '
                carve(nx, ny)

carve(1, 1)

maze[1][1] = 'S'  # Start
maze[HEIGHT - 2][WIDTH - 2] = 'E'  # End

for row in maze:
    print(''.join(row))
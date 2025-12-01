MAZE_RAW = [
    "##########",
    "#S   #   #",
    "# ##   # #",
    "#    ##  #",
    "#### ### #",
    "#      #E#",
    "##########",
]

def maze_to_grid(maze_raw):
    return [list(row) for row in maze_raw]

def find_start_end(grid):
    start = None
    end = None
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == "S":
                start = (r, c)
            elif val == "E":
                end = (r, c)
    return start, end

def print_maze_with_player(grid, player_pos):
    pr, pc = player_pos
    for r, row in enumerate(grid):
        line = ""
        for c, ch in enumerate(row):
            if (r, c) == player_pos:
                line += "P"
            else:
                line += ch
        print(line)
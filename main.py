from maze import MAZE_RAW, maze_to_grid, find_start_end, print_maze_with_player
from dfs import dfs_solve, path_to_directions

def clear_screen():
    print("\n" * 50)

def move_player(grid, player_pos, move):
    r, c = player_pos
    move = move.lower()

    if move == "w":
        nr, nc = r - 1, c
    elif move == "s":
        nr, nc = r + 1, c
    elif move == "a":
        nr, nc = r, c - 1
    elif move == "d":
        nr, nc = r, c + 1
    else:
        return player_pos

    if nr < 0 or nr >= len(grid) or nc < 0 or nc >= len(grid[0]):
        return player_pos

    if grid[nr][nc] == "#":
        return player_pos

    return (nr, nc)

def main():
    grid = maze_to_grid(MAZE_RAW)
    start, end = find_start_end(grid)
    player_pos = start

    while True:
        clear_screen()
        print("=== DFS Maze Puzzle ===")
        print("W A S D to move | H = hint | S = solution | Q = quit\n")
        print_maze_with_player(grid, player_pos)
        print()

        if player_pos == end:
            print("🎉 You reached the exit!")
            break

        choice = input("Move: ").strip().lower()
        if not choice:
            continue
        cmd = choice[0]

        if cmd == "q":
            break
        elif cmd in ["w", "a", "s", "d"]:
            player_pos = move_player(grid, player_pos, cmd)
        elif cmd == "h":
            path = dfs_solve(grid, player_pos, end)
            if path:
                print("Hint →", path_to_directions(path)[0])
            input("Enter to continue...")
        elif cmd == "s":
            path = dfs_solve(grid, player_pos, end)
            if path:
                print("Solution →", " ".join(path_to_directions(path)))
            input("Enter to continue...")

if __name__ == "__main__":
    main()
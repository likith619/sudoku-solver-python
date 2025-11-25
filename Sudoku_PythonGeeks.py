import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"

import pygame

WIDTH = 550
Background_Color = (245, 251, 250)
buffer = 5
cell_size = 50

grid_board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

original_grid = [[grid_board[x][y] for y in range(9)] for x in range(9)]
fixed_cells = [(r, c) for r in range(9) for c in range(9) if original_grid[r][c] != 0]
selected_cell = None

def isValid(place, number):
    row, col = place
    for i in range(9):
        if grid_board[row][i] == number or grid_board[i][col] == number:
            return False
    start_row, start_col = row // 3 * 3, col // 3 * 3
    for i in range(3):
        for j in range(3):
            if grid_board[start_row + i][start_col + j] == number:
                return False
    return True

def get_hint():
    for row in range(9):
        for col in range(9):
            if grid_board[row][col] == 0:
                for num in range(1, 10):
                    if isValid((row, col), num):
                        return (row, col, num)
    return None

def draw_grid(window):
    for i in range(10):
        thickness = 4 if i % 3 == 0 else 2
        pygame.draw.line(window, (0, 0, 0), (50 + i * cell_size, 50), (50 + i * cell_size, 500), thickness)
        pygame.draw.line(window, (0, 0, 0), (50, 50 + i * cell_size), (500, 50 + i * cell_size), thickness)

def draw_board(window, Font):
    window.fill(Background_Color)
    draw_grid(window)
    for i in range(9):
        for j in range(9):
            if grid_board[i][j] != 0:
                color = (52, 31, 151) if original_grid[i][j] != 0 else (0, 0, 0)
                value = Font.render(str(grid_board[i][j]), True, color)
                window.blit(value, ((j + 1) * cell_size + 15, (i + 1) * cell_size))
    if selected_cell:
        pygame.draw.rect(window, (0, 255, 0), ((selected_cell[1] + 1) * cell_size, (selected_cell[0] + 1) * cell_size, cell_size, cell_size), 3)
    pygame.display.update()

# ------------------ AUTO SOLVER ------------------
def auto_solver(window, Font):
    global grid_board
    solving = [False]

    def solve():
        for i in range(9):
            for j in range(9):
                if grid_board[i][j] == 0:
                    for k in range(1, 10):
                        if isValid((i, j), k):
                            grid_board[i][j] = k
                            pygame.draw.rect(window, Background_Color, ((j+1)*cell_size + buffer, (i+1)*cell_size+ buffer, cell_size -2*buffer , cell_size - 2*buffer))
                            value = Font.render(str(k), True, (0,0,0))
                            window.blit(value, ((j+1)*cell_size +15,(i+1)*cell_size))
                            pygame.display.update()
                            pygame.time.delay(50)
                            solve()
                            if solving[0]:
                                return
                            grid_board[i][j] = 0
                            pygame.draw.rect(window, Background_Color, ((j+1)*cell_size + buffer, (i+1)*cell_size+ buffer, cell_size -2*buffer , cell_size - 2*buffer))
                            pygame.display.update()
                    return
        solving[0] = True

    draw_board(window, Font)
    solve()

    # Keep window open after solving
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

# ------------------ MANUAL MODE ------------------
def manual_mode(window, Font):
    global selected_cell
    draw_board(window, Font)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                x, y = pos[0] // cell_size - 1, pos[1] // cell_size - 1
                if 0 <= x < 9 and 0 <= y < 9:
                    selected_cell = (y, x)
                    draw_board(window, Font)
            elif event.type == pygame.KEYDOWN:
                if selected_cell:
                    row, col = selected_cell
                    if event.unicode in '123456789' and (row, col) not in fixed_cells:
                        grid_board[row][col] = int(event.unicode)
                        draw_board(window, Font)
                    elif (event.key == pygame.K_BACKSPACE or event.unicode == '0') and (row, col) not in fixed_cells:
                        grid_board[row][col] = 0
                        draw_board(window, Font)
                    elif event.key == pygame.K_h:
                        hint = get_hint()
                        if hint:
                            r, c, num = hint
                            if (r, c) not in fixed_cells:
                                grid_board[r][c] = num
                                print(f"Hint: Place {num} at ({r+1}, {c+1})")
                                draw_board(window, Font)

# ------------------ MENU ------------------
def menu(window, Font):
    window.fill((200, 200, 200))
    title = Font.render("Sudoku Menu", True, (0,0,0))
    manual_text = Font.render("Press M for Manual Mode", True, (0,0,0))
    auto_text = Font.render("Press A for Auto Solver", True, (0,0,0))
    window.blit(title, (150, 150))
    window.blit(manual_text, (100, 250))
    window.blit(auto_text, (100, 300))
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    return "manual"
                elif event.key == pygame.K_a:
                    return "auto"

# ------------------ MAIN ------------------
def main():
    pygame.init()
    window = pygame.display.set_mode((WIDTH, WIDTH))
    pygame.display.set_caption("Sudoku Menu")
    Font = pygame.font.SysFont('Comic Sans MS', 35)

    mode = menu(window, Font)
    if mode == "manual":
        manual_mode(window, Font)
    elif mode == "auto":
        auto_solver(window, Font)

main()

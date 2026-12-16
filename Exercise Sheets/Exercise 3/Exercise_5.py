def f(x: float) -> float:
    return 2.5 * ((0.3 * x - 2.0) ** 2 - 3.0)

def plot(xmin: int, xmax: int, ymin: int, ymax: int) -> None:
    width = xmax - xmin + 1 # +1 so that xmin, xmax, ymin and ymax are included
    height = ymax - ymin + 1

    # Create the grid
    grid = [[" " for j in range(width)] for i in range(height)]

    # Draw the Y-axis (the column where x == 0)
    if xmin <= 0 <= xmax:
        col = -xmin
        for row in range(height):
            grid[row][col] = '|'

    # Draw the X-axis (the row where y == 0)
    # row 0 is the top (y == ymax)
    if ymin <= 0 <= ymax:
        row = ymax
        for column in range(width):
            grid[row][column] = '-'

    # Origin, where the two axes cross
    if xmin <= 0 <= xmax and ymin <= 0 <= ymax:
        grid[ymax][-xmin] = '+'

    # Plot the function
    for x in range(xmin, xmax + 1):
        y = round(f(x))
        if ymin <= y <= ymax:
            row = ymax - y  # y = ymax -> row 0 (top)
            column = x - xmin  # x = xmin -> column 0 (left)
            grid[row][column] = 'o'

    # Print the grid row by row
    for row in grid:
        print("".join(row))


plot(-5, 16, -8, 15)

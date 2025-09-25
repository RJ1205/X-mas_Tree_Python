

def draw_decorated_christmas_tree(height: int, interval: int) -> None:
    if height < 3 or interval <= 0:
        print("Height must be greater than 3 and interval must be greater than 0!")
        return

    max_width = 2 * height - 1
    mid = max_width // 2

    print(" " * mid + "X" + " " * mid)
    print(" " * mid + "^" + " " * mid)

    deco_index = 0

    for i in range(2, height + 1):
        stars = 2 * i - 1
        spaces = (max_width - stars) // 2
        row = [" "] * max_width

        for j in range(stars):
            pos = spaces + j
            if j == 0:
                row[pos] = "/"
            elif j == stars - 1:
                row[pos] = "\\"
            elif j % 2 == 0:
                if deco_index % interval == 0:
                    row[pos] = "O"
                else:
                    row[pos] = "*"
                deco_index += 1
            else:
                row[pos] = "*"

        print("".join(row))

    row = [" "] * max_width
    row[mid - 1] = "|"
    row[mid + 1] = "|"
    print("".join(row))


def create_postcard(width=50, height=30):
    postcard = [[" "] * width for _ in range(height)]

    for x in range(width):
        postcard[0][x] = "-"
        postcard[height - 1][x] = "-"

    for y in range(1, height - 1):
        postcard[y][0] = "|"
        postcard[y][-1] = "|"

    message = "Merry Xmas"
    start = (width - len(message)) // 2
    for i in range(len(message)):
        postcard[27][start + i] = message[i]

    return postcard


def draw_tree_on_postcard(postcard, height, interval, start_y, start_x):
    max_width = 2 * height - 1
    mid = max_width // 2
    deco_index = 0

    if 0 <= start_y < len(postcard) and 0 <= start_x < len(postcard[0]):
        postcard[start_y][start_x] = "X"

    if 0 <= start_y + 1 < len(postcard):
        postcard[start_y + 1][start_x] = "^"

    for i in range(2, height + 1):
        stars = 2 * i - 1
        spaces = (max_width - stars) // 2
        for j in range(stars):
            pos = start_x - mid + spaces + j
            row = start_y + i
            if not (0 <= row < len(postcard) and 0 <= pos < len(postcard[0])):
                continue

            if j == 0:
                postcard[row][pos] = "/"
            elif j == stars - 1:
                postcard[row][pos] = "\\"
            elif j % 2 == 0:
                if deco_index % interval == 0:
                    postcard[row][pos] = "O"
                else:
                    postcard[row][pos] = "*"
                deco_index += 1
            else:
                postcard[row][pos] = "*"

    row = start_y + height + 1
    if row < len(postcard):
        if 0 <= start_x - 1 < len(postcard[0]):
            postcard[row][start_x - 1] = "|"
        if 0 <= start_x + 1 < len(postcard[0]):
            postcard[row][start_x + 1] = "|"


def print_postcard(postcard):
    for row in postcard:
        print("".join(row))


def main():
    try:
        user_input = input().strip()
        parts = list(map(int, user_input.split()))

        if len(parts) == 2:

            height, interval = parts
            draw_decorated_christmas_tree(height, interval)
        elif len(parts) % 4 == 0:

            postcard = create_postcard()
            for i in range(0, len(parts), 4):
                height, interval, line, column = parts[i:i + 4]
                draw_tree_on_postcard(postcard, height, interval, line, column)
            print_postcard(postcard)
        else:
            print("Please enter either 2 integers or multiples of 4 integers!")
    except ValueError:
        print("Please only enter integers separated by a space!")


if __name__ == "__main__":
    main()

#!/bin/bash

input_file = "input"

with open(input_file) as map_raw:
    forest = [raw_line.strip() for raw_line in map_raw.readlines()]

forest_height = len(forest)
forest_width = len(forest[0])

total = 0

for y, line in enumerate(forest[:-1]):
    for x, tile in enumerate(line[:-1]):
        if tile != '#':
            continue

        # print()
        # print(f"potential start at {x}:{y}")

        space_down = forest_height - 1 - y
        space_right = forest_width - 1 - x
        # print(f"space down {space_down}, right {space_right}")

        for dist_y_other in range(0, space_down + 1):
            y_other = y + dist_y_other
            for dist_x_other in range(1, space_right + 1):
                x_other = x + dist_x_other
                # print(f"checking for second at {x_other}:{y_other}")
                if forest[y_other][x_other] == '#':
                    # print(f"found second at {x_other}:{y_other}")
                    third_x = x_other - dist_y_other
                    third_y = y_other + dist_x_other

                    # print(f"checking for third at {third_x}:{third_y}")
                    if (
                        0 <= third_x < forest_width
                        and 0 <= third_y < forest_height
                        and forest[third_y][third_x] == '#'
                    ):
                        # print(f"found third at {third_x}:{third_y}")
                        fourth_x = third_x - dist_x_other
                        fourth_y = third_y - dist_y_other
                        # print(f"checking for fourth at {fourth_x}:{fourth_y}")
                        if (
                            0 <= fourth_x < forest_width
                            and 0 <= fourth_y < forest_height
                            and forest[fourth_y][fourth_x] == '#'
                        ):
                            print(f"found at {x}:{y}, side is {dist_x_other}:{dist_y_other}")
                            print(f"found second at {x_other}:{y_other}")
                            print(f"found third at {third_x}:{third_y}")
                            print(f"found fourth at {fourth_x}:{fourth_y}")
                            print()
                            total += 1



print()
print(total)

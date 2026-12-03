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

        # print("potential start")
        space_down = forest_height - 1 - y
        space_right = forest_width - 1 - x
        # print(f"space down {space_down}, right {space_right}")
        space_tocheck = 0
        if space_down < space_right:
            space_tocheck = space_down
        else:
            space_tocheck = space_right
        # print(f"space to check : {space_tocheck}")

        for c_other in range(1, space_tocheck + 1):
            # print(f"checking at {c_other}")
            # print(f"right : {forest[y][x + c_other]}, down : {forest[y + c_other][x]}, diag : {forest[y + c_other][x + c_other]}")
            if (
                forest[y][x + c_other] == '#'
                and forest[y + c_other][x] == '#'
                and forest[y + c_other][x + c_other] == '#'
                ):
                print(f"detected at {x}:{y}, size {c_other}")
                total += 1

print()
print(total)

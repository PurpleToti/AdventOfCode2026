#!/bin/python

input_file = "input"

instructions = []

with open(input_file) as insts_ex:
    for inst_line in insts_ex:
        instructions.append(inst_line.strip())

def process_instructions(inst):
    pattern = "roygbv"
    pattern_len = len(pattern)
    gap = pattern_len
    total_dist = 0
    reorganized = ""
    for w in pattern[0] + pattern[1:][::-1]:
        amount = inst.count(w)
        if amount == 0:
            gap -= 1
        else:
            added_dist = gap + (amount - 1) * pattern_len
            total_dist += added_dist
            reorganized += amount * w
            gap = pattern_len - 1

    print(f"{reorganized} : {total_dist}")
    print()



for inst in instructions:
    process_instructions(inst)

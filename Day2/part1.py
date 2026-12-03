#!/bin/python

input_file = "input"

instructions = []

with open(input_file) as insts_ex:
    for inst_line in insts_ex:
        instructions.append(inst_line.strip())

def process_instructions(inst):
    pattern = "roygbv"
    pattern_len = len(pattern)
    waypoint_index = {s: i for i, s in enumerate(pattern)}
    pos = 'r'
    dist_total = 0

    for target in inst:
        if target == pos:
            dist = pattern_len
        else:
            dist = (pattern_len + waypoint_index[target] - waypoint_index[pos]) % (pattern_len)
        print(f"{pos} -> {target} : {dist}")
        dist_total += dist
        pos = target

    print()
    print(dist_total)
    print()

for inst in instructions:
    process_instructions(inst)

#!/bin/python

input_file = "input"

known = ['r', 'o', 'y', 'g', 'b', 'v']
unk = '?'

def compare_commands_ignore_unk(a, b):
    if len(a) != len(b):
        return False

    for i in range(len(a)):
        if a[i] == unk or b[i] == unk:
            continue

        if a[i] != b[i]:
            return False

    return True

def compute_shortest_instructions_seq(long_command):
    long_command_len = len(long_command)
    for subword_len in range(1, long_command_len):
        subword = list(long_command[:subword_len])
        original_subword = subword.copy()
        # print(f"SUBWORD LENGTH : {subword_len}")
        # print()

        built = ""
        for i in range(long_command_len):
            new_char = subword[i % subword_len]
            if new_char == unk:
                # print("UNK ADDED")
                if long_command[i] != unk:
                    # print(f"UNK DETERMINED : {long_command[i]}")
                    subword[i % subword_len] = long_command[i]
                    # print(f"NEW SUBWORD : {''.join(subword)}")
                    built = ""
                    for j in range(i+1):
                        built += subword[j % subword_len]
                else:
                    built += new_char
            else:
                built += new_char

            # print(f"CHECKING : {built} == {long_command[:i+1]}")
            if not compare_commands_ignore_unk(built, long_command[:i+1]):
                break

        if compare_commands_ignore_unk(built, long_command):
            print("ORIGINAL SUBWORD : " + "".join(original_subword))
            print(f"FINAL SUBWORD    : {''.join(subword)}")
            print(f"BUILT    : {built}")
            print(f"ORIGINAL : {long_command}")
            print()
            return "".join(subword)

    print("NO OPTIMISATION FOUND!")
    print(f"FINAL SUBWORD : {long_command}")

    return long_command

total = 0
long_command = ""

with open(input_file) as file:
    for raw_line in file:
        long_command_line = raw_line.strip()
        long_command += long_command_line

print(long_command)

shortest = compute_shortest_instructions_seq(long_command)
total = len(shortest)

print()
print(total)

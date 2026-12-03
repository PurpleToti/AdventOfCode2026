#!/bin/python

input_file = "input"

amounts = {}

with open(input_file) as input:
    for line in input:
        n = int(line.strip())

        if n not in amounts:
            amounts[n] = 1
        else:
            amounts[n] += 1

sorted_amounts = sorted(amounts.keys(), key = lambda n : amounts[n], reverse=False)

def print_firsts(n):
    for i in range(n):
        print(sorted_amounts[i], amounts[sorted_amounts[i]])

print_firsts(3)

result = 1
for i in range(3):
    result = result * sorted_amounts[i]

print(result)

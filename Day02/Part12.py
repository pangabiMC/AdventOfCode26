import numpy as np
from pathlib import Path
with open(Path(__file__).resolve().parent.joinpath("inputtest")) as file:
    instructions = np.array([x for x in file.read()])

waypoints = list("roygbv")
def distance(a, b):
    bi = waypoints.index(b)
    ai = waypoints.index(a)
    if bi > ai:
        return bi - ai
    else:
        return bi - ai + 6

def totaldistance(instr):
    curr = 'r'
    totaldist = 0
    for i in instr:
        totaldist += distance(curr, i)
        curr = i
    return totaldist

print(totaldistance(instructions))

# Part 2
instructions = sorted(instructions, key=lambda i : -list("oygbvr").index(i))
print(totaldistance(instructions))
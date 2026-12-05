# Naive simple O(horrible) solution
# #nofuss #letsseeday2 #loweffort #ifworkswhybother
import numpy as np
from pathlib import Path
with open(Path(__file__).resolve().parent.joinpath("input")) as file:
    matr = np.array([[x == '#' for x in list(line.strip())] for line in file])
length = len(matr[0])

def issquare(i : int, j : int, d : int):
    return matr[i][j] and matr[i+d][j] and matr[i][j+d] and matr[i+d][j+d]

count = 0
for i in range(0, length - 1):
    for j in range(0, length - 1):
        for d in range(1, length - max(i, j)):
            count += issquare(i, j, d)

print(count)
from collections import Counter
import math
from pathlib import Path
with open(Path(__file__).resolve().parent.joinpath("inputtest")) as file:
    lines = [line.rstrip() for line in file]

print(math.prod([int(x) for (x,y) in Counter(lines).most_common(3)]))
print(math.prod([int(x) for (x,y) in Counter(lines).most_common()[-3:]]))
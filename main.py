import os
from bisect import bisect_left

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

name = os.listdir(input_dir)[0]
tokens = open(os.path.join(input_dir, name)).read().split()

answers = []
pos = 1
for _ in range(int(tokens[0])):
    n = int(tokens[pos])
    pos += 1
    tails = []
    for x in map(int, tokens[pos:pos + n]):
        k = bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    pos += n
    answers.append(len(tails))

with open(os.path.join(output_dir, name[:-3] + ".out"), "w") as f:
    f.write("\n".join(map(str, answers)) + "\n")

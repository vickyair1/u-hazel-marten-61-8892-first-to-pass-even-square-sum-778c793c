"""Sum of squares of the even integers in /input/<id>.in -> /output/<id>.out.

Each token's parity comes from its final digit byte, so odd values --
even thousand-digit ones -- skip conversion entirely; evens alone are
parsed with int() and squared exactly as big integers. Whitespace
splitting tolerates a missing trailing newline and irregular spacing.
"""

import os
import sys

sys.set_int_max_str_digits(100000)

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as fh:
    tokens = fh.read().split()

total = 0
for tok in tokens:
    if tok[-1] & 1 == 0:  # last digit even ('0' is 48, even)
        value = int(tok)
        total += value * value

os.makedirs("/output", exist_ok=True)
out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open("/output/" + out_name, "w") as fh:
    fh.write(str(total) + "\n")

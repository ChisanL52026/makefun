import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
with open(os.path.join(inp, name), "rb") as f:
    d = f.read().strip()
n = len(d)

# Estimate repeat density from a sample: XOR of the sample with itself
# shifted by one byte has a zero byte exactly where neighbours match.
mode = 0
if n > 20000:
    m = 20000
    x = (int.from_bytes(d[:m], "big") ^ int.from_bytes(d[1:m + 1], "big")).to_bytes(m, "big")
    repeats = x.count(0)
    if repeats < m // 7:
        mode = 1
    elif repeats > m * 9 // 10:
        mode = 2

if mode == 1:
    # Mostly runs of length 1: interleave "1" after every letter at C
    # speed, then let one regex fix the longer runs.
    import re
    s = bytearray(2 * n)
    s[0::2] = d
    s[1::2] = b"1" * n
    res = re.sub(rb"((.)1)\1+", lambda mo: mo.group(2) + str(len(mo.group(0)) // 2).encode(), bytes(s))
elif mode == 2:
    # Nearly one long run: groupby scans at C speed.
    from itertools import groupby
    res = b"".join(bytes((c,)) + str(len(list(g))).encode() for c, g in groupby(d))
else:
    table = {c: [bytes((c,)) + str(k).encode() for k in range(65)] for c in range(97, 123)}
    parts = []
    append = parts.append
    i = 0
    while i < n:
        c = d[i]
        j = i + 1
        while j < n and d[j] == c:
            j += 1
        run = j - i
        append(table[c][run] if run < 65 else bytes((c,)) + str(run).encode())
        i = j
    res = b"".join(parts)

os.makedirs(out, exist_ok=True)
with open(os.path.join(out, name[:-3] + ".out" if name.endswith(".in") else name + ".out"), "wb") as f:
    f.write(res)

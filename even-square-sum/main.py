import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
with open(os.path.join(inp, name), "rb") as f:
    data = f.read()

# Only convert even tokens to int (last digit decides parity);
# odd tokens, however large, are skipped without parsing.
total = 0
for tok in data.split():
    if tok[-1:] in (b"0", b"2", b"4", b"6", b"8"):
        x = int(tok)
        total += x * x

os.makedirs(out, exist_ok=True)
out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open(os.path.join(out, out_name), "w") as f:
    f.write(str(total) + "\n")

import fileinput

counts = {}
for row in fileinput.input(encoding="utf-8"):
    row = row.strip()
    if row:
        num = int(row)
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1

sc = sorted(counts.items(), key=lambda x: x[1], reverse=True)
a, b, c = sc[:3]
d, e, f = sc[-3:]

print(a[0] * b[0] * c[0])
print(d[0] * e[0] * f[0])

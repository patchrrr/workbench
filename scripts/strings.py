import sys, re

with open(sys.argv[1], 'rb') as f:
    data = f.read()

for match in re.finditer(rb'[\x20-\x7e]{4,}', data):
    s = match.group().decode('ascii', errors='ignore')
    if any(c.isprintable() for c in s):
        print(s)

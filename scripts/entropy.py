import sys, math

def entropy(data):
    if not data: return 0
    e = 0
    for x in range(256):
        p = data.count(x) / len(data)
        if p > 0: e += -p * math.log2(p)
    return e

with open(sys.argv[1], 'rb') as f:
    data = f.read()
print(f'{entropy(data):.4f}')

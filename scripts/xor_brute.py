import sys

with open(sys.argv[1], 'rb') as f:
    data = f.read()

for key in range(256):
    out = bytes([b ^ key for b in data])
    if b'http' in out or b'HTTP' in out:
        print(f'key=0x{key:02X}')
        print(out[:200])
        print()

"""Compare all 255 nonempty three-bit subfamilies with the affine spans over the binary field.
Cryptography, Volume I. MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
if not __debug__:
    raise SystemExit("Enable Python assertions.")

# Use the whole affine span over F_2, rather than a preassigned equation.
balls = [{x for x in range(8) if (x ^ c).bit_count() <= 1} for c in range(8)]
points = [sum((x in balls[j]) << j for j in range(3)) for x in range(8)]
assert sorted(points) == list(range(8))
planes = []
for ball in balls:
    cols = [8 | points[x] for x in ball]
    sp = {0}
    for c in cols:
        sp |= {v ^ c for v in sp}
    face = {v & 7 for v in sp if v & 8}
    assert face == {points[x] for x in ball} and len(sp) == 8
    planes.append(face)
empty = 0
for mask in range(1, 256):
    centres = [j for j in range(8) if mask >> j & 1]
    common = set.intersection(*(balls[j] for j in centres))
    feasible = set.intersection(*(planes[j] for j in centres))
    assert feasible == {points[x] for x in common}
    empty += not feasible
assert not set.intersection(*balls[:4])
assert all(set.intersection(*(balls[j] for j in range(4) if j != omit)) for omit in range(4))
print(json.dumps(dict(verified=True, families=255, empty=empty, coordinates=points)))

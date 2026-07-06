# verify_einstein604.py — independent exact check of the Einstein 604 certificate.
# Reads einstein604-d11-N604.json's ×3-scaled points (coords as integer pairs (x, y)
# meaning x + y*sqrt(2)) and checks, in pure big-integer arithmetic with no floats:
#   ||v||^2 = 36 for every point, and <v,w> <= 18 for every pair.
# This is the checker from Plan/D11_BEAT_604_EXACT_AUGMENTATION_PLAN.md section 5,
# adapted only to read the certificate envelope. It shares no code, language, or
# arithmetic representation with the C# producer.
import itertools
import json
import sys


def mul(p, q):            # (a+b sqrt2)(c+d sqrt2) = (ac+2bd) + (ad+bc) sqrt2
    return (p[0] * q[0] + 2 * p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def dot(v, w):
    s = (0, 0)
    for pc, qc in zip(v, w, strict=True):
        m = mul(pc, qc)
        s = (s[0] + m[0], s[1] + m[1])
    return s


def leq(p, c):            # is p[0] + p[1] sqrt2 <= c ?  (exact, integer-only)
    r, q = c - p[0], p[1]
    if q <= 0:
        return r >= 0 or r * r <= 2 * q * q
    return r >= 0 and 2 * q * q <= r * r


path = sys.argv[1] if len(sys.argv) > 1 else "einstein604-d11-N604.json"
certificate = json.load(open(path))
vecs = certificate["scaledPointsZSqrt2"]

assert all(len(v) == 11 for v in vecs), "dimension failure"
assert all(dot(v, v) == (36, 0) for v in vecs), "norm failure"
assert all(leq(dot(v, w), 18) for v, w in itertools.combinations(vecs, 2)), "angle failure"
tight = sum(1 for v, w in itertools.combinations(vecs, 2) if dot(v, w) == (18, 0))
print(f"OK: {len(vecs)} points certified independently, K(11) >= {len(vecs)}; {tight} tight pairs")

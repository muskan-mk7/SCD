# Old function
def f(p, q):
    t = p * q
    t = t + t * 0.17
    return t
# Step 1: Safety-net testing of old code
print(f(100, 2), f(0, 5), f(50, 1))
assert f(100, 2) == 234.0
assert f(0, 5) == 0.0
assert f(50, 1) == 58.5
print("Safety-net tests passed")


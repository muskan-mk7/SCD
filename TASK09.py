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

# Step 2: refactor (same behaviour, clearer code)
TAX_RATE = 0.17
def calculate_price_with_tax(unit_price, quantity):
    subtotal = unit_price * quantity
    return subtotal + subtotal * TAX_RATE
# Step 3: run the same tests on the new function
assert calculate_price_with_tax(100, 2) == 234.0
assert calculate_price_with_tax(0, 5) == 0.0
assert calculate_price_with_tax(50, 1) == 58.5
print("Tests still pass after refactoring")
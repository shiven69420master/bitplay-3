input("XOR swap - exchange two values without a third variable.  Press Enter ")
print("  before: a = 10   b = 7")
a, b = 10, 7
a ^= b; b ^= a; a^= b
print("  after:  a =", a, "  b =", b)
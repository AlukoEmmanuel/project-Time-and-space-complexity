import time

def multiply_one_iteration(a, b):
    
    return a * b

def multiply_n_iterations(a, b):
    result = 0
    for i in range(b):
        result += a
    return result

# --- User Input ---
val_a = int(input("Enter 'a' for a*b: "))
val_b = int(input("Enter 'b' for a*b: "))

# --- Execution ---
print("\n1 iteration:")
res1 = multiply_one_iteration(val_a, val_b)
print(res1)
# this is faster o(1) than the n iteration o(n) because it does not depend on the value of b, while the n iteration does.
print("\nN iteration:")
res2 = multiply_n_iterations(val_a, val_b)
print(res2)
# this is slower o(n) than the one iteration o(1) because it depends on the value of b, while the one iteration does not.
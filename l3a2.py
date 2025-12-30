def count_down(n, depth=0):
    print(" " * depth,f"Call depth: {depth}, n = {n}")
    if n == 0:
        return
    
    count_down(n - 1, depth + 1)

def recurse_sum(n, depth=0):
    print(" " * depth,f"Call depth: {depth}, n = {n}")
    if n == 0:
      return 0

    return n + recurse_sum(n - 1, depth +1)

def fibonacci(n, depth=0):
    print(" " * depth,f"Call depth: {depth}, n = {n}")
    if n <= 1:
        return n 
    return fibonacci(n - 1, depth +1) + fibonacci(n - 2, depth +1)

count_down(5)
print("Sum=", recurse_sum(5))
print("Fibonacci(5) =", fibonacci(5))

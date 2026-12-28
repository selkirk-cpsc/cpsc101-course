import time

def recursive_sum(n):
    if n == 0:
        return 0
    else:
        return n + recursive_sum(n - 1)


def iterative_sum(n):
    total = 0
    for i in range(n + 1):
        total += i
    return total

# --- Setting test conditions --- #

#n = 2000
n = 10000 # Will cause recursive_sum(n) to throw RecursionError

# ---------------------- #
# --- recursive test --- #
# ---------------------- #

start = time.time()

try:
    recursive_sum(n)
    end = time.time()
    rec_time = end - start
    print(f"Recursive time: {rec_time:.8f}")
except RecursionError as err:
    print("RecursionError:", err)
    print(f"\t recursive_sum({n}) --> Not able to compute sum\n")

# ---------------------- #
# --- iterative test --- #
# ---------------------- #

start = time.time()
iterative_sum(n)
end = time.time()
iter_time = end - start

print(f"Iterative time: {iter_time:.8f}")

# --- Comparison --- #

try:
    print("\nIterative time < Recursive time:", iter_time < rec_time)
except Exception:
    pass
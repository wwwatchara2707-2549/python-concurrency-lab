from concurrent.futures import ProcessPoolExecutor
import time

def compute(n):
    print(f"Computing {n}")
    total = 0
    for i in range(10_000_000):
        total += i
    return total

if __name__ == "__main__":
    start_time = time.time()

    with ProcessPoolExecutor() as executor:
        results = list(executor.map(compute, [1, 2, 3]))

    end_time = time.time()
    print("Results:", results)
    print("Total time:", end_time - start_time)

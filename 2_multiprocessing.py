"""
Challenge 2: Multiprocessing

Goal:
Use multiprocessing to run independent tasks concurrently and
measure performance improvement compared to sequential execution.

Scenario:
We have a list of 'image files' that each take time to process.
Simulate that work with random CPU activity and small delays.

Tasks:
1. Implement the parallel() function using multiprocessing.Pool.
2. Compare sequential vs. parallel execution times.
3. Print the speed improvement ratio.

Tip:
Keep the __main__ guard to avoid process-spawn issues.
"""

import time
import math
import random
from multiprocessing import Pool


def process_image(image_id: int) -> str:
    """Simulates CPU + I/O work on an image."""
    start = time.time()

    # Simulate CPU work
    for _ in range(250_000):
        math.sqrt(random.random() * random.randint(1, 1000))

    # Simulate I/O wait
    time.sleep(0.1)

    return f"image_{image_id} processed in {time.time() - start:.2f}s"


def sequential(images):
    results = []
    for img in images:
        results.append(process_image(img))
    return results


def parallel(images):
    # TODO: implement multiprocessing.Pool here 
    return
    
if __name__ == "__main__":
    images = list(range(1, 9))

    print("Running sequential version...")
    start = time.time()
    sequential(images)
    seq_time = time.time() - start
    print(f"Sequential time: {seq_time:.2f}s")

    print("\nRunning parallel version...")
    start = time.time()
    parallel(images)
    par_time = time.time() - start
    print(f"Parallel time: {par_time:.2f}s")

    if par_time > 0:
        print(f"Speed improvement: {seq_time / par_time:.2f}x (approx)")

# Final expected output:

# Sequential time: <approx X.XXs>
# Parallel time: <approx X.XXs>
# Speed improvement: > 1x

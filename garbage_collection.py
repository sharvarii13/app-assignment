"""Experiment 15: Demonstrate manual garbage collection using gc."""
import gc
import tracemalloc


class Node:
    def __init__(self):
        self.reference = None


def memory_usage(label):
    current, peak = tracemalloc.get_traced_memory()
    print(f"{label}: current={current / 1024:.2f} KB, peak={peak / 1024:.2f} KB")


if __name__ == "__main__":
    tracemalloc.start()
    print("GC thresholds:", gc.get_threshold())
    memory_usage("Initial memory")

    # Create reference cycles that cannot be freed by reference counting alone.
    objects = []
    for _ in range(10000):
        first = Node()
        second = Node()
        first.reference = second
        second.reference = first
        objects.append(first)

    memory_usage("After creating cyclic objects")

    # Remove the external references; cycles are now eligible for cyclic GC.
    objects.clear()
    del first
    del second
    memory_usage("After removing external references")

    collected = gc.collect()
    print("Garbage collector collected:", collected, "objects")
    memory_usage("After manual garbage collection")

    tracemalloc.stop()

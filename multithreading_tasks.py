"""Experiment 13: Run counting, square, and cube tasks using threads."""
import threading
import time


def count_numbers():
    for number in range(1, 6):
        print("Count:", number)
        time.sleep(0.2)


def calculate_squares():
    for number in range(1, 6):
        print(f"Square of {number}: {number ** 2}")
        time.sleep(0.2)


def calculate_cubes():
    for number in range(1, 6):
        print(f"Cube of {number}: {number ** 3}")
        time.sleep(0.2)


if __name__ == "__main__":
    tasks = [
        threading.Thread(target=count_numbers),
        threading.Thread(target=calculate_squares),
        threading.Thread(target=calculate_cubes),
    ]

    for task in tasks:
        task.start()

    for task in tasks:
        task.join()

    print("All threads completed.")

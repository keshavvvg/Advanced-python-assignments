import threading
import time

# 1. Function to count numbers
def count_numbers(limit):
    for i in range(1, limit + 1):
        print(f"Counting: {i}")
        time.sleep(0.5)

# 2. Function to calculate squares
def calculate_squares(numbers):
    for num in numbers:
        print(f"Square of {num}: {num ** 2}")
        time.sleep(0.5)

# 3. Function to calculate cubes
def calculate_cubes(numbers):
    for num in numbers:
        print(f"Cube of {num}: {num ** 3}")
        time.sleep(0.5)

# Main function to execute tasks concurrently
if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]

    # Create threads for each task
    t1 = threading.Thread(target=count_numbers, args=(5,))
    t2 = threading.Thread(target=calculate_squares, args=(nums,))
    t3 = threading.Thread(target=calculate_cubes, args=(nums,))

    # Start the threads
    t1.start()
    t2.start()
    t3.start()

    # Wait for all threads to complete
    t1.join()
    t2.join()
    t3.join()

    print("All tasks completed!")


''' 
OUTPUT:

Counting: 1
Square of 1: 1
Cube of 1: 1
Counting: 2
Square of 2: 4
Cube of 2: 8
Counting: 3
Square of 3: 9
Cube of 3: 27
Counting: 4
Square of 4: 16
Cube of 4: 64
Counting: 5
Square of 5: 25
Cube of 5: 125
All tasks completed!
'''

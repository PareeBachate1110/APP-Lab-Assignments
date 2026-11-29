import gc
import sys

# Function to create some objects
def create_objects():
    objects = []
    for i in range(1000):
        objects.append([i] * 100)
    return objects

# Function to display memory usage
def display_memory(objects):
    print("Memory usage:", sys.getsizeof(objects), "bytes")

# Display initial memory usage
objects = []
print("Initial memory usage:")
display_memory(objects)

# Create objects and display memory usage
objects = create_objects()
print("\nMemory usage after creating objects:")
display_memory(objects)

# Enable garbage collection debugging
gc.set_debug(gc.DEBUG_STATS)

# Delete objects
del objects

# Collect garbage and display memory usage
gc.collect()

print("\nGarbage collection completed.")

# Disable garbage collection debugging
gc.set_debug(0)
arr = [10, 20, 30, 40]
# Insertion
arr.insert(2, 25) # insert 25 at index 2
# Deletion
arr.remove(40) # remove 40 from array
# Searching
pos = arr.index(25) if 25 in arr else -1
# Display
print("Final Array:", arr, " | 25 found at index:", pos)
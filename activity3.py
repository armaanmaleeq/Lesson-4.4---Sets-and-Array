import array as arr

array_num = arr.array('i', [1, 2, 3, 4, 3, 5, 6, 3, 7, 3])
print("\nOriginal Array: " + str(array_num))
print("Number of times 3 is present in the array: " + str(array_num.count(3)))

array_num.reverse()
print("Reverse order of the items: " + str(array_num), "\n")
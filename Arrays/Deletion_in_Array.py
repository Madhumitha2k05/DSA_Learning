arr = [10,20,25,30,40]
index = 2
for i in range(index, len(arr) - 1):
    arr[i] = arr[i+1]  # Shift elements to the left
arr.pop()  # Remove the last element as it is now a duplicate
print(arr)  # Output: [10, 20, 30, 40]
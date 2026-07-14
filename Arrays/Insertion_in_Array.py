arr = [10,20,30,40]
index = 2
value = 25
arr.append(0)  # Append a dummy value to increase the size of the array
for i in range(len(arr)-1, index, -1):
    arr[i] = arr[i-1] # Shift elements to the right
arr[index] = value  # Insert the new value at the specified index
print(arr)  # Output: [10, 20, 25, 30, 40]
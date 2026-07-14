arr = [10, 20, 30, 40, 50]
index = 2
value = 35
arr[index] = value
print(arr)

# Without index value given (searching + Updating)

arr = [10, 20, 30, 40, 50]
for i in range(len(arr)):
    if arr[i] == 30:
        arr[i] = 35
        print(arr)
        break
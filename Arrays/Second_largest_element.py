arr = [ 10, 50,20,80,30]
largest = arr[0]
second_largest = -1
for i in range(1, len(arr)):
    if arr[i] > largest:
        second_largest = largest
        largest = arr[i]
    elif arr[i] > second_largest:
        second_largest = arr[i]
print(second_largest)
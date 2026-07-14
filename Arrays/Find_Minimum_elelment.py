arr = [80, 55, 25, 11, 65]
minimum = arr[0]
for i in range(1, len(arr)):
    if arr[i] < minimum:
        minimum = arr[i]
print(minimum)
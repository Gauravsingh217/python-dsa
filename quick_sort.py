# 2. Write a program to accept array elements from user and write a quick sort function to sort the array elements

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    left = []
    right = []

    for x in arr[1:]:
        if x < pivot:
            left.append(x)
        else:
            right.append(x)

    return quick_sort(left) + [pivot] + quick_sort(right)

n = int(input("enter number of elements: "))
data = []

for i in range(n):
    num = int(input("enter elements: "))
    data.append(num)

sorted_data = quick_sort(data)

print("original: ", data)
print("sorted: ", sorted_data)
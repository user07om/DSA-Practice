<<<<<<< Updated upstream
def mergeSort(arr, left, right):
    if left < right:
        mid = left + (right-left) //2    #this is becasue, interger value not overflow.
        mergeSort(arr, left, mid)        #left part of the array
        mergeSort(arr, mid+1, right)     #right part of the array

        merge(arr, left, mid, right)

def merge(arr, left, mid, right):
    i = left; j = mid+1
    temp = []
    while i <= mid and j <= right:
        if arr[i] <= arr[j]:
            temp.append(arr[i])
=======
<<<<<<< HEAD
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    i = j = 0
    res = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i])
>>>>>>> Stashed changes
            i += 1
        else:
            temp.append(arr[j])
            j += 1

    while i <= mid:
        temp.append(arr[i])
        i += 1

    while j <= right:
        temp.append(arr[j])
        j += 1

    for i in range(len(temp)):
        arr[i+left] = temp[i]


<<<<<<< Updated upstream
=======
print(merge_sort([3, 4, 1]))
=======
def mergeSort(arr, left, right):
    if left < right:
        mid = left + (right-left) //2    #this is becasue, interger value not overflow.
        mergeSort(arr, left, mid)        #left part of the array
        mergeSort(arr, mid+1, right)     #right part of the array

        merge(arr, left, mid, right)

def merge(arr, left, mid, right):
    i = left; j = mid+1
    temp = []
    while i <= mid and j <= right:
        if arr[i] <= arr[j]:
            temp.append(arr[i])
            i += 1
        else:
            temp.append(arr[j])
            j += 1

    while i <= mid:
        temp.append(arr[i])
        i += 1

    while j <= right:
        temp.append(arr[j])
        j += 1

    for i in range(len(temp)):
        arr[i+left] = temp[i]


>>>>>>> Stashed changes
arr = [2,1,3]
mergeSort(arr, 0, len(arr)-1)
print(arr)


        
        
<<<<<<< Updated upstream
=======
>>>>>>> d11c9ad48607e0e9821b64e6c74ad5787d2127a2
>>>>>>> Stashed changes

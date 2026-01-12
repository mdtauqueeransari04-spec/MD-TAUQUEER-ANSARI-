# selection sort
def selection(arr):
    n=len(arr)
    for i in range(n-1):
        mini=i
        for j in range(i+1,n):
            if arr[j]<arr[mini]:
                mini=j
                arr[i],arr[mini]=arr[mini],arr[i]
arr=[76,89,65,56]  
selection(arr)
print("Sorted array:",arr)             
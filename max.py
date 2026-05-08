def MaxElementArray(a):
    length=len(a)
    if length==1:
        return a[0]
    return max(a[0],MaxElementArray(a[1:]))
a=[4356,245,64,35,5463,345]
print("Largest element of array:",MaxElementArray(a))
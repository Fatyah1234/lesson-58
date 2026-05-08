def checkSorted(a):

    length =len(a)
    if length==1 or  length==0:
        return True
    return a[0]<=a[1] and checkSorted(a[1:])
a=[325,55453,4545,223]
if checkSorted(a):
    print("Yes given array is sorted")
else:
    print("No given array is not sorted")
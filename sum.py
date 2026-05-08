def arrayTotalSum(a):
    length=len(a)
    if length ==1:
        return a[0]
    return a[0]+arrayTotalSum(a[1:])
a=[4,66,75,3]
print("Array total sum:",arrayTotalSum(a))

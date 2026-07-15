import timeit
import matplotlib.pyplot as plt
def binary_search(A,x,low,high):
    if high>=low:
        mid=(low+high)//2
        if A[mid]==x:
           return mid
        elif A[mid]>x:
           return binary_search(A,x,low,mid-1)
        else:
            return binary_search(A,x,mid+1,high)
    else:
        return -1
x=range(1,31)
y=[]
for n in x:
    A=list(range(0,n))
    y.append(timeit.timeit(lambda:binary_search(A,1000,0,len(A)-1)))
import matplotlib.pyplot as plt 
plt.plot(x,y,'r')
plt.ylim(ymin=0)
plt.show()




import math
def isPrime(n):
    for i in range(2,int(math.sqrt(n))):
        if n % i == 0:
            return print("Number is not prime")
    else:
        return print("Number is prime")
def sliceWord(n):
    llist = []
    for i in n:
        llist.append(i)
    return llist
def remDuplicates(n):
    llist = []
    for i in n:
        if i not in llist:
            llist.append(i)
    return llist






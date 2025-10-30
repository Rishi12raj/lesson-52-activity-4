def facthead(n):
    if (n==0) or (n==1):
        return 1
    return n*facthead(n-1)
n=int(input("Enter the number for head recursion : "))
print("head recursion factorial :",facthead(n))

def facttail(num,acc=1):
    if num==0 or num==1:
        return acc
    return facttail(num-1,num*acc)

num=int(input("enter the number for tail recursion : "))
print("tail recursion factorial :",facttail(num))

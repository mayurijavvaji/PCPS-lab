#simple interest
def SI(p,t,r):
    return p*t*r/100
p=int(input("enter profit: "))
t= int(input("enter time: "))
r=int(input("enter rate: "))
print("simple interest is: ",SI(p,t,r))

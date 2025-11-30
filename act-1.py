def poweroftwo(num):
    if num==0:
        return False
    if(num&(num-1)==0):
        return True
    else:
        return False
num=int(input("enter a number: "))
if(poweroftwo(num)):
    print(f"{num} is a power of two")
else:
    print(f"{num} is not a power of two")
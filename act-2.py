def poweroffour(num):
    if num<=0:
        return False
    while((num%4)==0):
        num=num//4
    return num==1

num=int(input("enter a number: "))
if poweroffour(num):
    print(f"{num} is a power of four")
else:
    print(f"{num} is not a power of four")
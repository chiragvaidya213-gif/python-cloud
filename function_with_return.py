def addition():
    a=int(input("enter your value"))
    b=int(input("enter your value"))
    c=a+b
    return c  # ye return ki value return krta hai 
print(addition())   # return dene ke baad print mai function dena padta hai jaise yaha diya addition diya hai

# 2nd method
def addition(a,b):
    return a+b
a=int(input("enter your value"))
b=int(input("enter your value"))
print("addition=",addition(a,b))  # ye function with arrgument se output nikala
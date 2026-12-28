def addition():
    a=10
    b=22
    c=a+b
    print("addition=",c)

def substration():
    a=20
    b=10
    c=a-b
    print("substration =",c)

def multiplication():
    a=50
    b=5
    c=a*b
    print("multiplication=",c)     
# addition()         # ye function firse dena padta hai uske  siva output nhi aayega                 
# substration()                                         
# multiplication()   


choice=input("enter your choice")
if choice=="1":
    addition()
elif choice=="2":
    substration()

elif choice=="3":
    multiplication()        
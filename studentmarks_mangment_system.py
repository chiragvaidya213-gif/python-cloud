marks=[]
while True:
    print("1. Add sutdent")
    print("2.display marks")
    print("3.calculate total")
    print("4.calculate average")
    print("5.maximum mark")
    print("6.exit")
    choice=input("enter your choice")
    if choice=="1":
        value=int(input("enter marks of students :(0-100) "))
        if (value>=0) and (value<=100):
            marks.append(value)
            print("marks added succesfully..")
        else:
            ("enter marks between 0 to 100")
    elif choice=="2":
       print("all marks",marks)
    elif choice=="3":
        print("total marks =",sum(marks))
    elif choice=="4":
        if len(marks)>0:
            print("average =",sum (marks)/len(marks))
    elif choice=="5":
        print("Maximum mark= ",max(marks))
    elif choice=="6":
        print("thank you")
        break
    else:
        print("choice is in vallide opction")    
    
            

             
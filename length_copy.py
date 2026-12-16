a={"a":1,"b":2,"c":3}
print("length of dictionary:",len(a))
b=a.copy() # shallo copy 
b=a
if b==a:
    print("true")
print(b)         
print(a is b)   
print(b is a)        
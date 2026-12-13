stock={"pen":10,"book":12,"dairy":5}
removed=stock.pop("pen")
print(removed)
removed=stock.pop("book") # pop function kisi bhi bitch ke function ko remove krta hai and uski value vapas dete hai
print(removed)
missing=stock.pop("pencil",0)  # ye function use hota hai jb function avalable na ho 
print(missing)
print(stock)

data={}
print(type(data))  #  agar khali bracket currly hai toh vo dictionary hai

data["name"]="chirag"   #isme key element hai name aur value hai chirag
print(data)
data["age"]=20
print(data)
data["age"]=24
print(data)
data.update({"course":"python" ,
             "date":"13 dec",
             "addres":"nagpur"})
 
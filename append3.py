list=[1,2,3,4,5]
value=67
new_list=[]
print("Original list:",list)

# for i in range(len(list)):
#     new_list+=[list[i]]
# new_list+=[value]
# print(new_list)    

for i in list:
    new_list+=[i]
new_list+=[value]
print(new_list)    

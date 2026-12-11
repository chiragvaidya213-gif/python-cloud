list =[1,2,3,4]
  #   [0,1,2,3] == 3+1=4  ye iske index hai agar index badana ho toh  total index + 1 krke bada sakte 
#list .append(67)  ye niche vala 
b=40 
new_list=[0]*(len(list)+1)
for i in range(len(list)):
    new_list[i]=list[i]
new_list[len(list)]=89
print(new_list)    
import random
def coin_toss():
    res=random.choice(["HEAD","TAILL"])   # ye function se ham choice kr sakte hai 
    print("result=",res)   
coin_toss()    #function mai hamesha last mai def mai diya gya function likhna padta hai



import random
def game():
    answer=["yes sure", "bilkul"
            ,"milega yr","haa","lagta nhi"]
    print(random.choice(answer))
question=input("what's your question")    
game()

def Voting(name, age):
    if age >= 18:
        return f" hello {name} you are elligible for vote"
    else:
        return f"hello {name} you are not elligible for vote" 


a = input("please enter your name: ")  
b = int(input("please enter your name: ")) 

Calling = Voting(a,b)
print(Calling)


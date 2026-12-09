

 
def Age(name,age):
    if age <= 18:
          return f" hello {name} , Congratulation you are elligible"
    else:
          return f" hello {name}, your age is {age}, you are not elligible"


name = input("Please Enter your Name: ")
age  = int(input("please Enter your age: "))

c = Age(name,age)
print(c)

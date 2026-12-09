
def oddeven(number):
    if number % 2 == 0:
       return f"{number} is even "
    else:
       return f"{number} is odd "

n = int(input("Please enter any number: "))  

c = oddeven(n)
print(c)

# 1 
# an argument is something that you pass into a function when you call a function,
# and a parameter is something that defines what arguments need to be sent. These are "rules"
# for how the function is called. Parameter is another word for rule. 

# 2
# return (42)

# 3 
# return (42)
# print (42)

# 4a
def say_hello():
    print("Hello")

# 4b
def hello_to(name):
    print(f"Hello,{name}")

# 4c
def add(a , b):
    return a + b

# 4d
def can_vote(age):
    return age >= 18

# 4e
def add_multiple(n):
    total = 0

    for i in range(0,n):
        user_number = float(input("Please enter a number: "))
        total += user_number
    
    return total

x = 20
print(x)
x = 40
print(x)

# Arithmetic operation 
a = 5
b = 10

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)
print(a//b)

q= 2
p= 2

print(q+p)
print(q-p)
print(q*p)
print(q/p)
print(q%p)

def calculator(s,p):
    print(s+p)
    print(s-p)
    print(s*p)
    print(s%p)
    print(s/p)

calculator(1,1)
calculator(5,4)

# function without parameter and without return type
def cal1():
    print(10+10)
cal1()
cal1()

# function with parameter and without return type
def cal2(x,y):
    print(x+y)
cal2(1,1)
cal2(10,2)

# function with parameter and with return type
# Give , Show
def cal3(a,c):
    return a + c

q = cal3(3,2)
print(q)

# day 3

# introvert      extrovert 
# calm            loud
# less social     more outing
# less outing     more social

# Human
# Properties - height , weight , age
# Methods - talk() , eating

# Vehicle 
# Properties - color , type , companyName
# Methods - start() , stop()

# Bank acc
# Properties - bal , type , IFSC code , accNo 
# Methods - withdrawl() , deposit()

q1 = 10
print(q1)
print(type(q1))
# 10, 3, 2, 6, 7

q2 = 10.4
print(q2)
print(type(q2))
# 10.6 , 12.5 , 11.3 , 10.5 

q3 = True
print(q3)
print(type(q3))
# True / False

q4 = False
print(q4)
print(type(q4))

q5 = "vaibhav"
print(q5)
print(type(q5))
# A,a,"123","AB123","12dsa","@#$%^QWE#@"

# comparison operation 
# enity < entity ---> comparison --> boolean --> True or False
# < , > , <= , >= , == , != 

print(2<3)
print(2>3)
print(2==3)
print(5<=5)
print(5>=5)
print(5!=9)
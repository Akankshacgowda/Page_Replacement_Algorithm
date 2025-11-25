#addidtion
print(10+3+24)
print(+23)
print(100+10.5)
#subtraction
print(100-25-6)
print(-87)
print(-25-25)
# *
print((-24)*(-45))
print(6*7*8)
# **
print(2**24)
print(3*3)
# //
print(12//4)
print(34//7)
# /
print(12/3)
print(34/7)
# %
print(23%2)
print(4%23)


#relational
print(10>5)
print(25<3)
print(True<False)
print((True+True)<=(True-False))
print((5*5)<(5**2))
print((5*5)<=(5**2))
print(True!=False)
print(10==[10])

#logical
print(((10+3)>=(2**4))and(True and True)and(True-True))
print((True and False)or(True and (13<8))or(False))
print(not(True and False and True))

#bitwise

#assignment
g = 100,200,300
print(g)
print(type(g))

a=10
b=20
sum=a+b
print(a)
print(b)
print(sum)

a=25
b=45
b-=a 
a+=b
print(a)
print(b)

x1=2
y1=3
x1+=y1
print(x1)
print(y1)
y1+=x1
print(x1)
print(y1)


x2=40
y2=20
x2=x2-y2
#x2-=y2
#print(x2)
#print(y2)
x2=y1-x1

#identity 
a= 200
b=100
c=10**2
d=200
print(id(a))
print(id(b))
print(id(c))
print(id(d))
print(a is b)
print(b is c)
print(d is d)
print(a is not c)

#membership
s1="aadABC"
print("A" in s1)
print("aac" in s1)
print("aad"not in s1)

#control loop statemt
#if
#n=int(input("enter num: "))
#if n%3==0 and n%5==0:
 #   print("positive")
#print("prog exec")                                                                            


a=True
if a==False:
    print("positive")
print("program exec")

#if-else
#age=int(input("enter age: "))
#if 18<= age <= 80:
 #   print("you can vote")
#else:
 #   print("not allowed")
#print("thank you")

#elif
marks=int(input("enter ypur marks: "))
if 65 <= marks <= 100:
    print("Distinction")
elif 55 <= marks <= 64:
    print("First Class")
elif 35 <= marks <= 54:
    print("Second class")
else:
    print("Better luck next time")
print("study well")
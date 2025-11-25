def isevenodd(n):
    return n % 2 == 0
sr = int(input("enter start val: "))
er = int(input("enter end val: "))
if sr>er:
    print("Invalid input")

print("Odd Number: ")
for i in range(sr , er-1):
    flag=isevenodd(i)
    if flag==False:
        print(i)
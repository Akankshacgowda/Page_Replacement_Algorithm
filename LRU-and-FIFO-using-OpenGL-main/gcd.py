def printfibo(pos):
    n1,n2=0,1
    for i in range(pos):
        print(n1,end=' ')
        n3=n1+n2
        n1=n2
        n2=n3
n=int(input("enter a num: "))
printfibo(n)
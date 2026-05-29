def add(S,K) :
    return S + K
def sub(S,K) :
    return S - K
def mul(S,K) :
    return S * K
def div(S,P) :
    return S / P
print("Select an operation : ")
print("a. Addition\nb. Subtraction\nc. Multiplication\nd. Division")
choice = input("Enter (a/b/c/d) : ")
num1 = int(input("Enter the first number : "))
num2 = int(input("Enter the second number : "))
if choice == "a" :
    print(num1,"+",num2,"=",add(num1,num2))
elif choice == "b" :
    print(num1,"-",num2,"=",sub(num1,num2))
elif choice == "c" :
    print(num1,"*",num2,"=",mul(num1,num2))
elif choice == "d" :
    print(num1,"/",num2,"=",div(num1,num2))
else :
    print("This is an invalid option")
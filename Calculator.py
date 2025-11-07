def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    if b!=0:
      return a/b
    else:
        print("is not divisible!")

def pow(a,b):
    return a**b       

def avg(a,b):
    return (a+b)/2


while True:
    print("advance calculator")
    print("[1].Addtion (+)")
    print("[2].Subtraction (-)")
    print("[3].Multiplication (*)") 
    print("[4].Division (/)")
    print("[5].Power (**)")
    print("[6].Average (avg)")
    print("[7].Exit")

    choice = input("Enter a number(1-7):")
    if choice in ['1','2','3','4','5','6','+','-','*','/','**','avg']:
        a=float(input("Enter anumber:"))
        b=float(input("Enter anumber:"))
            
        if choice == '1' or choice == '+':
            print("Result",add(a,b))
        elif choice == '2' or choice == '-':
            print("Result",sub(a,b))
        elif choice == '3' or choice =='*':
            print("Result",mul(a,b))
        elif choice == '4' or choice =='/':
            print("Result",div(a,b))
        elif choice == '5' or choice =='**':
            print("Result",pow(a,b))
        elif choice == '6' or choice == 'avg':
            print("Result",avg(a,b))
    elif choice == '7':
        print("Exit.... Good By!") 
        break
    else:
        print("Please select number(1-7) or symbol (+, -, *, /, **, avg)")       
             
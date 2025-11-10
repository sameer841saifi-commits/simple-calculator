#simple calculater
a = int(input("enter the first number :-"))
b = int(input("enter the second number :-"))
choice = input("enter the choice +,-,*,/  :- ")
if choice == '+' :
    print(a,"+",b,":-",a+b)
elif choice == '-' :
    print(a,"-",b,":-",a-b)
elif choice == '*' :
    print(a,"*",b,":-",a+b)
elif choice == '/' :
    print(a,"/",b,":-",a-b)
else:
    print("invalid choice")

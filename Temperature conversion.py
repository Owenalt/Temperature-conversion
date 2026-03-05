#main menu where the options are displayed and the user decides
def menu():
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    option=input("1 or 2?: ")
    if option=="1":
        c_to_f()
    elif option=="2":
        f_to_c()
    else:
        print("Invalid choice")

#converts celesius to fahrenheit
def c_to_f():
    num=float(input("Enter the number to be converted: "))
    num=(num*9/5)+32
    print("That is ",num,"in Fahrenheit")

#converts fahrenheit to celsius
def f_to_c():
    num=float(input("Enter the number to be converted: "))
    num=(num-32)*5/9
    print("That is ",num,"in Celsius")

def main():
    menu()

main()

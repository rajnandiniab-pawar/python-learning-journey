#3. Write a program which accepts one number and prints factorial of that number.
def factorial(no):
    fact = 1
    for i in range(1,no+1,1):
        fact = fact * i

    return fact

def main():
    num = int(input("Enter the number whose factorial you want to find: "))

    result = factorial(num)

    print(f"Factorial of {num} is {result}")

if __name__ == "__main__":
    main()

    #3 no =3 
    #3*2*1
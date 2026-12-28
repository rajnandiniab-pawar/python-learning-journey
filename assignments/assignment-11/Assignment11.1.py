#1. Write a program which accepts one number and checks whether it is prime or not.
#Input: 11 Output: Prime Number
def chkprime(value):
    count = 0

    if value <= 1:
        return False

    for i in range(2,(value// 2)+1 ,1):
        
        if value % i == 0:
            count = count + 1

    if count == 0:
        return True
    else:
        return False       


def main():
    no = int(input("Enter the number which you want to check is prime or not: "))

    result = chkprime(no)

    if result == True:
        print(f"{no} is prime number.")
    else:
        print(f"{no} is not prime number.")

if __name__ == "__main__":
    main()


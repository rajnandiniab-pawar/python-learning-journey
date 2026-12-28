#3. Write a program which accepts one number and prints sum of digits.
#Input: 123 
# Output: 6

def sumdigit(no):
    sum = 0
    while(no !=0):
        digit = no % 10
        sum = sum + digit
        no = no // 10
    return sum 
 

def main():
    no = int(input("Enter the number: "))

    result = sumdigit(no)

    print(f"sum of digits of number {no} is {result}.")

if __name__ == "__main__":
    main()


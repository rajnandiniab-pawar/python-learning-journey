#4. Write a program which accepts one number and prints reverse of that number.
#Input: 123
#Output: 321

def reverse(no):
    rev = 0
    while(no!=0):
        digit = no % 10
        rev = rev * 10 + digit 
        no = no // 10

    print(rev)

def main():
    no = int(input("Enter the number: "))

    reverse(no)

if __name__ == "__main__":
    main()



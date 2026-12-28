#5. Write a program which accepts one number and checks whether it is palindrome or not.
#Input: 121
#Output: Palindrome

def pallindrome(no):
    rev =  0
    num = no
    while(no != 0):
        digit = no % 10
        rev = rev * 10 + digit
        no = no // 10

    if rev == num:
        return True
    else:
        return False

def main():
    no = int(input("Enter the number: "))

    result = pallindrome(no)

    if result == True:
        print("Pallindrome.")
    else:
        print("not a pallindrome.")

if __name__ == "__main__":
    main()



#Write a program which accepts one number and prints count of digits in that number.
#Input: 7521
#Output: 4

def count(num):
    count = 0

    if num == 0:
     return 1
    elif num < 0:
       num = -num
    
    while(num != 0):
        count = count +1 
        num = num // 10
    return count

def main():
    no = int(input("Enter the number: "))

    result = count(no)

    print(f"Number of digits in {no} are {result}.")

if __name__ == "__main__":
    main()



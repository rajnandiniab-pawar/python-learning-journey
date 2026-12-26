"""
write a program which accepts one number and checks whether it is divisible by 3 and 5.
input : 15
output : Divisible by 3 and 5
"""
def chkDivisible(no):
    if no % 3 == 0 and no % 5 == 0:
        return True
    
def main():
    value = int(input("Enter the number which you want to check: "))

    ans = chkDivisible(value)

    if(ans == True):
        print(f"{value} is divisible by 3 and 5.")
    else:
        print(f"{value} is not divisible by 3 and 5.")

if __name__ == "__main__":
    main()
"""
write a program which contains one function named as chkGreater() that accepts two numbers and prints the greater number.
input:10 20
output:20 is greater
"""
def chkGreater(no1 , no2):
    if(no1 > no2):
        return no1
    else:
        return no2

def main():
    value1 = int(input("Enter first number: "))
    value2 = int(input("Enter second number: "))
    ans = chkGreater(value1 , value2)

    print(f"{ans} is greater.")

if __name__ == "__main__":
    main()


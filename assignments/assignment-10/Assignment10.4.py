"""
write a proram which accepts one number and print all even numbers till that number.
input: 10
output: 2 4 6 8 10
"""
def DisplayEven(no):
    for i in range(1,no+1):
        if i % 2 == 0:
            print(i)
def main():
    value = int(input("Enter the number till which you want to display the even numbers: "))
    DisplayEven(value)


if __name__ == "__main__":
    main()
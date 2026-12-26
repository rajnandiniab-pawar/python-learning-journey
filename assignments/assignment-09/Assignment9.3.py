"""
write a program which accepts one number and prints sqaure of that number.
input : 5
output : 25
"""
def square(no):
    ret = no * no
    return ret

def main():
    number = int(input("Enter the number whose square you want to do: "))

    result = square(number)
    print(f"square of {number} is {result}")


if __name__== "__main__":
    main()
"""
write a program which accepts one number and prints cube of that number.
input : 2
output : 8
"""
def cube(no):
    result = no * no * no
    return result

def main():
    value = int(input("Enter the number whose cube you want to do: "))

    ans = square(value)
    print(f"cube of {value} is {ans}")


if __name__ == "__main__":
    main()
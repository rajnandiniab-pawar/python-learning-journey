#Write a program which accepts one number and prints sum of first N natural numbers.

def naturalnosum(num):
    sumfact = 0
    for i in range(1,num+1):
        sumfact = sumfact + i
    return sumfact

def main():
    i = int(input("Enter the number:"))

    add = naturalnosum(i)

    print(f"sum of first {i} natural numbers is {add}.")

if __name__ == "__main__":
    main()


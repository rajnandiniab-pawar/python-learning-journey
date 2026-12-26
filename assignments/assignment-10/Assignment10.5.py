"""
write a proram which accepts one number and print all odd numbers till that number.
input: 10
output: 1 3 5 7 9 
"""
def DisplayOdd(size):
    for i in range(1,size+1):
        if i % 2 != 0:
            print(i)

def main():
    value = int(input("Enter the number till which you want to display the even numbers: "))
    DisplayOdd(value)

if __name__ == "__main__":
    main()

    
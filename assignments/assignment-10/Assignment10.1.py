"""
write a program which accepts one number and prints multiplication table of that number.
input : 4
output : 4 8 12 16 20 24 28 32 36 40
"""
def mulTable(no):
    
    result = None
    for i in range(1,11):
     result = i * no
     print(result)
    
def main():
    value = int(input("Enter the number whose multiplication table you want: "))
    mulTable(value)

if __name__ == "__main__":
   main()
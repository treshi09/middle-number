# Write a program to calculate the product of the middle digits of a number.

num = int(input("Enter the number: "))
t = num
numLen = 0

while t > 0:
    numLen = numLen + 1
    t = int(t / 10)

if numLen >= 4:
    original_numLen = numLen
    numLen = int(numLen / 2)
    chk = 0
    midTwo = 1

    while num > 0:
        rem = num % 10
        if chk == numLen:
            midOne = rem
        elif chk == (numLen - 1):
            midTwo = rem

        num = int(num / 10)
        chk = chk + 1

    if original_numLen % 2 == 0:
        prod = midOne * midTwo
        print(f"Product of middle digits ({midOne} and {midTwo}) = {prod}")
    else:
        print(f"Middle digit is {midOne}. There is no second middle digit to multiply.")
else:
    print("It's not a 4 or more than 4-digit number!")
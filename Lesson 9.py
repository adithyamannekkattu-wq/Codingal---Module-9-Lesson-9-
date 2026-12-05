'''num=int(input("Enter a number: "))
print(f"{num}^{num}={num^num}")
print(f"{num}^0={num^0}")
num1=int(input("Enter another number: "))
print(f"{num}^{num1}^{num}={num^num1^num}")'''

'''lis=[1, 2, 1, 1, 3, 4, 2, 4, 3]
print(f"List: {lis}")
odd_number=1^2^1^1^3^4^2^4^3
print(f"odd-occuring: {odd_number}")

lis2=[3, 7, 5, 3, 5]
question=int(input("Which number in [3, 7, 5, 3, 5] appears once?: "))
odd=3^7^5^3^5
print(f"List: {lis}  odd occuring: {odd}")'''

num=int(input("Enter a number: "))
binary=bin(num)[2:]

answer=input(f"Is the 0th bit of {num} ON?: ")
if num&1==1:
    print("Yes it is")
else:
    print("No its not")
n = int(input("Enter the value of terms: "))
sum = 0
i = 1
while i<=n:
    sum = sum + i
    i += 1

print("Total: ",sum)

#infinite
# i = 1
# while i > 0:
#     print(i)
#     i+=1

num = int(input("Enter a number to check: "))
temp = num
sum = 0
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10
if sum == num:
    print(num, "is an amstrong number")
else:
    print(num, "is not an amstrong number")
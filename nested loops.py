string = input("Enter a word: ")
char = input("Enter a specific letter: ")

i = 0
count = 0
while (i < len(string)):
    if (string[i] == char):
        count = count +1  
    i = i + 1

print("The number of times occured: ", count)

lower  = int(input("Enter the lower range: "))
upper = int(input("Enter the upper range: "))

for num in range(lower, upper+1):
    if num>1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            print(num)

for i in range(1,5):
    for j in range(1,5):
        print('#', end='')
    print()


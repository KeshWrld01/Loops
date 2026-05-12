n = int(input("Enter the number whose sum you wish: "))
sum = 0
for i in range(1, n+1):
    sum = sum + i
print(sum)


string = 'Triumph'

string2 = ('')

for i in string:
    string2 = i + string2
print('original string ', string)
print('reversed string ', string2)

n = int(input("ENter a number "))
print ("numbers from {0} to {1} are ".format(n,1))
for i in range(n, 0, -1):
    print(i)
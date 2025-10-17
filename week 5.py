
#1.
import random
roll = int(input("how many dice to roll?"))
list_roll = []
for i in range(roll):
    list_roll.append(random.randint(1, 6))
print(list_roll)
print(sum(list_roll))


#2.
num = []
while True:
    nums = input("enter a number")
    if nums == "":
        break
    try:
        float(nums)
        num.append(nums)
    except ValueError:
        print("please enter a valid number")
print(num.sort(reverse=True))
print(num)
great_five = num[:5]
print(great_five)


#3.
n = int(input("enter a number"))
if n < 2:
    print(f"{n} is not a prime number")
else:
    for num in range(2, n):
        if n % num == 0:
            print(f"{n} is not a prime number")
            break
    else:
        print(f"{n} is a prime number")

#4.
name_cities = []
for j in range(5):
    name_cities.append(input("Enter city name: "))
print(name_cities)
for name in name_cities:
    print(name)

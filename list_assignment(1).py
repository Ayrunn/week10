#python list

numbers = [3, 23, 12, 7, 9, 15, 8, 44, 27, 30]

size = 10

#print list with -
print("1) List:")
i = 0
while i < size:
    print(numbers[i], end="")
    if i < 9:
        print("-", end="")
    i = i + 1
print()

#print list in reverse
print("2) Reversed list:")
i = 9
while i >= 0:
    print(numbers[i], end="")
    if i > 0:
        print("-", end="")
    i = i - 1
print()

#find smallest and largest
smallest = numbers[0]
largest = numbers[0]

i = 0
while i < size:
    if numbers[i] < smallest:
        smallest = numbers[i]
    if numbers[i] > largest:
        largest = numbers[i]
    i = i + 1

print("3) Smallest:", smallest)
print("   Largest:", largest)

#sum and average
total = 0
i = 0

while i < size:
    total = total + numbers[i]
    i = i + 1

average = total / size

print("4) Sum:", total)
print("   Average:", average)

#search for a number
search = int(input("5) Enter number to search: "))
found = False

i = 0
while i < size:
    if numbers[i] == search:
        found = True
    i = i + 1

if found:
    print("   Number is in the list")
else:
    print("   Number is NOT in the list")

#sort list
temp = numbers.copy()
sorted_numbers = []
temp_size = size

while temp_size > 0:
    smallest = temp[0]
    pos = 0

    i = 0
    while i < temp_size:
        if temp[i] < smallest:
            smallest = temp[i]
            pos = i
        i = i + 1

    sorted_numbers.append(temp.pop(pos))
    temp_size = temp_size - 1

print("6) Sorted list:")
i = 0
while i < size:
    print(sorted_numbers[i], end="")
    if i < 9:
        print("-", end="")
    i = i + 1
print()

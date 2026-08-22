
'''
numbers = [3, 10, 15, 54, 75, 25, 23]
div3 = [n for n in numbers if n % 3 == 0]
div5 = [n for n in numbers if n % 5 == 0]
div8 = [n for n in numbers if n % 8 == 0]
print("Divisible by 3:" ,div3 if div3 else "None")
print("Divisible by 5:" ,div5 if div5 else "None")
print("Divisible by 8:" ,div8 if div3 else "None")
'''
'''
nums = [10,3,5,6,7,8,9,24,3,5,6,7,89]
smallest = min(nums)
largest = max(nums)
small_index = nums.index(smallest)
large_index = nums.index(largest)
nums[small_index],nums[large_index] = nums[large_index],nums[small_index]
print("smallest:",smallest)
print("largest:",largest)
print("After swaping:",nums)
'''
'''
nums = [-1,3,34,-8,-9,1]
nums[nums.index(1)] = 100
print(nums)
'''
'''
list1 = [1,2,3,4]
list2 = [3,4,5,6]
average = (sum(list1) + sum(list2) / len(list1) + len(list2))
print("Average:",average)
'''
'''
numbers = int(input("Enter a number: "))
if numbers % 3 == 0:
    num = numbers + 5
print(num)
'''
'''
numbers = [3, 10, 15, 54, 75, 25, 23]
for num in numbers:
    if num % 3 == 0 and num % 5 != 0:
        print(num)
'''
'''
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
for i in numbers:
    if i > 20:
        print(i)
'''
'''
numbers = [-1,3,34,-8,9,3]
for i in numbers:
    if i > 0:
        print(i)
'''
'''
numbers = [1,2,3,4,5,6,7,8,9]
count = len(numbers)
print(count)
'''
'''
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if (a + b + c) % 5 == 0:
    print("Sum is divisible by 5")
else:
    print("Sum is not divisible by 5")
'''
'''
numbers = [10,3,5,6,7,8,9,24,3,5,6,7,89]
for num in numbers:
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            print(num)
'''
'''
numbers = [-1, 3, 34, -8, -9, 1]
print("List:", numbers)
print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
numbers.append(10)
print("Append:", numbers)
numbers.remove(34)
print("Remove:", numbers)
numbers.sort()
print("Sort:", numbers)
numbers.reverse()
print("Reverse:", numbers)
'''
'''
numbers = list(range(1, 10))
average_number = 0
for num in numbers:
    if num % 2 == 0:
        average_number += 1
print("List:", numbers)
print("average list numbers:", average_number)
'''
'''
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
if num1 % 5 == 0:
    print("Square of", num1, "is", num1 ** 2)
else:
    print(num1, "is not divisible by 5")
if num2 % 5 == 0:
    print("Square of", num2, "is", num2 ** 2)
else:
    print(num2, "is not divisible by 5")
'''
'''
number = [10,3,5,6,7,8,9,24,3,5,6,7,89]
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]
prime = []
even = []
odd = []
for num in numbers:
    # Check even and odd
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
    if num > 1:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            prime.append(num)
print("Prime numbers:", prime)
print("Even numbers:", even)
print("Odd numbers:", odd)
'''
'''
numbers = [-1, 3, 34, -8, -8, -9, 1]
result = []
for num in numbers:
    if num >= 0 and num % 3 != 0:
        result.append(num)
print("After removing negative and divisible by 3:", result)
'''
'''
numbers = [-1, 3, 34, -8, -8, -9, 1]

result = []

for num in numbers:
    if num >= 0 and num % 3 != 0:
        result.append(num)

print("After removing negative and divisible by 3:", result)
'''
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

total = sum(numbers)
count = len(numbers)
average = total / count

print("Sum =", total)
print("Count =", count)
print("Average =", average)
'''
'''
um = 1578693
for i in range(1, 11):
    if num % i == 0:
        num = num - 100
        print(i, "is divisible →", num)
    else:
        print(i, "is not divisible")
'''
'''
words = ["university"]
vowels = "aeiou"
for word in words:
    count = sum(1 for ch in word.lower() if ch in vowels)
    print(word, ":", count)
'''
'''
my_list = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]
print(my_list[12])
my_list.insert(9, 59)
print(my_list)
'''
'''
my_list = [-1, 3, 34, -8, -9, 1]
squared = [x ** 2 for x in my_list]
print(squared)
'''
'''
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(a // b)
'''
my_list = [10,3,5,6,7,8,9,24,3,5,6,7,8,54,7,8,621,57,24,3,5,6,4]
unique_values = list(set(my_list))
print(unique_values)
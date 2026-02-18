numbers = [50, 60, 10, 30, 80]  # list of numbers
names = ['rohan', 'mohan', 'sohan']  # list of strings

mixed = ["rohan", 50, 50.4, True]

print(names[0])
print(names[-1])  # negative index also allowed


#  slicing
numbers = [50, 60, 10, 30, 80]
# list[start : end : step]
print(numbers[1:4])

# mutable
print(numbers)
numbers[0] = 100
print(numbers)


# Important Methods

# 1. append()
l1 = [1, 2, 3, 4]

print("before:", l1)
l1.append(5)
print("after:", l1)


# 2. insert
l1.insert(2, 100)
print("after insert: ", l1)


# koi bhi iterable(list , tuple etc) ko last me add krta hi
l1.extend((200, 300))
print("after extend: ", l1)


# remove
l1.remove(100)  # only remove if element is present otherwise throw error
print("after removing 100 :", l1)

# pop
l1.pop()
print("after pop: ", l1)

# clear
# l1.clear()
# print("after clear: ", l1)


# index
# find the index of first occuring element but if element is not present then error throw
print(l1.index(200))

print(l1.count(200))

l1.insert(2, 300)
l1.insert(1, 100)

print("before sorting: ", l1)
l1.sort()
print("after sorting: ", l1)

l1.sort(reverse=True)
print("after reverse sorting: ", l1)

l1.reverse()
print("reverse the array: ", l1)


# built in functions

print(len(l1))
print(max(l1))
print(min(l1))
print(sum(l1))

print("\nloops in list")
for num in l1:
    print(num)


# indexing loop
print("\nindexing loop")
for i in range(len(l1)):
    print(l1[i])


squares = [x*x for x in range(5)]
print("sqaure of numbers: ", squares)


# create a array of even number from 1 to 10
arr = [x for x in range(11) if x % 2 == 0]
print("even number list :", arr)


# copy and reference
arr1 = arr  # pure reference
print("before arr: ", arr)
print("before arr1: ", arr1)
arr1[0] = 100

print("after arr: ", arr)
print("after arr1: ", arr1)


# how to make copy
arr_copy = arr.copy()
arr_copy[0] = 2000
print("after arr: ", arr)
print("after arr_copy: ", arr_copy)


# destructure
info = ["Rohan", "kumar", 30]
first_name, last_name, age = info
print(first_name, last_name, age)


# swapping
temp = [1, 2, 3, 4]
temp[0], temp[1] = temp[1], temp[0]   # a,b = b,c
print(temp)


mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# flatten kro
print("before: ", mat)

flat = [num for row in mat for num in row]
print(flat)

# numbers = [10,20,30,40,50,60]

# def linearfunction(numbers,target):
#     for i in range(len(numbers)):
#         if target == numbers[i]:
#             # print(i)
#             return i
#             # found = True
#     return "element not found"

        
# print(linearfunction(numbers,200))


# def demo():
#     print("A")

#     for i in range(5):
#         print(i)

#         if i == 2:
#             break
#     print("B")

# x = demo()
# print(x)

# numbers = [5, 10, 15, 20, 25]
# target = int(input("Enter the element :"))

# def linear_function(numbers , target):
#     for i in numbers: # we can use number[0] and number[4]
#         if  target == i:
#             return i
#     return -1
    

# x = linear_function(numbers, target)
# print(x)




# import random

# min_num = int(input("Enter the minimum number  :"))
# max_num = int(input("Enter the maximum number  :"))
# size = int(input("Enter the size of the list number :"))
# numbers = [random.randint(min_num,max_num) for _ in range(size)] # it use the list braket and for in range the size 

# print(numbers)

# target = int(input("Enter the number :"))
# def function_count(numbers,target):
#     count = 0
#     for i in numbers:
#         if target == i:
#             count += 1
#     return count

# count = function_count(numbers, target)
# print(f"The count of the number {count} ")


numbers= [12, 90, 45, 3, 100, 78]


def larg(numbers):
    max_value = 0
    for i in numbers:
        if (max_value <i):
            max_value = i
        else:
            continue
    return max_value
            
print(larg(numbers))
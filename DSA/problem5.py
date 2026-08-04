# numbers = [1, 8, 4, 10]

# def main(numbers):
#     smallesteven = float("inf")
#     for i in numbers :
#         if i % 2 == 0:
#             if i < smallesteven:
#                 smallesteven =i
        
#     return smallesteven


# x = main(numbers)
# print(x)




# numbers = [10, 75, 30, 90, 45, 100, 15]

# def num(numbers):
#     count = 0
#     for i in numbers:
#         if i > 50:
#             count +=1
#         else:
#             continue
#     return count

# x = num(numbers)
# print(x)




# numbers = [12, 90, 45, 3, 100, 78]
# def fun(numbers):
#     largest = float('-inf')
#     smallest = numbers[0]
#     for i in numbers:
#         if i > largest:
#             largest = i
#         if i < smallest:
#             smallest = i
#     return largest - smallest

# x = fun(numbers)
# print(x)


# numbers = [10, 20, 30, 40, 50]

# def run(numbers):
#     total_sum = 0 
#     count = 0
#     for i in numbers:
#         count +=1
#         total_sum += i
#     return total_sum / count    
# x = run(numbers)
# print(x)



numbers = [12, 91, 45, 3, 100, 77]

def main (numbers):
    largestodd = float('-inf')
    secondodd = float('-inf')

    for i in numbers:
        if i % 2 != 0  :
            if i > largestodd :
                secondodd = largestodd
                largestodd = i
            elif i > secondodd and largestodd != i:
                secondodd = i 
                
    return secondodd
x = main(numbers)
print(x)
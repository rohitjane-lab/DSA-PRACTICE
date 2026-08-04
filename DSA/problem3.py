# numbers = [12, 90, 45, 3, 100, 78]

# def num(numbers):
#     max_num = numbers[0]
#     min_num = numbers[0]

#     for i in numbers:
#         if max_num < i: #12 < 90
#             max_num = i 
#         if min_num > i: #12 >3
#                 min_num = i   
        
#     return f"MAXIMUM = {max_num}\nMINIMUM = {min_num}"
    

# x = num(numbers)
# print(x)


'''# Normal case
[12, 90, 45, 3, 100, 78]

# Already sorted
[10, 20, 30, 40]

# Reverse sorted
[40, 30, 20, 10]

# Duplicate values
[100, 90, 90, 80]

numbers = [100, 90, 90, 80]'''



# numbers = [12, 90, 45, 3, 100, 78]

# def secondlargestno(numbers):
#     largest = numbers[0]
#     second = 0
#     for i in numbers:
#         if largest < i:
#             second = largest
#             largest = i
#         elif second < i:
#             second =i
#     return largest , second

# x = secondlargestno(numbers)
# print(x)




# problem smallet number 

# numbers = [12, 90, 45, 3, 100, 78]

# def small(numbers):
#     smallestno = numbers[0]
#     second_samllest = numbers[0]

#     for i in numbers:

#         if smallestno > i :
#             second_samllest = smallestno
#             smallestno = i
#         elif second_samllest > i and second_samllest != i:
#             second_samllest = i 
#     return smallestno,second_samllest


# x = small(numbers)
# print(x)




' problem of counting'

# numbers = [10, -5, 20, -8, 0, 15, -1]

# def posi(numbers):
#     positive = 0
#     negative = 0 
#     zero = 0
#     for i in numbers:
#         if i > 0:
#             positive +=1
#         elif i < 0:
#             negative +=1
#         elif i==0 :
#             zero +=1
#     return f"{positive}\n{negative}\n{zero}"

# x = posi(numbers)
# print(x)


' problem of largest odd number'

# numbers = [12, 19, 45, 8, 100, 77]

# def odd(numbers):
#     oddestno = float('-inf')
#     for i in numbers:
#         if (i % 2 != 0):
#             if oddestno < i:
#                 oddestno = i
#     return oddestno
# x = odd(numbers)
# print(x)


' problem of sum of even number '
# numbers = [10, 15, 22, 33, 40, 51]

# def sumofeven(numbers):
#     sum = 0
#     for i in numbers:
#         if (i % 2 == 0):
#             sum += i

#     return sum
# x =sumofeven(numbers)
# print(x)



# numbers = [12, 90, 45, 3, 100, 78]

# def num(numbers):
#     maxi=numbers[0]
#     mini=numbers[0]
#     secon_min = 0
#     secon_max = 0
#     for i in numbers:
#         if maxi < i:
#             secon_max = maxi
#             maxi = i
#         elif secon_max < i and secon_max != i:
#             secon_max = i 
#         if mini > i:
#             secon_min = mini
#             mini = i
#         elif secon_min > i and secon_min != i :
#             secon_min = i 
#     return secon_max,secon_min

# x = num(numbers)
# print(x)   



numbers = [12, 90, 45, 3, 100, 78]

def third(numbers):
    largest = second = third= numbers[0]
    
    for i in numbers:
        if largest < i :
            second = largest
            largest = i
        elif second < i :
            second = third
            second = i 
        elif third < i:
            third = i
        
    return largest,second,third

x =third(numbers)
print(x)

# numbers = [10, 20, 30, 40, 50]   # 60
# def main(numbers):
#     target = 60
#     for i in numbers:
#         for j in numbers:
#             if i+j == target:
#                 return i , j , i+j
#             else :
#                 continue
# x = main(numbers)
# print(x)

# time complaxity is  n 2


# numbers = [12, 19, 45, 8, 100, 77]
# def small(numbers):
#     smallest_odd = float("inf")

#     for i in numbers:
#         if i < smallest_odd :
#             smallest_odd = i 
    
#     return smallest_odd
# x = small(numbers)
# print(x)


# numbers = [10, 12, 15, 17, 20, 22, 25]


# def div(numbers):
#     count = 0
    
#     for i in numbers:
#         if i % 5 == 0 :
#             count +=1
#     return count
# x =div(numbers)
# print(x)

# numbers = [10,20,30,40,50]
# print(numbers)
# left = 0
# right = len(numbers)-1
# while left < right :
#     numbers[left] , numbers[right] = numbers[right] , numbers[left]
#     left +=1
#     right -=1
# print(numbers)


numbers = [1, 2, 3, 2, 1] 
def main(numbers):
    left = 0
    right = 4

    while left < right:
        if numbers[left] != numbers[right]:
            return False
        left +=1
        right -=1
    return True
x = main(numbers)
print(x)





def main(nums):
    left = 0
    right = 0
    arr = nums[:]


    while right < len(arr):
        if arr[right] != 0:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
        right += 1

    print("Final output:", arr)
    return arr


# print("Input:", numbers)
# main(numbers)
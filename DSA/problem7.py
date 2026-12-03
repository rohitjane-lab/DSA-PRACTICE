numbers = [0, 1, 0, 3, 12]

def main(nums):
    left = 0
    right = 0

    while right <len(nums) :  # 0<5 so end with upto 4 index
        if nums[right] != 0 and left != right: # 0,1,0
            nums[left] , nums[right] = nums[right] , nums[left]
            right +=1
            left +=1
        else:
            right +=1

    return nums

# x = main(numbers)
# print(x)





numbers = [0, 1, 0, 3, 12]

def red(nums):
    left = 0
    right = 0
    while right < len(nums):
        if nums[right] != 0:
            nums[left],nums[right] = nums[right] , nums[left]
            left +=1
            right +=1
        else:
            right +=1
    return nums

# x = red(numbers)
# print(x)



numbers = [1, 2, 2, 3, 3, 4, 5, 5]

def main(nums):
    left = 0
    right = 1

    while right < len(nums):
        if nums[left] == nums[right]:
            right +=1
        else:
            left +=1
            nums[left] = nums[right]
            right +=1
    return nums
# x = main(numbers)
# print(x)
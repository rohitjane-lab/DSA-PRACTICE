'THE PROBLEM IS SLIDING WINDOW '
'IT HAVE 2 TYPE '
'1 -- FIXED VALUE '
'2 -- VARIABLE SIZE '


nums = [2, 1, 5, 1, 3, 2]
k = 3

def max_value(num,k):
    max_sum = 0 
    window_sum = 0

    left = 0
    right = 0
    
    while right < len(num):
        window_sum += num[right]
        right += 1

        if right >= k :
            max_sum = max(max_sum,window_sum)

            window_sum -= num[left]
            left +=1

        
    return max_sum

# s1 = max_value(nums,k)
# print(s1)



nums = [2, 1, 5, 1, 3, 2]
k = 3

def max_int(num,k):
    max_value = 0
    current_value = 0 

    left = 0
    right = 0

    while right < len(num):
        if right < k :
            current_value += num[right]
            right += 1
        else :
            max_value = max(max_value, current_value)
            current_value -= num[left]
            left +=1 
            current_value += num[right]
            right +=1 
    return max_value

# v1 = max_int(nums,k)

# print(v1)


nums = [1, 3, 2, 6, -1, 4, 1, 8, 2]
k = 5

def average(num, k):
    max_average = 0
    current_average = 0

    left = 0
    right =0 

    while right < len(num):
        current_average += num[right]
        right += 1

        if right >= k :
            max_average = max(max_average ,(current_average/k))
            current_average -= num[left] 
            left +=1

    return max_average
v1 = average(nums,k)
# print(v1)


'THE AVERAGE OF THE SUM OF THE LIST '

nums = [1, 3, 2, 6, -1, 4, 1, 8, 2]
k = 5


def max_aveg(num,k):
    avera =[]
    current = 0

    left = 0
    right = 0

    while right < len(num):
        current += num[right]
        right += 1

        if right >= k :
            avera += [current / k]

            current -= num[left]
            left += 1
    return avera

# v2 = max_aveg(nums ,k )
# print(v2)



'Problem 3 — Variable-Size Sliding Window minimum length '


nums = [2, 1, 5, 2, 3, 2]
target = 7

def main(num,tar):
    sum = 0
    length = 0
    mini_len = float('inf')
    left = 0
    right = 0

    while right < len(num) :

        if sum >= tar:

            if mini_len > length:
                mini_len = length
            
            sum = sum - num[left]
            length -= 1
            left += 1

        else:
            sum += num[right]
            length += 1
            right += 1

    return mini_len

# v1 = main(nums,target)
# print(v1) 


'problem - 4 : THE Longest Subarray With Sum ≤ Target'

nums = [2, 1, 3, 2, 1, 1, 2]
target = 6

def maxi(num,tar):
    length = 0
    max_sum = 0
    maximum= float('-inf')
    left = 0
    right = 0

    while right < len(num):
        max_sum += num[right]
        length += 1
        right += 1

        while max_sum > tar:
            max_sum -= num[left]
            length -= 1
            left += 1
            

            if maximum < length:
                maximum = length 

                
    return maximum

# v2 = maxi(nums,target)
# print(v2)

'problem 3 - Maximum length, sum < target'

nums = [1, 2, 1, 0, 1, 1, 0]
target = 4

def main(num,tar):
    length = 0
    maximum_len = float('-inf')
    sum = 0

    left = 0
    right = 0

    while right < len(num):

        sum += num[right]
        right += 1
        length += 1

        while sum > tar:
            sum = sum - num[left]
            length -= 1
            left += 1
           

        if maximum_len < length : 
          maximum_len = length      

    return maximum_len

# s1 = main(nums,target)
# print(s1)

'PROBLEM 4 -— Longest Subarray with Sum ≤ Target'

nums = [2, 1, 3, 2, 1, 1, 2]
target = 6

def man(num,tar):
    left = 0 
    right = 0
    sum = 0

    maximum = float('-inf')
    length = 0

    while right < len(num):

        sum += num[right]
        length += 1
        right += 1

        while sum > tar :
            sum =sum - num[left]
            length -= 1
            left += 1

        if maximum < length:
            maximum = length 
    return maximum

# val = man(nums,target)
# print(val)


'Find the minimum length of a contiguous subarray whose sum is ≥ 7  "15 > 7" '


nums = [2, 3, 1, 2, 4, 3]
target = 7

def main(num,tar):
    right = 0
    left = 0
    sum = 0

    minimum = float('inf')
    length = 0

    while right < len(num):

        sum += num[right]
        length  += 1
        right += 1

        while sum >= tar:
            if minimum > length:
                minimum = length 
            sum -= num[left]
            length -= 1
            left += 1

    return minimum


# va= main(nums,target)
# print(va)


s = "abcabcbb"

def main(s):
    left = 0
    right = 0 
    window = set()

    max_length = float('-inf')
    length = 0

    while right < len(s):
        while s[right] in window  :
            window.remove(s[left])
            left += 1

        window.add(s[right])
        right += 1
        length = right - left
        
        if max_length < length :
            max_length = length

    return max_length
# v1= main(s)
# print(v1)




s = "abcabcbb"

def main(s):
    left = 0
    right = 0 
    window = set()

    max_length = float('-inf')
    length = 0

    while right < len(s):
        if s[right] in window :
            
            window.remove(s[left])
            length -= 1
            left += 1

        else: 
            window.add(s[right])
            length += 1
            right += 1 
            if max_length < length :
                max_length = length

    return max_length
v1= main(s)
print(v1)



'Find the maximum length of a contiguous subarray whose sum is less than or equal to 5.'

nums = [2, 1, 2, 3, 1, 1, 1]
target = 5

def men(num,target):
    left = 0
    right = 0 
    sum = 0
    miin = float('-inf')
    length = 0

    while right < len(num):
        sum += num[right]
        length += 1
        right += 1

        while sum > target :
            sum -= num[left]
            length -= 1
            left += 1

        if miin < length :
            miin = length 
    return miin 

# ro = men(nums,target)
# print(ro)
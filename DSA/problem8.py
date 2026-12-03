
'1 -REMOVE STRING PROBLEM'

chars = ["h", "e", "l", "l", "o"] 

def reo(char):
    left = 0
    right = len(char)-1
    while left < right:
        

            char[left] ,char[right] = char[right], char[left]
            left +=1
            right -=1
    return char


x = reo(chars)
print(x)


'2- REMOVE SPESIFIC VALUE'



nums = [3,2,2,3]
val = 3
def run(num,val):

    
    left = 0
    right = 0
    while right < len(num):
        if num[right] != val:
             num[left],num[right] = num[right],num[left]
             left +=1
             right +=1
        else:
             right += 1
             

    return num
x = run(nums,val)
print(x)

'3- SUBSEQUENCE '

s = "agc"
t = "ahbgdc"

def main(s,t):
    # flag = True 
    left = 0 
    right = 0

    while left < len(s) and right < len(t):
        if s[left] == t[right]:
            left +=1
            right +=1
            # flag = True
        else :
            right +=1
            # flag = False
    return left == len(s)
    
x = main(s,t)
print(x)


nums = [-4, -1, 0, 3, 10]

def ready(num):
    left = 0
    right = len(num)-1
    result = [0] * len(num)
    position =  len(result)-1
    while left <=right :
        if abs(num[left]) < abs(num[right]):
            result[position]= num[right] **2
            position -=1
            right -=1
        else:
            result[position] = num[left]**2
            left +=1
            position -=1

    return result
x = ready(nums)
print(x)



'THE PROBLEM IS THE PALINDROME SO THE STRING ARE WANTED TO REPEAT AND SAME '

string = "A man, a plan, a canal: Panama"

def palindrome(s):
    left = 0 
    right = len(s)-1

    while left < right:


        while left < right and not s[left].isalnum():
            left += 1

        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() == s[right].lower():
            right -= 1
            left += 1
        else :
           return False
    return True
s1 =palindrome(string)
print(s1)   
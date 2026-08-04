numbers = [12, 90, 45, 3, 100, 78]

def min_val(numbers):
    min_value = numbers[0]
    for i in numbers:
        if min_value > i: # 12> 90
            min_value = i
        else:
            continue
    return min_value

x = min_val(numbers)
print(x)
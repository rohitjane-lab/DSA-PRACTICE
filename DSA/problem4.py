num = [12, 90, 45, 3, 100, 78]
n1 = [12, 90, 45, 80]
n2 = [100, 90, 90, 80]
n3 = [-10, -20, -5, -30]

def secondno(n3):
    largest = float('-inf')
    second = float('-inf')
    for i in n3:
        if largest < i :
            second = largest
            largest =i
        elif second < i and largest !=i:
            second = i
    return  [largest ,second]

x = secondno(n3)
print(x)
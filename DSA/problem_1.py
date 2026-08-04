number = [10,25,40,18,90,75,60]
target = 40
found = False
for i in range(len(number)):
    if (number[i]== target):
        print(i)
        found = True
        print(found)
        break

if not found:
    print("Element sre not ")

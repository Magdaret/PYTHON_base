'''
#Задача №1 easy "Two Sum"
nums = [2,11,7,15]
target = 11
result = []
a = 0
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            print("Nice!")
            result.append(nums[i])
            result.append(nums[j])
            print(result)
            break
'''
'''
#Задача №2 easy "Contains Duplicate"
a = False
massive = [1, 4, 3, 4]
for i in range(len(massive)):
    for j in range(i+1, len(massive)):
        if massive[i] == massive[j]:
            a = True
print(a)
'''
#Задача №3 Valid Parentheses
'''Меня долго не было теперь я снова в деле'''
'''
АЛГОРИТМ ДЕЙСТВИЙ:
1. Идём по строке направо
2. Открывающую скобку кладём в стек
3. При закрывающей достаём последнюю скобку и проверям пару в pairs,
если аргумента нет среди ключей словоря pairs, то скобка открвающая. 
4. Если пары нет или она не совпала -- False
5. Если дошли до конца и стек пуст -- True
'''

s = input()
stack = []
pairs = {')':'(', ']':'[', '}':'{'}

for i in s:
    if (i not in pairs):
        stack.append(i)
    elif not stack or stack.pop() != pairs[i]:
        print(False)
        break
    else:
        print(not stack)
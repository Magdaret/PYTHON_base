'''
Stack(стек) -- это одна из фундаментальных 
структур данных в программировании. Это линейный список
элементов доступ к которому ограничен только одним концом
-- его вершиной. Он работает по правилу
"последним пришёл -- первым ушел.
'''
'''
В классическом стеке доступны данные функции:
1. Push -- Добавление
2. Pop -- Удаление
3. Top -- Просмтор вершины
4. isEmpty -- Проверить пуст ли стек
'''
'''
# Пример
stack = []
stack.append(10) # Push (положили 10)
stack.append(20) # Push (положили 20)
stack.append(2) # Push (положили 2)
print(stack)
top = stack[-1] # Top (посмотрели вершину)
print(top)
element = stack.pop() # Pop (забрали 20, в стеке осталось только 10)
print(element)
top = stack[-1] # Top (посмотрели вершину)
print(top)
'''
'''
s = input()
stack = []
pairs = {')':'(', ']':'[', '}':'{'}

for i in s:
    if i not in pairs:
        stack.append(i)
    elif not stack or stack.pop() != pairs[i]:
        print(False)
        break
else:
    print(not stack)

'''




'''
АЛГОРИТМ ДЕЙСТВИЙ:
1. Идём по строке направо
2. Открывающую скобку кладём в стек
3. При закрывающей достаём последнюю скобку и проверям пару в pairs,
если аргумента нет среди ключей словоря pairs, то скобка открвающая. 
4. Если пары нет или она не совпала -- False
5. Если дошли до конца и стек пуст -- True
'''

a = input()
stack = []
pairs = {')':'(', ']':'[', '}':'{'}

for i in a:
    if a not in pairs:
        stack.append(a)
    else:
        if len(stack) == 0:
            print(False)
            break
        if stack[-1] != pairs[i]:
            print(False)
            break
        del stack[-1]
else:
    print(len(stack) == 0)
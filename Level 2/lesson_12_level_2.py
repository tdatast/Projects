# print(dir([1, 2, 3]))  # Всі методи списка. Це змінний тип данних

# l_1 = [1, 2, 3, 1, 777]
# l_2 = [1, 777, 999]

# l_1.append(555)
# print(l_1) # [1, 2, 3, 1, 777, 555]

# l_1.append(l_2)
# print(l_1) # [1, 2, 3, 1, 777, 555, [1, 777, 999]]

# l_1.extend(l_2)
# print(l_1) # [1, 2, 3, 1, 777, 1, 777, 999]

# l_1.insert(1, 34)
# print(l_1) # [1, 34, 2, 3, 1, 777]

# print(l_1.count(1)) # 2

# print(l_1.index(3)) # 2
# print(l_1.index(1)) # 0

# l_1.reverse()
# print(l_1) # [777, 1, 3, 2, 1]

# del_element = l_1.pop(2)
# print(l_1) # [1, 2, 1, 777]
# print(del_element)  # 3

# l_1.remove(777)
# print(l_1) # [1, 2, 3, 1]

# new_list = l_1.copy() # or l_1[::] not new_list = l_1
# print(id(new_list))
# print(id(l_1))

# print(l_1) # [1, 1, 2, 3, 777]
# l_1.sort()
# print(l_1) # [1, 1, 2, 3, 777]

# l_4 =["apple", "tea", "lemon", "python"]
# l_4.sort(key=len, reverse=True) # ['python', 'apple', 'lemon', 'tea']
# print(l_4)

# l_1.clear()
# print(l_1) # []

# task 1

# list_grade = [5, 3, 4, 2, 5]
# filtered_grades = []
# for n in list_grade:
#     if n <= 3:
#         filtered_grades.append(n)
# filtered_grades.sort()
# print(filtered_grades)

# task 2

# list_1 = ["one", "two", "three"]
# list_2 = ["you", "we", "they"]
#
# list_1.extend(list_2)
# for l in list_1:
#     length = len(l)
#     print(f"{l}({length})")

# task 3
# list_new = ["apple", "grape", "kiwi", "pear", "melon", "banana", "mango"]
# list_new.sort(key=len)
# print(list_new)




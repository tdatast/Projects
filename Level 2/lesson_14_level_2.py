# sequence_1 = range(5)
# print(sequence_1, type(sequence_1))
#
# for i in sequence_1:
#     print(i)
#
# new_list = list(range(5))
# print(new_list, type(new_list))

# for i in range(7, 10):
#     print(i)

# for i in range(0, 11, 2):
#     print(i)

# for i in range(5):
#     print(i)
#     for j in range(10, 15):
#         print(j)

# for i in range(2, 10):
#     print(f"=={i}==")
#     for j in range(2, 10):
#         print(f"{i}*{j}={i*j}")

#task 1

# for r in range(1, 10):
#     print(f"=={r}==")
#     for c in range(1, 10):
#         print(f"{r}*{c}={r*c}")

# task_2

# var_1 = range(5, 15)
# new_list = list(range(5, 15))
#
# for i in new_list:
#     for j in range(1):
#         print(i * i)

# task_3

total_sum = 0

for i in range(1, 101):
    total_sum += i

print(f"Сума всіх чисел від 1 до 100 дорівнює: {total_sum}")

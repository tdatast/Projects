# name = "Guido"
# age = 67
#
# concatenate_string = "Hi, my name is " + name + ". I am " + str(age) + " years old"
# print(concatenate_string)
#
# f_string = f"Hi, my name is {name}. I am {age} years old"
# print(f_string)
#
# assert concatenate_string == f_string
#
# print(f"Hi, my name is {name.upper()}. I am {age + 10} years old")
#
# format_string = "Hi, my name is {}. I am {} years old".format(name, 67)
# print(format_string)
# assert format_string == f_string


#task 1

# city = input("Введіть назву міста: ")
# temperature = int(input("Введіть темпаратуру повітря: "))
#
# f_var = f"У місті {city} зараз {temperature} градусів Цельсія."
# print(f_var)

#task 2

# name = input("What is your name?: ")
# age = input("What is your age?: ")
# place = input("Where were you born?: ")
#
# f_name = f"Name: {name}"
# f_age = f"Age: {age}"
# f_place = f"Place: {place}"
#
# print(f_name)
# print(f_age)
# print(f_place)

#task 3
length = int(input("Введіть довжину прямокутника: "))
width = int(input("Введіть ширину прямокутника: "))

perimeter = (length + width ) * 2
area = length * width

print(f"Довжина: {length}")
print(f"Ширина: {width}")
print(f"Периметр: {perimeter}")
print(f"Площа: {area}")


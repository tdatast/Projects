
first_variable = 9
second_variable = 3

print(first_variable - second_variable)
print(first_variable + second_variable)
print(first_variable * second_variable)
print(first_variable / second_variable)
print()

print(first_variable + first_variable * second_variable)

result_1 = first_variable + first_variable * second_variable
result_2 = (first_variable + first_variable) * second_variable
print(result_1)
print(result_2)

float_1 = 999.99
print(type(float_1),float_1)

price = float(input("Введіть ціну товару: "))
discount_percent = float(input("Введіть вашу знижку в %: "))
discount = (price * discount_percent / 100)
final_price = price - (price * discount_percent / 100)
print("Ціна зі знижкою становить: ", final_price)


print("How much does it cost?")
price = float(input())
discount = float( input("Which discount do you have ?: "))

print("your discount =", discount)
print(price)
final_price = price - discount
print("your final price", final_price)
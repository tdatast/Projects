# number = 3

# if number > 0:
#     print("positive number")
# elif number < 0:
#     print("negative number")
# else:
#     print("zero")

# if number > 0:
#     print("positive number")
# if number % 2 == 0:
#     print("can be divided by two")


#task_1

# # Задаємо поточний курс обміну (наприклад: 1 USD = 0.92 EUR)
# usd_to_eur_rate = 0.92
#
# # 1. Запитуємо валюту та переводимо її у верхній регістр
# currency = input("Яку валюту ви маєте? (USD або EUR): ").upper()
#
# # 2. Запитуємо суму та перетворюємо її на дробове число (float)
# amount = float(input("Введіть суму для обміну: "))
#
# # 3. Логіка конвертації за допомогою умовних конструкцій
# if currency == "USD":
#     # Конвертуємо USD в EUR (множимо на курс)
#     result = amount * usd_to_eur_rate
#     print(f"Сума після конвертації: {amount} USD = {result:.2f} EUR")
#
# elif currency == "EUR":
#     # Конвертуємо EUR в USD (ділимо на курс)
#     result = amount / usd_to_eur_rate
#     print(f"Сума після конвертації: {amount} EUR = {result:.2f} USD")
#
# else:
#     # Захист від неправильного введення тексту
#     print("Помилка: Некоректна валюта. Будь ласка, оберіть USD або EUR.")

# task_2

# t = int(input("Введіть температуру: "))
#
# if t < 0:
#     print("Стан води твердий")
# elif t == 0:
#     print("Стан води рідкий")
# else:
#     print("Стан води газоподібний")





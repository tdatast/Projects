our_dict = {"key_1": "value_1", "key_2": "value_2", "key_3": "value_3", "key_9": [1, 2, 3]}
# # print(our_dict["key_4"])
# print(our_dict.get("key_1"))
# print(our_dict.get("key_4", "key not exist"))
# print(our_dict)
#
# print("last line")
#
# print(our_dict.setdefault("key_5", "value_5"))
# print(our_dict.setdefault("key_1", "value_6"))
#
# our_dict["key_1"] = "value_6"
# our_dict["key_6"] = "value_6"
#
# our_dict.update({"key_1": "value_7"})
# our_dict.update({"key_8": "value_8"})
#
# del our_dict["key_8"]
# print(our_dict.pop("key_6"))
# print(our_dict)
# our_dict.popitem()
# print(our_dict)\
#
# our_dict.clear()
# print("->", our_dict)
from copy import deepcopy


# our_dict_2 = deepcopy(our_dict)
# our_dict_2.update({"key_10": "value_10"})
# our_dict_2["key_9"].append("11")
# print(our_dict)
# print(our_dict_2)

# for i in our_dict.keys():
#     print(i)

# for key, value in our_dict.items():
#     print(key)
#     print(value)

# task_1
# d = { 'name': 'John Doe',  'age': 30, 'city': 'New York', 'email': 'johndoe@example.com'}
# user_1 = input("Введіть ключ, який бажаєте видалити: ")
# d.pop(user_1)
# print(d)

# task_2
# d = {'name': 'Alice Smith', 'age': 25, 'city': 'Los Angeles', 'email': 'alice.smith@example.com', 'favorite_subjects': ['Mathematics', 'History', 'Literature']}
# for v in d['favorite_subjects']:
#     print(v)

# task_3
favorites = {
    'movies': ['Interstellar', 'Fast & Furious', 'Pirates of the Caribbean'],
    'music': ['Queen', 'The Beatles', 'Coldplay'],
    'sports': ['football', 'basketball', 'tennis']
}
favorites.pop('sports')

favorites['serial'] = ['Game of thrones']

print(favorites)
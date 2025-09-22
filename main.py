
# ---- PART 1 ----

"""
person = {"name": "Paul", "age": 25, "height": 1.75}

#print(person["name"])
#print(person["age"])

person["job"] = "Developer"
#print(person["job"])

purchases = ("chocolate", "butter", "cheese")
person["purchases"] = purchases

for i in person:
    print(f"key: {i} - value: {person[i]}") """


# ---- PART 2 ----
"""
persons = [
    ("Alice", 25, 1.6),
    ("Brian", 35, 1.9),
    ("Paul", 28, 1.84),
    ("Martin", 42, 1.79)
]

def get_infos(name, l):
    for i in l:
        if i[0] == name:
            return i
    return None

infos = get_infos("Paul", persons)
print(infos)
"""


persons_dict = {
    "Alice": (25, 1.6),
    "Brian": (35, 1.9),
    "Paul": (29, 1.84),
    "Martin": (42, 1.79)
}

infos = persons_dict.get(input("What name? : "))
if not infos:
    print("Key not found :(")
else:
    print(infos)
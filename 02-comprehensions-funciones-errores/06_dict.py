import random

countries = ["Col", "Mex", "Bol", "Per"]
poblation_v2 = {country: random.randint(1, 1000) for country in countries}
print(poblation_v2)

result = {
    country: poblation
    for (country, poblation) in poblation_v2.items()
    if poblation > 300
}
print(result)

text = "Hola, soy Nicolas"
unique = {c: c.upper() for c in text if c in "aeiou"}
print(unique)

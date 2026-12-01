import requests

choice = input("Which pokemon do u wanna learn abt? ")

url = "https://pokeapi.co/api/v2/pokemon/" + choice

pokemon = requests.get(url).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer

print("Name:", pokemon["name"])
print("Abilities:", pokemon["abilities"][0]["ability"]["name"])
print("type(s):", pokemon["types"][0]["type"]["name"])
print("height:", pokemon["height"])
print("weight:", pokemon["weight"])
print("base exp:", pokemon["base_experience"])
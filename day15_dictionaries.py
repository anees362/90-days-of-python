#Ex 1

student = {
    "name": "Goku",
    "age": 25,
    "anime": "Dragon Ball",
    "power": 9000
}
print(student)
print(student["name"])
print(student["power"])

#Ex 2

game = {
    "name": "Minecraft",
    "year": 2011
}
game["developer"] = "Mojang"
game["year"] = 2020
print(game)

#Ex 3

player = {
    "name": "Naruto",
    "age": 17,
    "village": "Leaf",
    "anime": "Naruto"
}
player.pop("age")
player.pop("village")
print(player)

#Ex 4

student = {
    "name": "Goku",
    "math": 85,
    "english": 90,
    "science": 75,
    "history": 80
}
print(len(student))
print(student)

#Ex 5

player = {
    "name": "Luffy",
    "age": 19,
    "anime": "One Piece",
    "power": "Gum-Gum Fruit"
}
print(player.keys())
print(player.values())
print(player.items())

#Ex 6

anime = {
    "Goku": "Dragon Ball",
    "Naruto": "Naruto",
    "Luffy": "One Piece",
    "Saitama": "One Punch Man"
}

for key in anime.keys():
    print(key)
for value in anime.values():
    print(value)
for key,value in anime.items():
    print(key,value)

#Ex 7

student = {
    "name": "Goku",
    "math": 85,
    "english": 90,
    "science": 75,
    "history": 80
}
print(student["name"])
print(student["math"])
print(student["english"])
print(student["science"])
print(student["history"])
total = student["math"] + student["english"] + student["science"] + student["history"]
print(total)
average = total / 4
print(average)
if average >= 80:
    print("Excellent")
else:
    print("Keep practising")

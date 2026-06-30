import random

print("Fill the gaps to make a story")

name = str(input(" Enter a random name: "))
age = int(input(" Enter a random number: "))
colour = str(input(" Pick a random primary colour: ")).lower()
colour1 = str(input(" Pick another random primary colour: ")).lower()

story_1 = f"Hello my name is {name}, I am {age} years old and I have {colour.lower()} hair and {colour1.lower()} teeth."

story_2 = f"Hey, this is my friend his name is {name}, we have been friends for {age} years and his house is {colour} and {colour1}"

list = [story_1, story_2]

colours = ["red", "yellow", "green"]

if isinstance(age, int) and isinstance(colour, str) and isinstance(colour1, str) and colour.lower() in colours and colour1.lower() in colours:
    print(random.choice(list))

else:
    print("This is invalid")


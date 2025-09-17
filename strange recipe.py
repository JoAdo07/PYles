#Madlibs Game

#fill in the blanks
print("Fill in the blanks with random words to create a story.")
number = input("Enter a number: ")
unit = input("Enter a unit of measurement (examples: cups, gallons,...): ")
type_of_liquid = input("Enter a type of liquid (examples: water, milk,...): ")
verb1 = input("Enter a verb ending in -ing: ")
plurar_noun = input("Enter a plurar noun(person,animal,object): ")
adjective1 = input("Enter an adjective (description): ")
adjective2 = input("Enter another adjective (description): ")
body_part = input("Enter a body part(examples: arm, leg,...): ")
verb2 = input("Enter a verb: ")
type_of_food = input("Enter a type of food (examples: pizza, pasta,....): ")
#story

print(f"Grandma's Strange Recipe")
print(f"                        ")
print(f"First, take {number} {unit} of {type_of_liquid} and begin {verb1} it in a large pot.")
print(f"Next,carefully add three {plurar_noun} and one {adjective1} shoe.")
print(f"                                                                                    ")
print(f"Stir the mixture until everything becomes {adjective2}. Use your {body_part} to {verb2} the mixture into a baking pan. Bake for 20 min at 400 degrees, ")
print(f"and serve immediately with a side of {type_of_food}. Enjoy!")

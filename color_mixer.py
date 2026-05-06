'''
Sadie Crandall
IS 303- A02

Color Mixer
This program tells the user the resulting color when they mix two primary colors.

Inputs:
- The first primary color
- The second primary color

Processes:
-Validate the inputs to ensure they are valid primary colors.
-Combine the two primary colors to determine the resulting color.


Outputs:
- The resulting color


'''

print("Welcome to the Color Mixer!")

valid_colors = ["red", "blue", "yellow"]

primary_color1 = input("Enter the first primary color: ").lower()
while(primary_color1 not in valid_colors):
    print("Invalid input. Please enter a valid primary color, Red, Blue, or Yellow.")
    primary_color1 = input("Enter the first primary color: ")

primary_color2 = input("Enter the second primary color: ").lower()
while(primary_color2 not in valid_colors):
    print("Invalid input. Please enter a valid primary color, Red, Blue, or Yellow.")
    primary_color2 = input("Enter the second primary color: ")


if(primary_color1 == primary_color2):
    print("The two colors are the same. No new color will be created.")
else:
    if((primary_color1 == "red" and primary_color2 == "blue") or (primary_color1 == "blue" and primary_color2 == "red")):
        print(f" {primary_color1} and {primary_color2} make PURPLE!")
    elif((primary_color1 == "red" and primary_color2 == "yellow") or (primary_color1 == "yellow" and primary_color2 == "red")):
        print(f" {primary_color1} and {primary_color2} make ORANGE!")
    elif((primary_color1 == "blue" and primary_color2 == "yellow") or (primary_color1 == "yellow" and primary_color2 == "blue")):
        print(f" {primary_color1} and {primary_color2} make GREEN!")
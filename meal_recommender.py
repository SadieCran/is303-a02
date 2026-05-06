'''
Sadie Crandall 
IS 303- A02

Meal Recommender
This program recommends a meal based on the user's preferences.

Inputs:
- The time of day
- The user's diet (e.g., vegetarian, vegan, none)
- The user's budget (e.g., low, medium, high)

Processes:
- Validate the inputs to ensure they are valid.
- Use the inputs to recommend a meal.

Outputs:
- The recommended meal

'''


print("Welcome to the Meal Recommender!")
print("Let's find the perfect meal for you.")

time_of_day = input("Enter the time of day (breakfast, lunch, dinner): ").lower()
while(time_of_day not in ["breakfast", "lunch", "dinner"]):
    print("Invalid input. Please enter a valid time of day.")
    time_of_day = input("Enter the time of day (breakfast, lunch, dinner): ")

diet = input("Enter your diet (vegetarian, vegan, none): ").lower()
while(diet not in ["vegetarian", "vegan", "none"]):
    print("Invalid input. Please enter a valid diet.")
    diet = input("Enter your diet (vegetarian, vegan, none): ")

budget = input("Enter your budget (low, medium, high): ").lower()
while(budget not in ["low", "medium", "high"]):
    print("Invalid input. Please enter a valid budget.")
    budget = input("Enter your budget (low, medium, high): ")

#Breakfast options

if(time_of_day == "breakfast"):
    if(diet == "vegetarian" or diet == "vegan"):
        if(budget == "low"):
            print(f"For a {budget} budget {time_of_day}, we recommend a veggie-and-fruit breakfast bowl.")
        elif(budget == "medium"):
            print(f"For a {budget} budget {time_of_day}, we recommend a protein-packed breakfast with eggs or tofu and vegetables.")
        else:
            print(f"For a {budget} budget {time_of_day}, we recommend a gourmet plant-based breakfast with quinoa and berries.")
    else:
        if(budget == "low"):
            print(f"For a {budget} budget {time_of_day}, we recommend a simple toast with jam.")
        elif(budget == "medium"):
            print(f"For a {budget} budget {time_of_day}, we recommend a breakfast sandwich with eggs and cheese.")
        else:
            print(f"For a {budget} budget {time_of_day}, we recommend a fancy breakfast with croissants and organic fruit.")

#Lunch options
if(time_of_day == "lunch"):
    if(diet == "vegetarian"):
        if(budget == "low"):
            print(f"For a {budget} budget {time_of_day}, we recommend a simple salad with vegetables.")
        elif(budget == "medium"):
            print(f"For a {budget} budget {time_of_day}, we recommend a vegetarian wrap with hummus and vegetables.")
        else:
            print(f"For a {budget} budget {time_of_day}, we recommend a gourmet salad with quinoa and berries.")
    elif(diet == "vegan"):
        if(budget == "low"):
            print(f"For a {budget} budget {time_of_day}, we recommend a simple tofu and vegetable salad.")
        elif(budget == "medium"):
            print(f"For a {budget} budget {time_of_day}, we recommend a hearty tofu and vegetable wrap.")
        else:
            print(f"For a {budget} budget {time_of_day}, we recommend a gourmet vegan meal with quinoa and berries.")
    else:
        if(budget == "low"):
            print(f"For a {budget} budget {time_of_day}, we recommend a simple sandwich with turkey and cheese.")
        elif(budget == "medium"):
            print(f"For a {budget} budget {time_of_day}, we recommend a hearty sandwich with turkey, cheese, and vegetables.")
        else:
            print(f"For a {budget} budget {time_of_day}, we recommend a fancy lunch with grilled chicken and sides.")

#Dinner options
if(time_of_day == "dinner"):
    if(diet == "vegetarian"):
        if(budget == "low"):
            print(f"For a {budget} budget {time_of_day}, we recommend a simple pasta dish with vegetables.")
        elif(budget == "medium"):
            print(f"For a {budget} budget {time_of_day}, we recommend a vegetarian lasagna with mushrooms and spinach.")
        else:
            print(f"For a {budget} budget {time_of_day}, we recommend a gourmet vegetarian meal with quinoa and berries.")
    elif(diet == "vegan"):
        if(budget == "low"):
            print(f"For a {budget} budget {time_of_day}, we recommend a simple tofu and vegetable pasta dish.")
        elif(budget == "medium"):
            print(f"For a {budget} budget {time_of_day}, we recommend a hearty tofu and vegetable lasagna.")
        else:
            print(f"For a {budget} budget {time_of_day}, we recommend a gourmet vegan meal with quinoa and berries.")
    else:
        if(budget == "low"):
            print(f"For a {budget} budget {time_of_day}, we recommend a simple pasta dish with meat sauce.")
        elif(budget == "medium"):
            print(f"For a {budget} budget {time_of_day}, we recommend a hearty pasta dish with meat sauce and vegetables.")
        else:
            print(f"For a {budget} budget {time_of_day}, we recommend a fancy dinner meal with grilled chicken and sides.")
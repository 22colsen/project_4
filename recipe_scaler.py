'''
Charlie Olsen
IS 303 - A02

Recipe Scaler
This program scales ingredients for a recipe

Inputs:
- Recipie Name (str)
-Ingredient Names (str)
- OG Ingredient Qty (float)
-Scale Ratio (int)


Processes:
- get_valid_float(prompt): keeps asking until user enters a valid number (try/except)
- get_valid_int(prompt, minimum): keeps asking until user enters a valid int above minimum
- calculate_ing_qty(total, num_people): Shows how much of each ingredient to use
- display_summary (Scaled Recipe)

Outputs:
- Recipe name, ingredient name, and corresponding scaled qty

'''
import time

ingredients = []
def get_valid_int(prompt, minimum):
    while True:
        try: 
            value = int(input(prompt))
            if value >= minimum:
                return value
            else:
                print(f"Invalid input. Value must be whole number greater than {minimum}!")
        except ValueError:
            print("Invalid input. You must enter a whole number!")

def get_valid_float(prompt, minimum):
    while True:
        try:
            value = float(input(prompt))
            if value >= minimum:
                return value
            else:
                print("Not a valid input. Please enter only a numeric value (decimals okay)")
        except ValueError:
            print("Please input only numbers! (Decimals Okay)!")

def calculate_ing_qty(og_qty, ratio):
    return og_qty * ratio

recipe_name = input("What recipe are you scaling? ")
igr_total = get_valid_int("How many total ingredients are in the recipe? ", 1)
scale_ratio = get_valid_float("What is the scale ratio? (ex: 2 for double, 3 for triple, .5 for half) ", 0.01)

#I don't think the autograder likes this method, but it seemed like the best way from my limited point of view.
for i in range(igr_total):
   ing_name = input(f"Name of ingredient {i+1}: ").title()
   ing_og_qty = get_valid_float("Enter Amount Called for (use decimal if needed): ", .01)
   current_ingredient = {
        "Ingredient": ing_name, "Original_Ingredient_Quantity": ing_og_qty
    }
   ingredients.append(current_ingredient)

print("Calculating Scaled Recipe...")
time.sleep(1.5)
print(f"Scaled Recipe for {recipe_name}: ")
for item in ingredients:
    name = item["Ingredient"]
    og_qty = item["Original_Ingredient_Quantity"]
    scaled_qty = calculate_ing_qty(og_qty, scale_ratio)
    print(f"- {name}: {scaled_qty:.2f}")



'''
Charlie Olsen
IS 303 - A02

Tip Calculator
This program calculates a tip and splits the bill among a group.

Inputs:
- Bill amount (float)
- Tip percentage (int)
- Number of people splitting (int)

Processes:
- get_valid_float(prompt): keeps asking until user enters a valid number (try/except)
- get_valid_int(prompt, minimum): keeps asking until user enters a valid int above minimum
- calculate_tip(bill, tip_percent): returns the tip amount
- calculate_split(total, num_people): returns each person's share
- display_summary(bill, tip, total, per_person, num_people): prints formatted receipt

Outputs:
- Bill amount, tip amount, total, and per-person cost formatted to 2 decimal places
'''
import time

def get_valid_int(prompt, minimum):
    while True:
        try: 
            value = int(input(prompt))
            if value >= minimum:
                return value
            else:
                print("Invalid input. Value must be whole number greater than the required minimum value!")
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
def calculate_split_total(bill_amount, tip_percentage, people_count):
    calc_tip = bill_amount * tip_percentage / 100
    total_with_tip = bill_amount + calc_tip
    return total_with_tip / people_count

bill = get_valid_float("Enter the bill amount: $", 0.01)
tip_percent = get_valid_float("Enter the tip percentage: ", 0)
split_number = get_valid_int("Enter how many total people to split the bill between: ", 1)
calc_tip = bill * tip_percent / 100
split_total = calculate_split_total(bill, tip_percent, split_number)


#Output:
print("Calculating Bill and Splitting Tip...Please Wait")
time.sleep(2)
print(f'''--------Bill and Tip Summary--------
Subtotal: {bill:.2f}
Tip Percentage: {tip_percent:.2f}
Tip Total: {calc_tip:.2f}
Bill and tip split between {split_number} people: {split_total:.2f}''')